# Lesson 3: MCP Architecture — How It Works Under the Hood

> This lesson reveals the internals of MCP: how messages flow, what the protocol looks like, and how tools are discovered and called.

---

## The Three-Layer Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                                                                 │
│  LAYER 1: USER                                                  │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  User types: "Search my docs for password requirements"   │  │
│  └───────────────────────────────────────────────────────────┘  │
│                            │                                    │
│                            ▼                                    │
│  LAYER 2: AI (MCP CLIENT)                                       │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  AI Assistant (GitHub Copilot / Claude)                    │  │
│  │                                                           │  │
│  │  1. Understands the user's intent                         │  │
│  │  2. Looks at available MCP tools                          │  │
│  │  3. Decides which tool to call and with what parameters   │  │
│  │  4. Calls the tool                                        │  │
│  │  5. Reads the result                                      │  │
│  │  6. Formulates a human-friendly response                  │  │
│  └───────────────────────────────────────────────────────────┘  │
│                            │                                    │
│                            ▼                                    │
│  LAYER 3: MCP SERVER                                            │
│  ┌───────────────────────────────────────────────────────────┐  │
│  │  Your Python Code                                         │  │
│  │                                                           │  │
│  │  @mcp.tool()                                              │  │
│  │  def search_docs(query: str) -> dict:                     │  │
│  │      # Searches your documents                            │  │
│  │      # Returns relevant results                           │  │
│  │      ...                                                  │  │
│  └───────────────────────────────────────────────────────────┘  │
│                                                                 │
└─────────────────────────────────────────────────────────────────┘
```

---

## Message Flow

When a user asks the AI a question that requires a tool, here's exactly what happens:

### Phase 1: Tool Discovery (happens once, at connection)

```
AI Client                                MCP Server
    │                                        │
    │  ──── "What tools do you have?" ─────▶ │
    │                                        │
    │  ◀──── Tool list: ──────────────────── │
    │        [                               │
    │          {                              │
    │            name: "search_docs",         │
    │            description: "Search docs",  │
    │            parameters: {                │
    │              query: { type: "string" }, │
    │              n_results: { type: "int" } │
    │            }                            │
    │          },                             │
    │          ...                            │
    │        ]                               │
    │                                        │
```

The AI now knows:
- What tools exist
- What each tool does (from the docstring)
- What parameters each tool needs (from type hints)

### Phase 2: Tool Invocation (happens per user request)

```
User: "Find info about password policies in our docs"
    │
    ▼
AI Client                                MCP Server
    │                                        │
    │  AI decides: "I should use             │
    │   search_docs with query=              │
    │   'password policies'"                 │
    │                                        │
    │  ──── Call: search_docs ─────────────▶ │
    │       Parameters:                      │
    │         query = "password policies"    │
    │         n_results = 3                  │
    │                                        │
    │                          Server runs   │
    │                          the function  │
    │                                        │
    │  ◀──── Result: ────────────────────── │
    │        {                               │
    │          "results": [                  │
    │            {"page": 5, "text": "..."},│
    │            {"page": 12, "text": "..."}│
    │          ]                             │
    │        }                               │
    │                                        │
    │  AI formats a human-friendly answer    │
    │                                        │
    ▼
AI: "According to your documents (page 5),
     password policies require..."
```

---

## Transport Mechanisms

MCP supports multiple ways for the client and server to communicate:

### 1. HTTP Transport (most common for remote servers)

```
┌──────────┐    HTTP POST     ┌──────────┐
│  AI      │ ───────────────▶ │  MCP     │
│  Client  │ ◀─────────────── │  Server  │
└──────────┘   JSON response  └──────────┘

Server: mcp.run_http_async(host="0.0.0.0", port=8001)
Config: {"url": "http://localhost:8001/mcp"}
```

**Use when:** Server runs on a different machine, or multiple users need access.

### 2. stdio Transport (for local tools)

```
┌──────────┐   stdin/stdout   ┌──────────┐
│  AI      │ ◀──────────────▶ │  MCP     │
│  Client  │                  │  Server  │
└──────────┘                  └──────────┘

Config: {"command": "python", "args": ["server.py"]}
```

**Use when:** Server runs locally on the user's machine.

---

## MCP Server Components

An MCP server can expose three types of capabilities:

### 1. Tools (most common)

Functions the AI can call to **perform actions** or **get data**.

```python
@mcp.tool()
def search(query: str) -> list:
    """Search the database for matching items."""
    return db.search(query)
```

**Analogy:** Buttons on a remote control — each one does something specific.

### 2. Resources (read-only data)

Static or semi-static data the AI can read.

```python
@mcp.resource("docs://company-policy")
def get_policy():
    """Returns the company policy document."""
    return read_file("policy.md")
```

**Analogy:** Reference documents — the AI can read them but not change them.

### 3. Prompts (conversation templates)

Pre-built conversation starters or templates.

```python
@mcp.prompt()
def code_review(code: str):
    """Template for requesting a code review."""
    return f"Please review this code:\n{code}"
```

**Analogy:** Form templates — standardized ways to ask for things.

> **For this training, we focus on Tools** — they are the most commonly used and most powerful feature.

---

## How the AI Decides Which Tool to Call

This is the key insight that makes MCP powerful. The AI uses the tool's **name** and **docstring** to decide:

```python
@mcp.tool()
def search_security_issues(project: str, severity: str = "high") -> list:
    """
    Search for security vulnerabilities in a project.
    
    Args:
        project: The project name to scan
        severity: Minimum severity level (low, medium, high, critical)
    
    Returns:
        List of security issues found
    """
    ...
```

When a user asks: *"Are there any critical security issues in project Alpha?"*

The AI reads all available tool descriptions and reasons:
1. *"search_security_issues" matches — it searches for security vulnerabilities*
2. *Parameters: project="Alpha", severity="critical"*
3. *Let me call it!*

### Tips for Effective Tool Design

| Do | Don't |
|----|-------|
| Write clear, descriptive docstrings | Leave docstrings empty |
| Use specific function names (`search_docs`) | Use vague names (`do_thing`) |
| Add type hints (`query: str`) | Omit type information |
| Describe parameters in the docstring | Assume the AI knows what params mean |
| Return structured data (dicts/lists) | Return raw unformatted strings |

---

## Security Model

MCP has a clear security boundary:

```
┌───────────────────────────────────────────────┐
│            WHAT AI CAN ACCESS                  │
│                                               │
│  ✅ Only the tools you define with @mcp.tool()│
│  ✅ Only with the parameters the tool accepts │
│  ✅ Only the data the tool returns            │
│                                               │
│            WHAT AI CANNOT ACCESS               │
│                                               │
│  ❌ Your file system (unless a tool exposes it)│
│  ❌ Your database directly                    │
│  ❌ Other network services                    │
│  ❌ Environment variables or secrets          │
│  ❌ Anything not explicitly exposed            │
│                                               │
└───────────────────────────────────────────────┘
```

**You are in full control** of what the AI can do.

---

## Summary

| Concept | Description |
|---------|-------------|
| **Discovery** | AI connects and learns what tools are available |
| **Invocation** | AI calls a tool with parameters it determines from context |
| **Transport** | HTTP (remote) or stdio (local) |
| **Tools** | Functions the AI can call (most important) |
| **Resources** | Read-only data the AI can access |
| **Prompts** | Conversation templates |
| **Security** | AI can only use tools you explicitly define |

---

## What's Next?

Time to build! Let's create MCP servers from scratch.

→ [Module 4: MCP Hands-On](../04-mcp-hands-on/README.md)
