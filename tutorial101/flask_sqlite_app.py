"""
Flask app with SQLite integration:
- Retrieves all tasks from the database for rendering
- Inserts new tasks with input validation
- Updates 'completed' status for a task
"""

import sqlite3
from flask import Flask, request, redirect, url_for, render_template_string, g

app = Flask(__name__)
DATABASE = 'tasks.db'

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()

@app.route('/')
def index():
    """Retrieve all tasks from the database and render them."""
    db = get_db()
    tasks = db.execute('SELECT * FROM tasks').fetchall()
    return render_template_string('''
        <h1>Task List</h1>
        <ul>
        {% for task in tasks %}
            <li>{{ task.description }} - {% if task.completed %}Done{% else %}<a href="{{ url_for('complete', task_id=task.id) }}">Mark Complete</a>{% endif %}</li>
        {% endfor %}
        </ul>
        <form action="{{ url_for('add') }}" method="post">
            <input name="description" placeholder="New task">
            <button type="submit">Add</button>
        </form>
        {% if error %}<p style="color:red;">{{ error }}</p>{% endif %}
    ''', tasks=tasks, error=request.args.get('error'))

@app.route('/add', methods=['POST'])
def add():
    """Insert a new task into the database with input validation."""
    desc = request.form.get('description', '').strip()
    if not desc:
        return redirect(url_for('index', error='Description cannot be empty.'))
    db = get_db()
    db.execute('INSERT INTO tasks (description) VALUES (?)', (desc,))
    db.commit()
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete(task_id):
    """Update the 'completed' status of a task in the database."""
    db = get_db()
    db.execute('UPDATE tasks SET completed = 1 WHERE id = ?', (task_id,))
    db.commit()
    return redirect(url_for('index'))

# Functionality:
# - `/` : Retrieves all tasks from the database and displays them.
# - `/add` : Inserts a new task after validating the input.
# - `/complete/<task_id>` : Marks the specified task as complete in the database.
