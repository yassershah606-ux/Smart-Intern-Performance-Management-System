import psycopg2

def connect():
    return psycopg2.connect(
        host="localhost",
        database="intern_db",
        user="postgres",
        password="Yasser"   # CHANGE THIS to your pgAdmin password
    )

# ─── SUPERVISOR ───────────────────────────────────────────────

def add_supervisor(name, email, department, phone):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "INSERT INTO supervisor (name, email, department, phone) VALUES (%s, %s, %s, %s)",
        (name, email, department, phone)
    )
    conn.commit()
    conn.close()

def get_supervisors():
    conn = connect()
    cur = conn.cursor()
    cur.execute("SELECT * FROM supervisor ORDER BY name")
    data = cur.fetchall()
    conn.close()
    return data

# ─── INTERN ───────────────────────────────────────────────────

def add_intern(supervisor_id, name, email, department, start_date, status):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO intern (supervisor_id, name, email, department, start_date, status)
           VALUES (%s, %s, %s, %s, %s, %s)""",
        (supervisor_id, name, email, department, start_date, status)
    )
    conn.commit()
    conn.close()

def get_interns():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        SELECT i.intern_id, i.name, i.email, i.department,
               i.start_date, i.status, s.name AS supervisor_name
        FROM intern i
        LEFT JOIN supervisor s ON i.supervisor_id = s.supervisor_id
        ORDER BY i.name
    """)
    data = cur.fetchall()
    conn.close()
    return data

# ─── TASK ─────────────────────────────────────────────────────

def add_task(intern_id, task_name, deadline, priority):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO task (intern_id, task_name, deadline, priority, status)
           VALUES (%s, %s, %s, %s, 'Pending')""",
        (intern_id, task_name, deadline, priority)
    )
    conn.commit()
    conn.close()

def get_tasks():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        SELECT t.task_id, i.name, t.task_name, t.deadline, t.priority, t.status
        FROM task t
        JOIN intern i ON t.intern_id = i.intern_id
        ORDER BY t.deadline ASC
    """)
    data = cur.fetchall()
    conn.close()
    return data

def update_task_status(task_id, status):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        "UPDATE task SET status = %s WHERE task_id = %s",
        (status, task_id)
    )
    conn.commit()
    conn.close()

# ─── ATTENDANCE ───────────────────────────────────────────────

def mark_attendance(intern_id, att_date, status, check_in, remarks):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO attendance (intern_id, att_date, status, check_in, remarks)
           VALUES (%s, %s, %s, %s, %s)""",
        (intern_id, att_date, status, check_in, remarks)
    )
    conn.commit()
    conn.close()

def get_attendance():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        SELECT a.att_id, i.name, a.att_date, a.status, a.check_in, a.remarks
        FROM attendance a
        JOIN intern i ON a.intern_id = i.intern_id
        ORDER BY a.att_date DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data

# ─── PERFORMANCE ──────────────────────────────────────────────

def add_performance(intern_id, rating, feedback, eval_date, reviewed_by):
    conn = connect()
    cur = conn.cursor()
    cur.execute(
        """INSERT INTO performance (intern_id, rating, feedback, eval_date, reviewed_by)
           VALUES (%s, %s, %s, %s, %s)""",
        (intern_id, rating, feedback, eval_date, reviewed_by)
    )
    conn.commit()
    conn.close()

def get_performance():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        SELECT p.perf_id, i.name, p.rating, p.feedback, p.eval_date, p.reviewed_by
        FROM performance p
        JOIN intern i ON p.intern_id = i.intern_id
        ORDER BY p.eval_date DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data

# ─── DASHBOARD ────────────────────────────────────────────────

def get_dashboard_data():
    conn = connect()
    cur = conn.cursor()
    cur.execute("""
        SELECT
            i.intern_id,
            i.name,
            i.department,
            i.status,
            COALESCE(ROUND(AVG(p.rating)::NUMERIC, 1), 0) AS avg_rating,
            COUNT(DISTINCT t.task_id) AS total_tasks,
            COUNT(DISTINCT CASE WHEN t.status = 'Completed' THEN t.task_id END) AS completed_tasks,
            COUNT(DISTINCT CASE WHEN a.status = 'Present' THEN a.att_id END) AS days_present
        FROM intern i
        LEFT JOIN performance p ON i.intern_id = p.intern_id
        LEFT JOIN task t ON i.intern_id = t.intern_id
        LEFT JOIN attendance a ON i.intern_id = a.intern_id
        GROUP BY i.intern_id, i.name, i.department, i.status
        ORDER BY avg_rating DESC
    """)
    data = cur.fetchall()
    conn.close()
    return data

# ─── RESET ────────────────────────────────────────────────────

def clear_all_data():
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM attendance")
    cur.execute("DELETE FROM performance")
    cur.execute("DELETE FROM task")
    cur.execute("DELETE FROM intern")
    cur.execute("DELETE FROM supervisor")
    conn.commit()
    conn.close()