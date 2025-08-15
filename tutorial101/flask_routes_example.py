"""
Basic Flask application structure with three routes:
- `/` displays the task list
- `/add` handles adding new tasks
- `/complete/<int:task_id>` marks a task as complete
"""

from flask import Flask, request, redirect, url_for, render_template_string

app = Flask(__name__)

# In-memory task list for demonstration
# In a real app, use a database
TASKS = [
    {'id': 1, 'description': 'Sample Task', 'completed': False}
]

def get_next_id():
    return max((task['id'] for task in TASKS), default=0) + 1

@app.route('/')
def index():
    """Displays the list of tasks."""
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
    ''', tasks=TASKS)

@app.route('/add', methods=['POST'])
def add():
    """Handles adding a new task."""
    desc = request.form.get('description', '').strip()
    if desc:
        TASKS.append({'id': get_next_id(), 'description': desc, 'completed': False})
    return redirect(url_for('index'))

@app.route('/complete/<int:task_id>')
def complete(task_id):
    """Marks a task as complete."""
    for task in TASKS:
        if task['id'] == task_id:
            task['completed'] = True
            break
    return redirect(url_for('index'))

# Route explanations:
# - `/` : Displays the list of tasks.
# - `/add` : Handles adding new tasks via POST form submission.
# - `/complete/<int:task_id>` : Marks the specified task as complete.
