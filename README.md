# MCP Training — From APIs to AI-Powered Tools

> **A comprehensive, hands-on training course** that takes you from zero API knowledge to building production-ready MCP servers that AI assistants can use.

---

## Who Is This For?

- Developers who want to understand **REST APIs** from scratch
- Anyone curious about the **Model Context Protocol (MCP)**
- Teams building tools that **AI assistants** (GitHub Copilot, Claude, etc.) can call
- No prior API or MCP experience required — we start from the basics

---

## Course Structure

This course is organized into **5 progressive modules**. Complete them in order for the best learning experience.

```
┌─────────────────────────────────────────────────────────────────────┐
│                        LEARNING PATH                                │
│                                                                     │
│   Module 1          Module 2          Module 3          Module 4    │
│  ┌──────────┐     ┌──────────┐     ┌──────────┐     ┌──────────┐  │
│  │   API    │ ──▶ │   API    │ ──▶ │   MCP    │ ──▶ │   MCP    │  │
│  │ Concepts │     │ Hands-On │     │ Concepts │     │ Hands-On │  │
│  └──────────┘     └──────────┘     └──────────┘     └──────────┘  │
│                                                          │         │
│                                                          ▼         │
│                                                    ┌──────────┐   │
│                                                    │  VS Code  │   │
│                                                    │Integration│   │
│                                                    │ Module 5  │   │
│                                                    └──────────┘   │
└─────────────────────────────────────────────────────────────────────┘
```

| Module | Title | What You'll Learn | Time |
|--------|-------|-------------------|------|
| [01](01-api-fundamentals/README.md) | **API Fundamentals** | What APIs are, HTTP methods (GET/POST/PUT/DELETE/PATCH), request/response anatomy | ~45 min |
| [02](02-api-hands-on/README.md) | **API Hands-On** | Build real REST APIs with Flask — from hello-world to full CRUD | ~60 min |
| [03](03-mcp-fundamentals/README.md) | **MCP Fundamentals** | What MCP is, how it differs from APIs, architecture deep-dive | ~30 min |
| [04](04-mcp-hands-on/README.md) | **MCP Hands-On** | Build MCP servers — from simple tools to PDF semantic search | ~60 min |
| [05](05-connecting-to-vscode/README.md) | **VS Code Integration** | Connect your MCP server to GitHub Copilot, test tools live | ~20 min |

---

## Quick Start

### Prerequisites

- **Python 3.10+** installed
- **VS Code** with GitHub Copilot (for Module 5)
- Basic command-line familiarity

### Setup

```bash
# 1. Navigate to the project
cd mcp-training-detailed

# 2. Create a virtual environment (recommended)
python -m venv venv

# On Windows:
venv\Scripts\activate

# On macOS/Linux:
source venv/bin/activate

# 3. Install all dependencies
pip install -r requirements.txt
```

### Start Learning

Open [Module 1: API Fundamentals](01-api-fundamentals/README.md) and follow along!

---

## Project Structure

```
mcp-training-detailed/
│
├── README.md                          ← You are here
├── requirements.txt                   ← All Python dependencies
├── SETUP.md                           ← Detailed environment setup guide
│
├── 01-api-fundamentals/               ← MODULE 1: API Theory
│   ├── README.md                      ← Module overview
│   ├── 01_what_is_an_api.md           ← What APIs are and why they matter
│   ├── 02_http_methods_explained.md   ← GET, POST, PUT, DELETE, PATCH deep-dive
│   └── 03_request_response.md        ← Anatomy of HTTP requests & responses
│
├── 02-api-hands-on/                   ← MODULE 2: Build Real APIs
│   ├── README.md                      ← Module overview
│   ├── 01_hello_api.py                ← Your first API (5 lines!)
│   ├── 02_get_examples.py             ← GET method — reading data
│   ├── 03_post_examples.py            ← POST method — creating data
│   ├── 04_put_patch_delete.py         ← PUT, PATCH, DELETE — update & remove
│   ├── 05_full_crud_api.py            ← Complete Task Manager API
│   └── test_apis.py                   ← Automated test script
│
├── 03-mcp-fundamentals/               ← MODULE 3: MCP Theory
│   ├── README.md                      ← Module overview
│   ├── 01_what_is_mcp.md             ← MCP explained from scratch
│   ├── 02_mcp_vs_api.md              ← Side-by-side comparison with APIs
│   └── 03_mcp_architecture.md        ← How MCP works under the hood
│
├── 04-mcp-hands-on/                   ← MODULE 4: Build MCP Servers
│   ├── README.md                      ← Module overview
│   ├── 01_hello_mcp.py               ← Your first MCP server
│   ├── 02_calculator_mcp.py          ← Tools with parameters & types
│   ├── 03_todo_mcp.py                ← Stateful MCP server (CRUD-like)
│   ├── 04_pdf_search_mcp.py          ← Real-world: PDF + ChromaDB search
│   └── test_mcp_tools.py             ← Test your MCP servers
│
├── 05-connecting-to-vscode/           ← MODULE 5: Use with GitHub Copilot
│   ├── README.md                      ← Step-by-step connection guide
│   ├── sample_mcp_config.json        ← Example mcp.json configuration
│   └── troubleshooting.md            ← Common issues & solutions
│
└── cheatsheet.md                      ← Quick reference card
```

---

## Need Help?

- Check the [Troubleshooting Guide](05-connecting-to-vscode/troubleshooting.md)
- Review the [Cheatsheet](cheatsheet.md) for quick reference
- Each module has its own README with step-by-step instructions

---

**Happy Learning! 🚀**
