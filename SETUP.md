# Environment Setup Guide

This guide walks you through setting up your development environment for the entire course.

---

## Step 1: Install Python

You need **Python 3.10 or higher**.

### Check your version
```bash
python --version
```

### Install Python (if needed)
- **Windows**: Download from [python.org](https://www.python.org/downloads/) — check "Add Python to PATH" during install
- **macOS**: `brew install python`
- **Linux**: `sudo apt install python3 python3-pip python3-venv`

---

## Step 2: Create a Virtual Environment

A virtual environment keeps this project's packages isolated from your system Python.

```bash
# Navigate to this project
cd mcp-training-detailed

# Create the virtual environment
python -m venv venv
```

### Activate it

**Windows (Command Prompt):**
```cmd
venv\Scripts\activate
```

**Windows (PowerShell):**
```powershell
venv\Scripts\Activate.ps1
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

You'll see `(venv)` in your terminal prompt when it's active.

---

## Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

This installs:
| Package | Used In | Purpose |
|---------|---------|---------|
| `flask` | Module 2 | Building REST APIs |
| `requests` | Module 2 | Testing APIs from Python |
| `fastmcp` | Module 4 | Building MCP servers |
| `chromadb` | Module 4 | Vector database for semantic search |
| `PyPDF2` | Module 4 | Reading PDF files |

---

## Step 4: Install VS Code Extensions (for Module 5)

For the final module, you need:

1. **GitHub Copilot** — [Install from Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot)
2. **GitHub Copilot Chat** — [Install from Marketplace](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat)

---

## Step 5: Verify Your Setup

Run this quick check:

```bash
python -c "
import flask
import requests
import fastmcp
print('flask:', flask.__version__)
print('requests:', requests.__version__)
print('fastmcp: OK')
print()
print('All dependencies installed successfully!')
"
```

You should see version numbers and a success message.

---

## Troubleshooting

### "python not found"
- Try `python3` instead of `python`
- Make sure Python is in your PATH

### "pip not found"
- Try `python -m pip install -r requirements.txt`

### Permission errors
- On Linux/macOS, don't use `sudo pip` — use a virtual environment instead

### Module not found after install
- Make sure your virtual environment is activated (you see `(venv)` in your prompt)

---

You're all set! Head to [Module 1: API Fundamentals](01-api-fundamentals/README.md) to begin.
