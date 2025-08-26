from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Needed for flash messages

DATABASE = "tasks.db"


# --- Utility function to interact with DB ---
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # allows accessing rows like dicts
    return conn


# --- Retrieve tasks ---
@app.route("/")
def index():
    conn = get_db_connection()
    tasks = conn.execute("SELECT * FROM tasks").fetchall()
    conn.close()
    return render_template("index.html", tasks=tasks)


# --- Insert new task ---
@app.route("/add", methods=["POST"])
def add_task():
    description = request.form.get("description")

    if not description or description.strip() == "":
        flash("Task description cannot be empty!", "error")
        return redirect(url_for("index"))

    conn = get_db_connection()
    conn.execute("INSERT INTO tasks (description, completed) VALUES (?, ?)", (description, 0))
    conn.commit()
    conn.close()

    flash("Task added successfully!", "success")
    return redirect(url_for("index"))


# --- Update task completed status ---
@app.route("/complete/<int:task_id>")
def complete_task(task_id):
    conn = get_db_connection()
    conn.execute("UPDATE tasks SET completed = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

    flash("Task marked as completed!", "success")
    return redirect(url_for("index"))


if __name__ == "__main__":
    # Create DB if not exists
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            description TEXT NOT NULL,
            completed BOOLEAN NOT NULL DEFAULT 0
        )
    """)
    conn.close()

    app.run(debug=True)