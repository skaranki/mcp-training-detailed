# Troubleshooting Guide

Common issues and their solutions when working with MCP servers.

---

## Connection Issues

### "Cannot connect to MCP server"

**Symptoms:** VS Code shows the server as disconnected. Tools don't appear.

**Solutions:**

1. **Is the server running?**
   ```bash
   # Check if the port is in use
   # Windows:
   netstat -ano | findstr :8001
   
   # macOS/Linux:
   lsof -i :8001
   ```
   If nothing is listening, start the server:
   ```bash
   python 01_hello_mcp.py
   ```

2. **Is the URL correct in mcp.json?**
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
   Common mistakes:
   - Missing `/mcp` at the end of the URL
   - Wrong port number
   - Using `https` instead of `http` for local servers
   - Missing `"type": "http"`

3. **Reload VS Code after editing mcp.json**
   - Press `Ctrl+Shift+P` → "Reload Window"

---

### "Tools not showing up"

**Solutions:**

1. **Check the Output panel**
   - View → Output → Select "MCP" from dropdown
   - Look for error messages

2. **Restart the MCP server**
   - Stop (Ctrl+C) and restart the server
   - Reload VS Code

3. **Verify tools exist**
   ```bash
   # Quick test — should return tool list
   curl -X POST http://localhost:8001/mcp \
     -H "Content-Type: application/json" \
     -d '{"jsonrpc":"2.0","method":"tools/list","params":{},"id":1}'
   ```

---

## Server Startup Issues

### "Address already in use"

**Cause:** Another process is already using the port.

**Solutions:**

1. **Use a different port:**
   ```bash
   PORT=8010 python 01_hello_mcp.py
   ```

2. **Find and stop the existing process:**
   ```bash
   # Windows:
   netstat -ano | findstr :8001
   taskkill /PID <pid> /F
   
   # macOS/Linux:
   lsof -i :8001
   kill <pid>
   ```

---

### "ModuleNotFoundError: No module named 'fastmcp'"

**Cause:** Dependencies not installed.

**Solution:**
```bash
# Make sure your virtual environment is active
# Windows:
venv\Scripts\activate

# Then install:
pip install -r requirements.txt
```

---

### "ModuleNotFoundError: No module named 'chromadb'"

**Cause:** ChromaDB only needed for Example 4.

**Solution:**
```bash
pip install chromadb PyPDF2
```

---

## Runtime Issues

### "Tool returns an error"

1. **Check the server's terminal** — error details are often printed there
2. **Verify input parameters** — the AI might be passing wrong types
3. **Check the tool's docstring** — does it match what you expect?

### "AI doesn't use the right tool"

The AI picks tools based on their **names and docstrings**. To improve accuracy:

1. Use **descriptive tool names**: `search_documents` instead of `search`
2. Write **detailed docstrings** explaining what the tool does
3. Include **example usage** in the docstring
4. Add **parameter descriptions** in the Args section

---

## Still Stuck?

1. Check the server logs (terminal where the server is running)
2. Try the test scripts: `python test_mcp_tools.py`
3. Verify with curl that the server responds
4. Restart both the server and VS Code
