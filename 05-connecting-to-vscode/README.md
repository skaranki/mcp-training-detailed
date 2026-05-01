# Module 5: Connecting MCP Servers to VS Code

> **Goal:** Connect your MCP servers to GitHub Copilot in VS Code and use them with natural language.

---

## Prerequisites

- Completed [Module 4: MCP Hands-On](../04-mcp-hands-on/README.md)
- VS Code with **GitHub Copilot** and **GitHub Copilot Chat** extensions installed
- An MCP server running (any example from Module 4)

---

## Step-by-Step Guide

### Step 1: Start Your MCP Server

Open a terminal and start one of the servers from Module 4:

```bash
cd 04-mcp-hands-on
python 01_hello_mcp.py
```

You'll see output like:
```
  MCP endpoint: http://localhost:8001/mcp
```

**Keep this terminal running** — the server must stay active.

---

### Step 2: Create or Edit `mcp.json`

VS Code uses a file called `mcp.json` to know about your MCP servers.

#### Where is this file?

**User-level** (applies to all workspaces):
```
Windows:  %APPDATA%\Code\User\mcp.json
macOS:    ~/Library/Application Support/Code/User/mcp.json
Linux:    ~/.config/Code/User/mcp.json
```

**Workspace-level** (applies to current project only):
```
.vscode/mcp.json   (in your project root)
```

#### What to put in it

For an HTTP-based MCP server (like our examples):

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

You can add multiple servers:

```json
{
    "servers": {
        "hello-mcp": {
            "url": "http://localhost:8001/mcp",
            "type": "http"
        },
        "calculator": {
            "url": "http://localhost:8002/mcp",
            "type": "http"
        },
        "todo-manager": {
            "url": "http://localhost:8003/mcp",
            "type": "http"
        },
        "pdf-search": {
            "url": "http://localhost:8004/mcp",
            "type": "http"
        }
    }
}
```

See [sample_mcp_config.json](sample_mcp_config.json) for a complete example.

---

### Step 3: Reload VS Code

After saving `mcp.json`, reload VS Code:
1. Press `Ctrl+Shift+P` (or `Cmd+Shift+P` on Mac)
2. Type "Reload Window"
3. Press Enter

---

### Step 4: Verify Connection

1. Press `Ctrl+Shift+P`
2. Type "MCP: List Servers"
3. You should see your server listed

Or check the **Output** panel:
1. View → Output (or `Ctrl+Shift+U`)
2. Select "MCP" from the dropdown
3. Look for "Connected to..." messages

---

### Step 5: Use Your Tools!

Open **GitHub Copilot Chat** (`Ctrl+Shift+I` or click the Copilot icon) and try:

#### Hello MCP (port 8001):
```
Call the hello_world tool
Add 42 and 58 using the add_numbers tool
What tools are available on the server?
```

#### Calculator (port 8002):
```
What is 15 divided by 4?
Calculate 2 to the power of 10
Convert 100 degrees Celsius to Fahrenheit
What is 15% of 240?
```

#### Todo Manager (port 8003):
```
Show me all my todos
Add a new high-priority todo: Review pull requests
Mark todo 2 as complete
How many pending tasks do I have?
Delete todo 1
```

#### PDF Search (port 8004):
```
Load the PDF at C:/path/to/document.pdf
What does the document say about security policies?
How many documents are loaded?
```

---

## Running Multiple Servers

You can run all servers simultaneously — each on a different port:

```bash
# Terminal 1
python 04-mcp-hands-on/01_hello_mcp.py         # Port 8001

# Terminal 2
python 04-mcp-hands-on/02_calculator_mcp.py     # Port 8002

# Terminal 3
python 04-mcp-hands-on/03_todo_mcp.py           # Port 8003

# Terminal 4
python 04-mcp-hands-on/04_pdf_search_mcp.py     # Port 8004
```

The AI can use tools from **all connected servers** simultaneously!

---

## How the AI Picks Tools

When you ask a question, the AI:

1. **Reads your question** — understands what you're asking
2. **Scans all available tools** — from all connected MCP servers
3. **Matches intent to tools** — based on tool names and docstrings
4. **Calls the best tool** — with appropriate parameters
5. **Reads the result** — and formulates a human-friendly answer

Example:
```
You: "What is 20% of 350?"

AI thinks:
  → Looking at available tools...
  → "percentage" tool from Calculator server matches
  → Parameters: value=350, percent=20
  → Calling percentage(350, 20)
  → Got result: {"result": 70.0}
  
AI: "20% of 350 is 70."
```

---

## Troubleshooting

See [troubleshooting.md](troubleshooting.md) for solutions to common issues.

---

## Congratulations!

You've completed the entire training course! You now know:

- ✅ What APIs are and how HTTP methods (GET, POST, PUT, PATCH, DELETE) work
- ✅ How to build REST APIs with Flask
- ✅ What MCP is and how it differs from APIs
- ✅ How to build MCP servers with FastMCP
- ✅ How to connect MCP servers to VS Code and GitHub Copilot

Check the [Cheatsheet](../cheatsheet.md) for a quick reference you can keep handy.
