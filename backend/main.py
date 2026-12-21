from fastapi.staticfiles import StaticFiles
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import create_tables, get_connection
from agent import run_agent

app = FastAPI(title="AgentDesk AI")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def startup():
    create_tables()


class ChatRequest(BaseModel):
    message: str


@app.get("/")
def home():
    return {
        "message": "AgentDesk AI backend is running!"
    }



@app.post("/chat")
def chat(request: ChatRequest):
    import traceback

    try:
        response = run_agent(request.message)

        return {
            "success": True,
            "response": response
        }

    except Exception as error:
        print("\n========== AGENT ERROR ==========")
        traceback.print_exception(error)
        print("=================================\n")

        return {
            "success": False,
            "response": repr(error),
            "error_type": type(error).__name__
        }



@app.get("/tasks")
def get_tasks():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM tasks ORDER BY id DESC")
    tasks = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return tasks


@app.get("/notes")
def get_notes():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    notes = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return notes

app.mount(
    "/app",
    StaticFiles(directory="frontend", html=True),
    name="frontend"
)


@app.get("/activity")
def get_activity():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT * FROM agent_logs ORDER BY id DESC LIMIT 50"
    )

    activities = [dict(row) for row in cursor.fetchall()]

    connection.close()
    return activities
