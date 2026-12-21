
from mcp.server.mcpserver import MCPServer

from database import create_tables
from tools import (
    add_task,
    list_tasks,
    complete_task,
    find_task_by_title,
    delete_task,
    add_note,
    list_notes,
)

mcp = MCPServer("AgentDesk AI")


@mcp.tool()
def create_task(title: str, description: str = ""):
    """Create a new task in AgentDesk."""
    return add_task(title, description)


@mcp.tool()
def get_all_tasks():
    """Retrieve all tasks from AgentDesk."""
    return list_tasks()

@mcp.tool()
def find_task(title: str) -> dict:
    """Find a task using its exact title. Returns multiple matches if titles are duplicated."""
    return find_task_by_title(title)


@mcp.tool()
def mark_task_completed(task_id: int):
    """Mark a task as completed using its ID."""
    return complete_task(task_id)


@mcp.tool()
def remove_task(task_id: int):
    """Delete a task using its ID."""
    return delete_task(task_id)


@mcp.tool()
def create_note(title: str, content: str):
    """Save a new note in AgentDesk."""
    return add_note(title, content)


@mcp.tool()
def get_all_notes():
    """Retrieve all saved notes from AgentDesk."""
    return list_notes()


if __name__ == "__main__":
    create_tables()
    import sys
    print("Starting AgentDesk MCP Server...", file=sys.stderr)
    mcp.run()
