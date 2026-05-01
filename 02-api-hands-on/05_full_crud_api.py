"""
EXAMPLE 5: Complete CRUD API — Task Manager
============================================

This is the capstone of Module 2. A fully functional Task Manager API
that uses ALL HTTP methods together.

CRUD stands for:
  C = Create  (POST)
  R = Read    (GET)
  U = Update  (PUT / PATCH)
  D = Delete  (DELETE)

Features:
  - Create tasks with title, description, priority
  - List all tasks, filter by status or priority
  - Get task details
  - Update tasks (full or partial)
  - Delete tasks
  - Mark tasks as complete

Run:   python 05_full_crud_api.py
Test:  python test_apis.py
"""

from flask import Flask, jsonify, request
from datetime import datetime

app = Flask(__name__)

# ============================================================================
# DATA STORE
# ============================================================================

tasks = [
    {
        "id": 1,
        "title": "Learn about APIs",
        "description": "Complete Module 1 and 2 of the training",
        "status": "completed",
        "priority": "high",
        "created_at": "2025-01-10T09:00:00",
        "updated_at": "2025-01-10T14:30:00"
    },
    {
        "id": 2,
        "title": "Learn about MCP",
        "description": "Complete Module 3 and 4 of the training",
        "status": "in-progress",
        "priority": "high",
        "created_at": "2025-01-11T10:00:00",
        "updated_at": "2025-01-11T10:00:00"
    },
    {
        "id": 3,
        "title": "Build a demo project",
        "description": "Create an MCP server for the team",
        "status": "pending",
        "priority": "medium",
        "created_at": "2025-01-12T08:00:00",
        "updated_at": "2025-01-12T08:00:00"
    },
]

next_id = 4

VALID_STATUSES = ["pending", "in-progress", "completed"]
VALID_PRIORITIES = ["low", "medium", "high"]


def find_task(task_id):
    return next((t for t in tasks if t["id"] == task_id), None)


def now():
    return datetime.now().isoformat(timespec="seconds")


# ============================================================================
# GET /tasks — List all tasks (with optional filters)
# ============================================================================

@app.route("/tasks", methods=["GET"])
def get_tasks():
    """
    List all tasks, optionally filtered.

    Query Parameters:
      ?status=pending|in-progress|completed
      ?priority=low|medium|high
    """
    results = tasks.copy()

    status = request.args.get("status")
    if status:
        results = [t for t in results if t["status"] == status]

    priority = request.args.get("priority")
    if priority:
        results = [t for t in results if t["priority"] == priority]

    return jsonify({
        "total": len(results),
        "tasks": results
    })


# ============================================================================
# GET /tasks/<id> — Get single task
# ============================================================================

@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    """Get a single task by ID."""
    task = find_task(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found"}), 404
    return jsonify(task)


# ============================================================================
# POST /tasks — Create a new task
# ============================================================================

@app.route("/tasks", methods=["POST"])
def create_task():
    """
    Create a new task.

    Required: title
    Optional: description (default: ""), priority (default: "medium")
    Status is always "pending" for new tasks.
    """
    global next_id

    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400

    if "title" not in data or not data["title"].strip():
        return jsonify({
            "error": "title is required and cannot be empty",
            "example": {"title": "My task", "description": "Details", "priority": "high"}
        }), 400

    priority = data.get("priority", "medium").lower()
    if priority not in VALID_PRIORITIES:
        return jsonify({
            "error": f"Invalid priority. Must be one of: {VALID_PRIORITIES}"
        }), 400

    timestamp = now()
    new_task = {
        "id": next_id,
        "title": data["title"].strip(),
        "description": data.get("description", "").strip(),
        "status": "pending",
        "priority": priority,
        "created_at": timestamp,
        "updated_at": timestamp
    }

    tasks.append(new_task)
    next_id += 1

    return jsonify({"message": "Task created", "task": new_task}), 201


# ============================================================================
# PUT /tasks/<id> — Replace a task entirely
# ============================================================================

@app.route("/tasks/<int:task_id>", methods=["PUT"])
def replace_task(task_id):
    """
    Replace a task entirely.
    All fields (title, description, status, priority) must be provided.
    """
    task = find_task(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400

    required = ["title", "description", "status", "priority"]
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({
            "error": "PUT requires all fields",
            "missing": missing
        }), 400

    if data["status"] not in VALID_STATUSES:
        return jsonify({"error": f"Invalid status. Must be one of: {VALID_STATUSES}"}), 400
    if data["priority"] not in VALID_PRIORITIES:
        return jsonify({"error": f"Invalid priority. Must be one of: {VALID_PRIORITIES}"}), 400

    task["title"] = data["title"].strip()
    task["description"] = data["description"].strip()
    task["status"] = data["status"]
    task["priority"] = data["priority"]
    task["updated_at"] = now()

    return jsonify({"message": "Task replaced", "task": task})


# ============================================================================
# PATCH /tasks/<id> — Partially update a task
# ============================================================================

@app.route("/tasks/<int:task_id>", methods=["PATCH"])
def update_task(task_id):
    """
    Partially update a task. Only send the fields you want to change.
    """
    task = find_task(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found"}), 404

    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400

    changes = {}

    if "title" in data:
        changes["title"] = {"from": task["title"], "to": data["title"]}
        task["title"] = data["title"].strip()

    if "description" in data:
        changes["description"] = {"from": task["description"], "to": data["description"]}
        task["description"] = data["description"].strip()

    if "status" in data:
        if data["status"] not in VALID_STATUSES:
            return jsonify({"error": f"Invalid status. Must be one of: {VALID_STATUSES}"}), 400
        changes["status"] = {"from": task["status"], "to": data["status"]}
        task["status"] = data["status"]

    if "priority" in data:
        if data["priority"] not in VALID_PRIORITIES:
            return jsonify({"error": f"Invalid priority. Must be one of: {VALID_PRIORITIES}"}), 400
        changes["priority"] = {"from": task["priority"], "to": data["priority"]}
        task["priority"] = data["priority"]

    if not changes:
        return jsonify({"message": "No valid fields to update"}), 400

    task["updated_at"] = now()

    return jsonify({
        "message": "Task updated",
        "changes": changes,
        "task": task
    })


# ============================================================================
# PATCH /tasks/<id>/complete — Convenience: mark as complete
# ============================================================================

@app.route("/tasks/<int:task_id>/complete", methods=["PATCH"])
def complete_task(task_id):
    """Mark a task as completed."""
    task = find_task(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found"}), 404

    old_status = task["status"]
    task["status"] = "completed"
    task["updated_at"] = now()

    return jsonify({
        "message": f"Task '{task['title']}' marked as completed",
        "previous_status": old_status,
        "task": task
    })


# ============================================================================
# DELETE /tasks/<id> — Delete a task
# ============================================================================

@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    """Delete a task by ID."""
    task = find_task(task_id)
    if not task:
        return jsonify({"error": f"Task {task_id} not found"}), 404

    tasks.remove(task)

    return jsonify({
        "message": f"Task {task_id} ('{task['title']}') deleted",
        "remaining_tasks": len(tasks)
    })


# ============================================================================
# GET /tasks/summary — Statistics
# ============================================================================

@app.route("/tasks/summary", methods=["GET"])
def task_summary():
    """Get a summary of all tasks grouped by status and priority."""
    by_status = {}
    for s in VALID_STATUSES:
        by_status[s] = len([t for t in tasks if t["status"] == s])

    by_priority = {}
    for p in VALID_PRIORITIES:
        by_priority[p] = len([t for t in tasks if t["priority"] == p])

    return jsonify({
        "total_tasks": len(tasks),
        "by_status": by_status,
        "by_priority": by_priority
    })


# ============================================================================
# RUN
# ============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  COMPLETE CRUD API — Task Manager")
    print("=" * 60)
    print()
    print("  Endpoints:")
    print("    GET    /tasks                → List tasks (filter: ?status=, ?priority=)")
    print("    GET    /tasks/<id>           → Get a task")
    print("    GET    /tasks/summary        → Statistics")
    print("    POST   /tasks               → Create a task")
    print("    PUT    /tasks/<id>           → Replace a task")
    print("    PATCH  /tasks/<id>           → Update specific fields")
    print("    PATCH  /tasks/<id>/complete  → Mark as done")
    print("    DELETE /tasks/<id>           → Delete a task")
    print()
    print("  Run the test suite: python test_apis.py")
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)

    app.run(debug=True, port=5000)
