CREATE TABLE supervisor (
    supervisor_id SERIAL PRIMARY KEY,
    name VARCHAR(100),
    email VARCHAR(100),
    department VARCHAR(100),
    phone VARCHAR(15)
);

CREATE TABLE intern (
    intern_id SERIAL PRIMARY KEY,
    supervisor_id INT REFERENCES supervisor(supervisor_id) ON DELETE SET NULL,
    name VARCHAR(100),
    email VARCHAR(100),
    department VARCHAR(100),
    start_date DATE,
    status VARCHAR(20) DEFAULT 'Active'
);

CREATE TABLE task (
    task_id SERIAL PRIMARY KEY,
    intern_id INT REFERENCES intern(intern_id) ON DELETE CASCADE,
    task_name VARCHAR(200),
    deadline DATE,
    priority VARCHAR(10),
    status VARCHAR(20) DEFAULT 'Pending'
);

CREATE TABLE performance (
    perf_id SERIAL PRIMARY KEY,
    intern_id INT REFERENCES intern(intern_id) ON DELETE CASCADE,
    rating INT CHECK (rating BETWEEN 1 AND 10),
    feedback TEXT,
    eval_date DATE DEFAULT CURRENT_DATE,
    reviewed_by VARCHAR(100)
);

CREATE TABLE attendance (
    att_id SERIAL PRIMARY KEY,
    intern_id INT REFERENCES intern(intern_id) ON DELETE CASCADE,
    att_date DATE DEFAULT CURRENT_DATE,
    status VARCHAR(10),
    check_in TIME,
    remarks VARCHAR(200)
);