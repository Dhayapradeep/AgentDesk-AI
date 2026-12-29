import sqlite3

conn = sqlite3.connect("agentdesk.db")

conn.execute(
    "UPDATE tasks SET status = ? WHERE id = ?",
    ("pending", 4)
)

conn.commit()
conn.close()

print("Task ID 4 restored to pending!")