# Module 4: MCP Hands-On — Build Real MCP Servers

> **Goal:** Build working MCP servers, starting from "Hello World" and progressing to a PDF semantic search engine.

---

## Prerequisites

- Completed [Module 3: MCP Fundamentals](../03-mcp-fundamentals/README.md)
- Dependencies installed: `pip install -r ../requirements.txt`

---

## Lessons

| # | File | What You'll Build | Concepts |
|---|------|-------------------|----------|
| 1 | [01_hello_mcp.py](01_hello_mcp.py) | Your first MCP server — 3 simple tools | `@mcp.tool()`, server setup, running |
| 2 | [02_calculator_mcp.py](02_calculator_mcp.py) | Calculator with typed parameters | Type hints, validation, multiple operations |
| 3 | [03_todo_mcp.py](03_todo_mcp.py) | Stateful Todo Manager | State management, CRUD via tools |
| 4 | [04_pdf_search_mcp.py](04_pdf_search_mcp.py) | PDF Semantic Search Engine | ChromaDB, embeddings, real-world use case |

---

## How to Run an MCP Server

### Step 1: Start the server

```bash
cd 04-mcp-hands-on
python 01_hello_mcp.py
```

The server will start and print its URL (e.g., `http://localhost:8001`).

### Step 2: Connect from VS Code

Add the server to your VS Code `mcp.json` (see [Module 5](../05-connecting-to-vscode/README.md) for details):

```json
{
    "servers": {
        "my-training-server": {
            "url": "http://localhost:8001/mcp",
            "type": "http"
        }
    }
}
```

### Step 3: Test the tools

Ask GitHub Copilot:
- *"Call the hello_world tool"*
- *"Add 5 and 3"*
- *"What tools are available?"*

### Step 4: Test from command line

```bash
python test_mcp_tools.py
```

---

## How Each Example Builds on the Previous

```
Example 1: Hello MCP
  └── Learn: @mcp.tool(), return values, running a server

Example 2: Calculator
  └── Learn: Parameters, type hints, error handling, multiple tools

Example 3: Todo Manager
  └── Learn: State (server memory), CRUD operations, structured data

Example 4: PDF Search
  └── Learn: External libraries, real-world use case, embeddings
```

---

## Start Building

→ [Example 1: Hello MCP](01_hello_mcp.py)
