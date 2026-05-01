# Lesson 2: MCP vs APIs — Side-by-Side Comparison

> You now understand both APIs and MCP individually. This lesson clarifies exactly how they relate, differ, and when to use each.

---

## The Relationship

MCP **uses** HTTP (just like APIs), but they serve different purposes:

```
┌────────────────────────────────────────────────┐
│                                                │
│        REST API                                │
│        "Humans/apps talk to servers"           │
│                                                │
│        ┌──────────┐        ┌──────────┐        │
│        │ Your App │ ─────▶ │ Server   │        │
│        │ (client) │ ◀───── │ (API)    │        │
│        └──────────┘        └──────────┘        │
│                                                │
├────────────────────────────────────────────────┤
│                                                │
│        MCP                                     │
│        "AI talks to servers"                   │
│                                                │
│        ┌──────────┐        ┌──────────┐        │
│        │ AI       │ ─────▶ │ Server   │        │
│        │ (client) │ ◀───── │ (MCP)    │        │
│        └──────────┘        └──────────┘        │
│                                                │
└────────────────────────────────────────────────┘
```

**Key insight:** MCP is essentially an API *designed specifically for AI assistants*.

---

## Feature Comparison

| Feature | REST API | MCP Server |
|---------|----------|------------|
| **Who calls it?** | Humans, apps, scripts | AI assistants (Copilot, Claude) |
| **How to call?** | HTTP requests (GET, POST, etc.) | AI decides automatically |
| **Discovery** | Read API docs manually | AI reads tool descriptions automatically |
| **Parameters** | You specify URL, headers, body | AI figures out parameters from context |
| **Authentication** | API keys, OAuth, tokens | Connection-based (mcp.json config) |
| **Error handling** | HTTP status codes (404, 500) | Tool returns error messages as text |
| **URL design** | Critical (RESTful routes) | Not needed (tools are functions) |
| **Framework** | Flask, Django, FastAPI | FastMCP |

---

## Code Comparison

Let's build the same feature — a calculator — as both an API and an MCP server:

### As a REST API (Flask)

```python
from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/add", methods=["POST"])
def add():
    data = request.get_json()
    result = data["a"] + data["b"]
    return jsonify({"result": result})

@app.route("/multiply", methods=["POST"])
def multiply():
    data = request.get_json()
    result = data["a"] * data["b"]
    return jsonify({"result": result})

# To use it:
# curl -X POST http://localhost:5000/add \
#   -H "Content-Type: application/json" \
#   -d '{"a": 5, "b": 3}'
```

**To use this**, the caller needs to:
1. Know the URL (`/add`)
2. Know the HTTP method (`POST`)
3. Know the data format (`{"a": 5, "b": 3}`)
4. Set the right headers (`Content-Type: application/json`)
5. Parse the response

### As an MCP Server (FastMCP)

```python
from fastmcp import FastMCP

mcp = FastMCP("Calculator")

@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers together."""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """Multiply two numbers together."""
    return a * b

# To use it:
# Just tell the AI: "Add 5 and 3"
# The AI automatically calls: add(a=5, b=3)
```

**To use this**, the user just says:
- *"Add 5 and 3"* → AI calls `add(5, 3)` → Returns `8`
- *"What's 7 times 4?"* → AI calls `multiply(7, 4)` → Returns `28`

### Key Differences in Code

| Aspect | REST API | MCP Server |
|--------|----------|------------|
| Framework | `Flask` | `FastMCP` |
| Decorator | `@app.route("/path", methods=["POST"])` | `@mcp.tool()` |
| Input | `request.get_json()` | Function parameters |
| Output | `jsonify({"result": ...})` | Just `return` the value |
| Documentation | Swagger/OpenAPI (separate) | Docstring (built-in) |
| Lines of code | More (routing, parsing, wrapping) | Less (just the function) |

---

## When to Use Which?

### Use a REST API when:
- Building a **web or mobile application**
- Other **programs/services** need to call your code
- You need **fine-grained control** over HTTP (status codes, headers, caching)
- You're building a **public service** that many clients will use
- You need **versioning** (v1/users, v2/users)

### Use an MCP Server when:
- You want **AI assistants** to use your tools
- The "client" is an **AI that understands natural language**
- You want **self-describing tools** (AI reads docstrings)
- You're building **internal tools** for your team to use via AI
- You want the AI to **chain multiple tools** automatically

### Use Both when:
- You have existing REST APIs and want AI to also interact with them
- Your MCP tools call your own REST APIs behind the scenes

---

## The "Glue" Pattern

A common pattern is to use MCP as a **bridge** to existing APIs:

```
User: "How many open bugs do we have in Jira?"
  │
  ▼
┌──────────┐     ┌──────────────┐     ┌──────────┐
│  AI      │ ──▶ │  MCP Server  │ ──▶ │  Jira    │
│ (Copilot)│     │              │     │  REST API│
│          │ ◀── │  Tool:       │ ◀── │          │
│          │     │  count_bugs()│     │          │
└──────────┘     └──────────────┘     └──────────┘

The MCP server's count_bugs() tool internally calls:
  GET https://jira.company.com/rest/api/2/search?jql=type=Bug+AND+status=Open
```

This is powerful because:
- Users talk to AI in **natural language**
- The MCP server translates that into **API calls**
- The AI formats the response in a **human-friendly way**

---

## Summary

```
REST API                           MCP Server
─────────────────────────────      ─────────────────────────────
Built for: Apps & Programs         Built for: AI Assistants
Called by: Code / HTTP clients     Called by: AI (Copilot, Claude)
Design: URLs + HTTP methods        Design: Functions + docstrings
Input: JSON in request body        Input: Function parameters
Output: JSON response              Output: Return values
Docs: Swagger/OpenAPI              Docs: Docstrings (automatic)
Complexity: Higher                 Complexity: Lower
```

---

## Next Up

Let's look at how MCP works under the hood — the architecture.

→ [Lesson 3: MCP Architecture](03_mcp_architecture.md)
