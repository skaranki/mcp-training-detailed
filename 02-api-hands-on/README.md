# Module 2: API Hands-On — Build Real APIs with Flask

> **Goal:** Build working REST APIs, starting from "Hello World" and progressing to a full CRUD application.

---

## Prerequisites

- Completed [Module 1: API Fundamentals](../01-api-fundamentals/README.md)
- Python 3.10+ installed
- Dependencies installed: `pip install -r ../requirements.txt`

---

## Lessons

| # | File | What You'll Build | HTTP Methods |
|---|------|-------------------|--------------|
| 1 | [01_hello_api.py](01_hello_api.py) | Your first API — returns "Hello, World!" | GET |
| 2 | [02_get_examples.py](02_get_examples.py) | Reading data — lists, single items, filtering | GET |
| 3 | [03_post_examples.py](03_post_examples.py) | Creating data — adding new items | GET, POST |
| 4 | [04_put_patch_delete.py](04_put_patch_delete.py) | Update & delete — completing CRUD | GET, PUT, PATCH, DELETE |
| 5 | [05_full_crud_api.py](05_full_crud_api.py) | Complete Task Manager API | ALL methods |

---

## How to Run

Each file is a standalone API server. Run one at a time:

```bash
# Start the server
python 01_hello_api.py

# Server will show: Running on http://127.0.0.1:5000
# Open a NEW terminal to test it
```

## How to Test

### Option 1: Use the test script
```bash
# In a separate terminal (while the server is running)
python test_apis.py
```

### Option 2: Use curl (command line)
```bash
curl http://localhost:5000/
```

### Option 3: Use your browser
Navigate to `http://localhost:5000/` (works for GET requests only)

### Option 4: Use the `requests` library in Python
```python
import requests
response = requests.get("http://localhost:5000/")
print(response.json())
```

---

## What Is Flask?

**Flask** is a lightweight Python library for building web servers and APIs. We use it because:

- It's the **simplest** way to create an API in Python
- Minimal setup — no complex configuration
- Perfect for learning — each example fits in one file
- Industry-standard — used by Netflix, LinkedIn, Pinterest

---

## Start Building

→ [Example 1: Hello API](01_hello_api.py)
