# Lesson 1: What Is MCP?

---

## The One-Sentence Answer

**MCP (Model Context Protocol)** is a standard that lets AI assistants call functions on your server — like giving AI hands to do things in the real world.

---

## The Problem MCP Solves

### Before MCP: AI Was Stuck in a Bubble

Imagine an AI assistant (ChatGPT, GitHub Copilot, Claude). It's smart, but it lives in a bubble:

```
┌─────────────────────────────────────────────┐
│              AI ASSISTANT                    │
│                                             │
│  ✅ Can answer questions                    │
│  ✅ Can generate text / code                │
│  ✅ Can explain concepts                    │
│                                             │
│  ❌ Cannot read your files                  │
│  ❌ Cannot query your database              │
│  ❌ Cannot check your server status         │
│  ❌ Cannot run a security scan              │
│  ❌ Cannot search your documents            │
│                                             │
│   "I'd love to help, but I can't access     │
│    your systems..."                          │
│                                             │
└─────────────────────────────────────────────┘
```

### After MCP: AI Gets Superpowers

With MCP, you define **tools** that the AI can call. Now it can interact with the real world:

```
┌──────────────┐         ┌──────────────┐         ┌──────────────┐
│              │  "Call   │              │  Calls  │              │
│  AI          │  the     │  MCP         │  into   │  YOUR        │
│  Assistant   │ ───────▶ │  Server      │ ───────▶│  SYSTEMS     │
│              │  tool"   │              │         │              │
│  (Copilot,   │         │  (Your code) │         │  - Database  │
│   Claude)    │ ◀─────── │              │ ◀─────── │  - Files     │
│              │ Results  │              │  Data   │  - APIs      │
└──────────────┘         └──────────────┘         └──────────────┘
```

Now the AI can:
- ✅ Query your database: *"Show me all high-priority bugs"*
- ✅ Read and search documents: *"What does the policy say about timeoff?"*
- ✅ Interact with your tools: *"Run the security scan on the main branch"*
- ✅ Perform actions: *"Create a Jira ticket for this bug"*

---

## Real-World Analogy: The Universal Remote

Think of MCP like a **universal remote control**:

| Concept | Analogy |
|---------|---------|
| **AI Assistant** | You, holding the remote |
| **MCP Protocol** | The universal remote itself — speaks to any device |
| **MCP Server** | A specific device (TV, speaker, lights) |
| **Tools** | Buttons on the remote (volume up, change channel, dim lights) |

Without MCP, the AI would need a different "remote" for every system. With MCP, there's **one standard protocol** that works with everything.

---

## MCP Terminology

Let's define the key terms you'll encounter:

### 1. MCP Server
A program you write that exposes **tools** to AI assistants. It runs on your machine or a server.

```python
# This IS an MCP server — it's just Python code!
from fastmcp import FastMCP

mcp = FastMCP("My Server")

@mcp.tool()
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

### 2. Tools
**Functions** that the AI can call. Each tool has:
- A **name** (e.g., `greet`)
- A **description** (the docstring — tells AI what it does)
- **Parameters** (inputs the tool needs)
- A **return value** (what it sends back)

### 3. MCP Client
The AI assistant (GitHub Copilot, Claude, etc.) that discovers and calls your tools. You don't build this — it's built into the AI.

### 4. Transport
How the client and server communicate. Common options:
- **HTTP** — Over the network (like a web API)
- **stdio** — Through standard input/output (local processes)

---

## How MCP Works — Step by Step

```
Step 1: You start your MCP server
┌──────────────────────────────────────────┐
│  $ python my_mcp_server.py               │
│  Server running on http://localhost:8001  │
│  Tools available:                         │
│    - search_docs                          │
│    - get_user_info                        │
│    - run_scan                             │
└──────────────────────────────────────────┘

Step 2: AI assistant connects and discovers tools
┌──────────────────────────────────────────┐
│  AI: "What tools do you have?"           │
│  Server: "I have search_docs,            │
│           get_user_info, run_scan"        │
│  AI: "What does search_docs do?"         │
│  Server: "It searches documents.         │
│           Params: query (str),           │
│           n_results (int, default: 5)"   │
└──────────────────────────────────────────┘

Step 3: User asks the AI a question
┌──────────────────────────────────────────┐
│  User: "What does our security policy    │
│         say about password requirements?"│
│                                          │
│  AI thinks: "I should use the            │
│  search_docs tool to find this."         │
└──────────────────────────────────────────┘

Step 4: AI calls the tool
┌──────────────────────────────────────────┐
│  AI → Server: search_docs(               │
│    query="password requirements policy"  │
│  )                                       │
│                                          │
│  Server: searches documents, returns     │
│  relevant paragraphs                     │
│                                          │
│  Server → AI: "According to section 4.2, │
│  passwords must be at least 12 chars..." │
└──────────────────────────────────────────┘

Step 5: AI responds to the user
┌──────────────────────────────────────────┐
│  AI: "Based on the security policy       │
│  (Section 4.2), passwords must:          │
│  - Be at least 12 characters            │
│  - Include uppercase and lowercase       │
│  - Include a number and special char     │
│  - Be changed every 90 days"            │
└──────────────────────────────────────────┘
```

---

## What Makes MCP Special?

### 1. Standardized Protocol
Before MCP, every AI platform had its own plugin system. MCP is an **open standard** that works across platforms.

### 2. AI Decides When to Use Tools
You don't manually call the tools. The AI reads the user's question and **intelligently decides** which tool to use and what parameters to pass.

### 3. Tools Are Self-Describing
Each tool has a description (docstring) that the AI reads. The AI knows what the tool does, what parameters it needs, and what it returns — all from your code.

### 4. Easy to Build
An MCP server is just Python code with decorators. If you can write a function, you can build an MCP server.

### 5. Secure
The MCP server controls what the AI can do. The AI can only call tools you explicitly define — it can't access anything else.

---

## MCP in the Ecosystem

```
┌─────────────────────────────────────────────────────────────┐
│                                                             │
│   GitHub Copilot ──┐                                        │
│                    ├──▶ MCP Protocol ──▶ Your MCP Server    │
│   Claude Desktop ──┘                                        │
│                                                             │
│   Your MCP Server can connect to:                           │
│     • Databases (PostgreSQL, MongoDB, etc.)                 │
│     • Files on disk (PDFs, logs, configs)                   │
│     • External APIs (Jira, GitHub, Slack)                   │
│     • Internal tools (build systems, scanners)              │
│     • Anything you can write Python code for                │
│                                                             │
└─────────────────────────────────────────────────────────────┘
```

---

## Key Takeaways

| Concept | Summary |
|---------|---------|
| **MCP** | A protocol that lets AI assistants call your functions |
| **MCP Server** | A Python program that exposes tools to AI |
| **Tool** | A function the AI can call (defined with `@mcp.tool()`) |
| **Client** | The AI assistant (Copilot, Claude) that calls your tools |
| **Why it matters** | Bridges the gap between AI's intelligence and your real systems |

---

## Next Up

How does MCP compare to the APIs we just learned about?

→ [Lesson 2: MCP vs APIs](02_mcp_vs_api.md)
