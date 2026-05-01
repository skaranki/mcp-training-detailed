"""
API Test Script — Test Every HTTP Method
=========================================

This script tests the Task Manager API (05_full_crud_api.py).
Start the server first, then run this script in a separate terminal.

Usage:
  1. In terminal 1:  python 05_full_crud_api.py
  2. In terminal 2:  python test_apis.py
"""

import requests
import sys

BASE_URL = "http://localhost:5000"


def separator(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")


def test_request(method, path, expected_status, json_data=None, description=""):
    """Helper: make a request and print the result."""
    url = f"{BASE_URL}{path}"
    label = f"{method.upper()} {path}"
    if description:
        label += f" — {description}"
    
    print(f"\n  >> {label}")
    
    try:
        resp = getattr(requests, method.lower())(url, json=json_data, timeout=5)
    except requests.ConnectionError:
        print(f"  !! Connection refused. Is the server running on {BASE_URL}?")
        return None
    
    status_ok = resp.status_code == expected_status
    icon = "PASS" if status_ok else "FAIL"
    print(f"  [{icon}] Status: {resp.status_code} (expected {expected_status})")
    
    if resp.text:
        try:
            data = resp.json()
            # Print a compact version
            import json
            compact = json.dumps(data, indent=2)
            # Limit output to first 8 lines
            lines = compact.split("\n")
            if len(lines) > 8:
                print(f"  Response: {chr(10).join(lines[:8])}")
                print(f"  ... ({len(lines)-8} more lines)")
            else:
                print(f"  Response: {compact}")
        except Exception:
            print(f"  Response: {resp.text[:200]}")
    
    return resp


def main():
    print()
    print("  API TEST SUITE")
    print("  Testing: Task Manager API (05_full_crud_api.py)")
    print(f"  Server:  {BASE_URL}")
    
    # ---- Check server is running ----
    try:
        requests.get(f"{BASE_URL}/tasks", timeout=3)
    except requests.ConnectionError:
        print(f"\n  ERROR: Cannot connect to {BASE_URL}")
        print("  Make sure the server is running:")
        print("    python 05_full_crud_api.py")
        sys.exit(1)
    
    passed = 0
    failed = 0
    
    def check(resp, expected):
        nonlocal passed, failed
        if resp and resp.status_code == expected:
            passed += 1
        else:
            failed += 1

    # ---- TEST: GET all tasks ----
    separator("1. GET — Read all tasks")
    r = test_request("GET", "/tasks", 200, description="List all tasks")
    check(r, 200)

    # ---- TEST: GET single task ----
    separator("2. GET — Read single task")
    r = test_request("GET", "/tasks/1", 200, description="Get task #1")
    check(r, 200)
    r = test_request("GET", "/tasks/999", 404, description="Get non-existent task")
    check(r, 404)

    # ---- TEST: GET with filters ----
    separator("3. GET — Filter tasks")
    r = test_request("GET", "/tasks?status=pending", 200, description="Filter by status")
    check(r, 200)
    r = test_request("GET", "/tasks?priority=high", 200, description="Filter by priority")
    check(r, 200)

    # ---- TEST: POST create task ----
    separator("4. POST — Create new tasks")
    r = test_request("POST", "/tasks", 201,
                     json_data={"title": "Test task", "description": "Created by test script", "priority": "low"},
                     description="Create a valid task")
    check(r, 201)
    
    r = test_request("POST", "/tasks", 400,
                     json_data={"description": "Missing title"},
                     description="Missing required field (should fail)")
    check(r, 400)

    # ---- TEST: PUT replace task ----
    separator("5. PUT — Replace task entirely")
    r = test_request("PUT", "/tasks/2", 200,
                     json_data={
                         "title": "Updated via PUT",
                         "description": "Completely replaced",
                         "status": "completed",
                         "priority": "low"
                     },
                     description="Replace all fields")
    check(r, 200)
    
    r = test_request("PUT", "/tasks/2", 400,
                     json_data={"title": "Only title"},
                     description="Missing fields (should fail)")
    check(r, 400)

    # ---- TEST: PATCH update task ----
    separator("6. PATCH — Partial update")
    r = test_request("PATCH", "/tasks/3", 200,
                     json_data={"priority": "high"},
                     description="Update only priority")
    check(r, 200)
    
    r = test_request("PATCH", "/tasks/3", 200,
                     json_data={"title": "Updated title", "status": "in-progress"},
                     description="Update title and status")
    check(r, 200)

    # ---- TEST: PATCH complete ----
    separator("7. PATCH — Mark task complete")
    r = test_request("PATCH", "/tasks/3/complete", 200, description="Mark task #3 complete")
    check(r, 200)

    # ---- TEST: DELETE ----
    separator("8. DELETE — Remove a task")
    r = test_request("DELETE", "/tasks/1", 200, description="Delete task #1")
    check(r, 200)
    r = test_request("DELETE", "/tasks/999", 404, description="Delete non-existent (should fail)")
    check(r, 404)

    # ---- TEST: Summary ----
    separator("9. GET — Summary statistics")
    r = test_request("GET", "/tasks/summary", 200, description="Get task summary")
    check(r, 200)

    # ---- TEST: Final state ----
    separator("10. Final state — all remaining tasks")
    r = test_request("GET", "/tasks", 200, description="List all remaining tasks")
    check(r, 200)

    # ---- RESULTS ----
    print(f"\n{'='*60}")
    print(f"  RESULTS: {passed} passed, {failed} failed, {passed+failed} total")
    print(f"{'='*60}\n")
    
    sys.exit(0 if failed == 0 else 1)


if __name__ == "__main__":
    main()
