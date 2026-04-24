from flask import Flask, render_template, request, redirect, url_for
import database

app = Flask(__name__)

@app.route('/')
def index():
    interns = database.get_dashboard_data()
    # For the bar chart: intern names vs avg ratings
    names   = [i[1] for i in interns]
    ratings = [float(i[4]) for i in interns]
    return render_template('index.html', interns=interns, names=names, ratings=ratings)

@app.route('/add_supervisor', methods=['GET', 'POST'])
def add_supervisor():
    if request.method == 'POST':
        database.add_supervisor(
            request.form['name'],
            request.form['email'],
            request.form['department'],
            request.form['phone']
        )
        return redirect(url_for('index'))
    return render_template('add_supervisor.html')

@app.route('/add_intern', methods=['GET', 'POST'])
def add_intern():
    if request.method == 'POST':
        database.add_intern(
            int(request.form['supervisor_id']),
            request.form['name'],
            request.form['email'],
            request.form['department'],
            request.form['start_date'],
            request.form['status']
        )
        return redirect(url_for('index'))
    supervisors = database.get_supervisors()
    return render_template('add_intern.html', supervisors=supervisors)

@app.route('/add_task', methods=['GET', 'POST'])
def add_task():
    if request.method == 'POST':
        database.add_task(
            int(request.form['intern_id']),
            request.form['task_name'],
            request.form['deadline'],
            request.form['priority']
        )
        return redirect(url_for('tasks'))
    interns = database.get_interns()
    return render_template('add_task.html', interns=interns)

@app.route('/tasks', methods=['GET', 'POST'])
def tasks():
    if request.method == 'POST':
        database.update_task_status(
            int(request.form['task_id']),
            request.form['status']
        )
        return redirect(url_for('tasks'))
    all_tasks = database.get_tasks()
    return render_template('tasks.html', tasks=all_tasks)

@app.route('/attendance', methods=['GET', 'POST'])
def attendance():
    if request.method == 'POST':
        check_in = request.form['check_in'] or None   # empty string → None
        database.mark_attendance(
            int(request.form['intern_id']),
            request.form['att_date'],
            request.form['status'],
            check_in,
            request.form['remarks']
        )
        return redirect(url_for('attendance'))
    interns = database.get_interns()
    records = database.get_attendance()
    return render_template('attendance.html', interns=interns, records=records)

@app.route('/performance', methods=['GET', 'POST'])
def performance():
    if request.method == 'POST':
        database.add_performance(
            int(request.form['intern_id']),
            int(request.form['rating']),
            request.form['feedback'],
            request.form['eval_date'],
            request.form['reviewed_by']
        )
        return redirect(url_for('performance'))
    interns  = database.get_interns()
    records  = database.get_performance()
    return render_template('performance.html', interns=interns, records=records)

@app.route('/reset', methods=['POST'])
def reset():
    database.clear_all_data()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)