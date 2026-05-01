# Cheatsheet — APIs & MCP Quick Reference

---

## REST API (Flask)

### Minimal API
```python
from flask import Flask, jsonify, request
app = Flask(__name__)

@app.route("/items", methods=["GET"])
def get_items():
    return jsonify({"items": [...]})

@app.route("/items", methods=["POST"])
def create_item():
    data = request.get_json()
    return jsonify({"created": data}), 201

@app.route("/items/<int:id>", methods=["PUT"])
def replace_item(id):
    data = request.get_json()
    return jsonify({"replaced": data})

@app.route("/items/<int:id>", methods=["PATCH"])
def update_item(id):
    data = request.get_json()
    return jsonify({"updated": data})

@app.route("/items/<int:id>", methods=["DELETE"])
def delete_item(id):
    return jsonify({"deleted": id})

app.run(debug=True, port=5000)
```

### HTTP Methods at a Glance
```
GET     /items       → Read all         → 200 OK
GET     /items/1     → Read one         → 200 OK | 404
POST    /items       → Create new       → 201 Created
PUT     /items/1     → Replace entirely  → 200 OK
PATCH   /items/1     → Update partially  → 200 OK
DELETE  /items/1     → Remove           → 204 No Content
```

### Status Codes
```
200  OK               — Success
201  Created           — POST success
204  No Content        — DELETE success
400  Bad Request       — Client sent bad data
401  Unauthorized      — Not logged in
403  Forbidden         — No permission
404  Not Found         — Resource doesn't exist
500  Server Error      — Something broke
```

### Testing APIs
```bash
# GET
curl http://localhost:5000/items

# POST
curl -X POST http://localhost:5000/items \
  -H "Content-Type: application/json" \
  -d '{"name":"New Item"}'

# PUT
curl -X PUT http://localhost:5000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Replaced"}'

# PATCH
curl -X PATCH http://localhost:5000/items/1 \
  -H "Content-Type: application/json" \
  -d '{"name":"Updated"}'

# DELETE
curl -X DELETE http://localhost:5000/items/1
```

---

## MCP Server (FastMCP)

### Minimal MCP Server
```python
from fastmcp import FastMCP
import asyncio

mcp = FastMCP("My Server")

@mcp.tool()
def my_tool(param: str) -> str:
    """Describe what this tool does. This docstring is critical!"""
    return f"Result: {param}"

if __name__ == "__main__":
    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=8001,
            transport="http",
            stateless_http=True
        )
    )
```

### Tool Patterns
```python
# No parameters
@mcp.tool()
def status() -> str:
    """Get server status."""
    return "OK"

# With parameters
@mcp.tool()
def search(query: str, limit: int = 5) -> list:
    """Search items. query=search text, limit=max results."""
    return results[:limit]

# Returning a dict
@mcp.tool()
def get_info() -> dict:
    """Get detailed information."""
    return {"name": "value", "count": 42}

# With validation
@mcp.tool()
def create(name: str, priority: str = "medium") -> dict:
    """Create an item. priority must be: low, medium, high."""
    if priority not in ["low", "medium", "high"]:
        return {"error": "Invalid priority"}
    return {"created": name, "priority": priority}
```

### VS Code Connection (mcp.json)
```json
{
    "servers": {
        "my-server": {
            "url": "http://localhost:8001/mcp",
            "type": "http"
        }
    }
}
```

### Quick Reference
```
Library:    pip install fastmcp
Import:     from fastmcp import FastMCP
Create:     mcp = FastMCP("Name")
Tool:       @mcp.tool()
Run:        asyncio.run(mcp.run_http_async(...))
Endpoint:   http://localhost:PORT/mcp
Config:     mcp.json in VS Code user settings
```

---

## API vs MCP — When to Use Which

```
Need a web/mobile backend?         → REST API
Need AI to use your tools?         → MCP Server
Need both?                         → MCP server that calls your REST API
Building for programs/scripts?     → REST API
Building for natural language?     → MCP Server
```

---

## Project Ports (This Training)

```
Port 5000  → Flask API examples (Module 2)
Port 8001  → Hello MCP Server (Module 4, Example 1)
Port 8002  → Calculator MCP Server (Module 4, Example 2)
Port 8003  → Todo Manager MCP Server (Module 4, Example 3)
Port 8004  → PDF Search MCP Server (Module 4, Example 4)
```
