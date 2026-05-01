"""
EXAMPLE 3: Todo Manager MCP Server — Stateful CRUD Operations
================================================================

This is the MCP equivalent of the Task Manager API from Module 2.
It shows how an MCP server can maintain STATE (data that persists
between tool calls).

What you'll learn:
  - Managing state (in-memory data) in an MCP server
  - CRUD operations as MCP tools (Create, Read, Update, Delete)
  - Returning structured data (lists, dicts)
  - How AI chains multiple tools together

Run:
  python 03_todo_mcp.py

Then ask the AI:
  "Show me all my todos"
  "Add a new todo: Write documentation"
  "Mark todo 1 as complete"
  "Delete todo 2"
  "How many pending tasks do I have?"
"""

from fastmcp import FastMCP
from datetime import datetime
import os
import asyncio

# Create server
mcp = FastMCP("Todo Manager MCP Server")


# ============================================================================
# STATE — In-memory data store
# ============================================================================
# This list persists as long as the server is running.
# In a real app, you'd use a database instead.

todos = [
    {
        "id": 1,
        "title": "Learn about APIs",
        "status": "completed",
        "priority": "high",
        "created_at": "2025-01-10T09:00:00"
    },
    {
        "id": 2,
        "title": "Learn about MCP",
        "status": "in-progress",
        "priority": "high",
        "created_at": "2025-01-11T10:00:00"
    },
    {
        "id": 3,
        "title": "Build a demo project",
        "status": "pending",
        "priority": "medium",
        "created_at": "2025-01-12T08:00:00"
    },
]

next_id = 4

VALID_STATUSES = ["pending", "in-progress", "completed"]
VALID_PRIORITIES = ["low", "medium", "high"]


# ============================================================================
# READ TOOLS
# ============================================================================

@mcp.tool()
def list_todos(status: str = "", priority: str = "") -> dict:
    """
    List all todos, optionally filtered by status or priority.
    
    Args:
        status: Filter by status (pending, in-progress, completed). 
                Leave empty to show all.
        priority: Filter by priority (low, medium, high).
                  Leave empty to show all.
    
    Returns:
        Dictionary with total count and list of todos.
    """
    results = todos.copy()
    
    if status:
        results = [t for t in results if t["status"] == status.lower()]
    if priority:
        results = [t for t in results if t["priority"] == priority.lower()]
    
    return {
        "total": len(results),
        "filters": {"status": status or "all", "priority": priority or "all"},
        "todos": results
    }


@mcp.tool()
def get_todo(todo_id: int) -> dict:
    """
    Get details of a specific todo by ID.
    
    Args:
        todo_id: The ID of the todo to retrieve.
    
    Returns:
        The todo item, or an error if not found.
    """
    todo = next((t for t in todos if t["id"] == todo_id), None)
    
    if not todo:
        return {"error": f"Todo {todo_id} not found. Use list_todos to see available IDs."}
    
    return todo


@mcp.tool()
def get_summary() -> dict:
    """
    Get a summary of all todos grouped by status and priority.
    
    Returns:
        Statistics about your todo list.
    """
    by_status = {}
    for s in VALID_STATUSES:
        by_status[s] = len([t for t in todos if t["status"] == s])
    
    by_priority = {}
    for p in VALID_PRIORITIES:
        by_priority[p] = len([t for t in todos if t["priority"] == p])
    
    return {
        "total_todos": len(todos),
        "by_status": by_status,
        "by_priority": by_priority
    }


# ============================================================================
# CREATE TOOL
# ============================================================================

@mcp.tool()
def add_todo(title: str, priority: str = "medium") -> dict:
    """
    Create a new todo item.
    
    Args:
        title: What needs to be done (required)
        priority: How important — low, medium, or high (default: medium)
    
    Returns:
        The newly created todo item.
    
    Examples:
        add_todo("Buy groceries")
        add_todo("Fix critical bug", priority="high")
    """
    global next_id
    
    if not title.strip():
        return {"error": "Title cannot be empty"}
    
    priority = priority.lower()
    if priority not in VALID_PRIORITIES:
        return {"error": f"Invalid priority '{priority}'. Use: {VALID_PRIORITIES}"}
    
    new_todo = {
        "id": next_id,
        "title": title.strip(),
        "status": "pending",
        "priority": priority,
        "created_at": datetime.now().isoformat(timespec="seconds")
    }
    
    todos.append(new_todo)
    next_id += 1
    
    return {
        "message": f"Todo created successfully",
        "todo": new_todo
    }


# ============================================================================
# UPDATE TOOLS
# ============================================================================

@mcp.tool()
def update_todo(todo_id: int, title: str = "", status: str = "", priority: str = "") -> dict:
    """
    Update a todo's title, status, or priority. Only provide the fields you want to change.
    
    Args:
        todo_id: ID of the todo to update
        title: New title (leave empty to keep current)
        status: New status — pending, in-progress, or completed (leave empty to keep current)
        priority: New priority — low, medium, or high (leave empty to keep current)
    
    Returns:
        The updated todo with a summary of what changed.
    """
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        return {"error": f"Todo {todo_id} not found"}
    
    changes = {}
    
    if title.strip():
        changes["title"] = {"from": todo["title"], "to": title.strip()}
        todo["title"] = title.strip()
    
    if status:
        status = status.lower()
        if status not in VALID_STATUSES:
            return {"error": f"Invalid status '{status}'. Use: {VALID_STATUSES}"}
        changes["status"] = {"from": todo["status"], "to": status}
        todo["status"] = status
    
    if priority:
        priority = priority.lower()
        if priority not in VALID_PRIORITIES:
            return {"error": f"Invalid priority '{priority}'. Use: {VALID_PRIORITIES}"}
        changes["priority"] = {"from": todo["priority"], "to": priority}
        todo["priority"] = priority
    
    if not changes:
        return {"message": "No changes provided", "todo": todo}
    
    return {
        "message": f"Todo {todo_id} updated",
        "changes": changes,
        "todo": todo
    }


@mcp.tool()
def complete_todo(todo_id: int) -> dict:
    """
    Mark a todo as completed. Shortcut for update_todo with status='completed'.
    
    Args:
        todo_id: ID of the todo to mark as complete
    """
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        return {"error": f"Todo {todo_id} not found"}
    
    old_status = todo["status"]
    todo["status"] = "completed"
    
    return {
        "message": f"'{todo['title']}' marked as completed!",
        "previous_status": old_status,
        "todo": todo
    }


# ============================================================================
# DELETE TOOL
# ============================================================================

@mcp.tool()
def delete_todo(todo_id: int) -> dict:
    """
    Delete a todo item permanently.
    
    Args:
        todo_id: ID of the todo to delete
    
    Returns:
        Confirmation message with the deleted todo's title.
    """
    todo = next((t for t in todos if t["id"] == todo_id), None)
    if not todo:
        return {"error": f"Todo {todo_id} not found"}
    
    todos.remove(todo)
    
    return {
        "message": f"Todo '{todo['title']}' deleted",
        "remaining_todos": len(todos)
    }


# ============================================================================
# RUN
# ============================================================================
if __name__ == "__main__":
    port = int(os.getenv("PORT", "8003"))
    
    print("=" * 60)
    print("  MCP SERVER: Todo Manager")
    print("=" * 60)
    print()
    print("  Tools available:")
    print("    list_todos     → List/filter todos")
    print("    get_todo       → Get a specific todo")
    print("    get_summary    → Statistics overview")
    print("    add_todo       → Create a new todo")
    print("    update_todo    → Update title/status/priority")
    print("    complete_todo  → Mark as done")
    print("    delete_todo    → Remove a todo")
    print()
    print(f"  Starting 3 sample todos.")
    print(f"  MCP endpoint: http://localhost:{port}/mcp")
    print()
    print("  Try asking the AI:")
    print('    "Show me all my todos"')
    print('    "Add a high-priority todo: Deploy to production"')
    print('    "Mark todo 2 as complete"')
    print('    "How many pending tasks do I have?"')
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    
    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=port,
            transport="http",
            stateless_http=True
        )
    )
