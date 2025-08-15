"""
SQLite introduction and example usage with Flask
"""

# SQL code to create the 'tasks' table
sql_create_tasks_table = """
CREATE TABLE tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,   -- Unique identifier for each task, auto-incremented
    description TEXT,                       -- Text description of the task
    completed BOOLEAN DEFAULT 0             -- Status: 0 (not completed), 1 (completed), defaults to 0
);
"""

# Explanation of columns:
# - id: An integer that uniquely identifies each task. It auto-increments with each new row.
# - description: A text field to store the details of the task.
# - completed: A boolean (0 or 1) indicating if the task is completed. Defaults to 0 (not completed).

# Flask and SQLite connection example
import sqlite3
from flask import Flask, g

app = Flask(__name__)
DATABASE = 'tasks.db'

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row  # Optional: to access columns by name
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()
