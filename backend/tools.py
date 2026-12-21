
from database import get_connection


def add_task(title, description=""):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO tasks (title, description) VALUES (?, ?)",
        (title, description)
    )

    connection.commit()
    task_id = cursor.lastrowid
    connection.close()

    return {
        "success": True,
        "message": f"Task '{title}' created successfully.",
        "task_id": task_id
    }


def list_tasks():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return tasks

def find_task_by_title(title):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM tasks WHERE LOWER(TRIM(title)) = LOWER(TRIM(?))",
        (title,)
    )

    tasks = [dict(row) for row in cursor.fetchall()]

    connection.close()

    if len(tasks) == 0:
        return {
            "success": False,
            "message": "No task found with that exact title."
        }

    if len(tasks) > 1:
        return {
            "success": False,
            "message": "Multiple tasks have this title. Please specify the task ID.",
            "matches": tasks
        }

    return {
        "success": True,
        "task": tasks[0]
    }


def complete_task(task_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "UPDATE tasks SET status = 'completed' WHERE id = ?",
        (task_id,)
    )

    updated = cursor.rowcount
    connection.commit()
    connection.close()

    return {
        "success": updated > 0,
        "message": "Task completed." if updated else "Task not found."
    }


def delete_task(task_id):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    deleted = cursor.rowcount

    connection.commit()
    connection.close()

    return {
        "success": deleted > 0,
        "message": "Task deleted." if deleted else "Task not found."
    }


def add_note(title, content):
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "INSERT INTO notes (title, content) VALUES (?, ?)",
        (title, content)
    )

    connection.commit()
    note_id = cursor.lastrowid
    connection.close()

    return {
        "success": True,
        "message": f"Note '{title}' saved successfully.",
        "note_id": note_id
    }


def list_notes():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return notes
