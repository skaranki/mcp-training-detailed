"""
EXAMPLE 1: Your First MCP Server — Hello World
=================================================

This is the simplest possible MCP server. If you can read this, you can build MCP.

What you'll learn:
  1. How to import FastMCP
  2. How to create an MCP server object
  3. How to define tools using @mcp.tool()
  4. How to run the server

This example is based on the basic_mcp_server from mcp-training/example1.

Run:
  python 01_hello_mcp.py

Then connect from VS Code (see Module 5) and ask Copilot:
  "Call the hello_world tool"
  "Add 10 and 25"
  "Get server info"
"""

# ============================================================================
# STEP 1: IMPORT
# ============================================================================
# FastMCP is the library that makes building MCP servers easy.
# It handles all the protocol details — you just write Python functions.

from fastmcp import FastMCP
import os
import asyncio

# ============================================================================
# STEP 2: CREATE THE SERVER
# ============================================================================
# Create your MCP server and give it a name.
# This name shows up in AI assistants when they list connected servers.

mcp = FastMCP("My First MCP Server")

# That's it! You now have an MCP server. It just doesn't have any tools yet.


# ============================================================================
# STEP 3: DEFINE TOOLS
# ============================================================================
# Tools are Python functions decorated with @mcp.tool().
# The AI assistant will be able to call these functions.
#
# Three things matter for each tool:
#   1. Function name → becomes the tool name the AI sees
#   2. Docstring     → tells the AI what this tool does (CRITICAL!)
#   3. Type hints    → tell the AI what parameters are expected


# --- Tool 1: No parameters, returns a string ---

@mcp.tool()
def hello_world() -> str:
    """
    Returns a friendly greeting message.
    
    Use this tool to verify the MCP server is working.
    No parameters needed — just call it!
    """
    return "Hello from your first MCP server! Everything is working."


# --- Tool 2: Two parameters, returns an integer ---

@mcp.tool()
def add_numbers(a: int, b: int) -> int:
    """
    Add two numbers together and return the sum.
    
    Args:
        a: The first number
        b: The second number
    
    Returns:
        The sum of a and b
    
    Example:
        add_numbers(5, 3) → 8
    """
    return a + b


# --- Tool 3: No parameters, returns a dictionary ---

@mcp.tool()
def get_server_info() -> dict:
    """
    Get information about this MCP server.
    
    Returns details about the server including its name,
    version, and available tools.
    """
    return {
        "server_name": "My First MCP Server",
        "version": "1.0.0",
        "description": "A basic MCP server for learning",
        "tools_available": [
            "hello_world — Returns a greeting",
            "add_numbers — Adds two numbers",
            "get_server_info — Returns this information"
        ],
        "built_with": "FastMCP (Python)"
    }


# ============================================================================
# STEP 4: RUN THE SERVER
# ============================================================================
# This starts the server and makes it available for AI assistants to connect.

if __name__ == "__main__":
    port = int(os.getenv("PORT", "8001"))
    
    print("=" * 60)
    print("  MCP SERVER: My First MCP Server")
    print("=" * 60)
    print()
    print("  Available tools:")
    print("    1. hello_world     → Returns a greeting")
    print("    2. add_numbers     → Adds two numbers (a + b)")
    print("    3. get_server_info → Returns server details")
    print()
    print(f"  Server running at: http://localhost:{port}")
    print(f"  MCP endpoint:      http://localhost:{port}/mcp")
    print()
    print("  To connect from VS Code, add this to mcp.json:")
    print('  {')
    print('    "servers": {')
    print('      "my-first-mcp": {')
    print(f'        "url": "http://localhost:{port}/mcp",')
    print('        "type": "http"')
    print('      }')
    print('    }')
    print('  }')
    print()
    print("  Press Ctrl+C to stop the server")
    print("=" * 60)
    
    # Start the HTTP server
    # - host="0.0.0.0" makes it accessible from other machines
    # - transport="http" uses HTTP protocol
    # - stateless_http=True means each request is independent
    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=port,
            transport="http",
            stateless_http=True
        )
    )
