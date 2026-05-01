"""
MCP Test Script — Verify Your MCP Servers
==========================================

This script tests MCP server tools by calling the MCP endpoint directly.
Start your MCP server first, then run this script.

Usage:
  1. Start an MCP server:  python 01_hello_mcp.py
  2. Run this test:        python test_mcp_tools.py
  
  To test a different server, change the PORT below.
"""

import requests
import json
import sys

# Change this to match the server you're testing
PORT = 8001
BASE_URL = f"http://localhost:{PORT}"
MCP_URL = f"{BASE_URL}/mcp"


def separator(title):
    print(f"\n{'='*60}")
    print(f"  {title}")
    print(f"{'='*60}")


def call_tool(tool_name, arguments=None):
    """Call an MCP tool via HTTP and display the result."""
    print(f"\n  >> Calling tool: {tool_name}")
    if arguments:
        print(f"     Arguments: {json.dumps(arguments)}")
    
    # MCP uses JSON-RPC format
    payload = {
        "jsonrpc": "2.0",
        "method": "tools/call",
        "params": {
            "name": tool_name,
            "arguments": arguments or {}
        },
        "id": 1
    }
    
    try:
        resp = requests.post(MCP_URL, json=payload, timeout=10)
    except requests.ConnectionError:
        print(f"  !! Cannot connect to {MCP_URL}")
        print(f"     Is the server running? Start it with: python 01_hello_mcp.py")
        return None
    
    if resp.status_code == 200:
        data = resp.json()
        if "result" in data:
            result = data["result"]
            formatted = json.dumps(result, indent=2, default=str)
            lines = formatted.split("\n")
            for line in lines[:12]:
                print(f"     {line}")
            if len(lines) > 12:
                print(f"     ... ({len(lines)-12} more lines)")
            print(f"  [PASS]")
            return result
        elif "error" in data:
            print(f"  [ERROR] {data['error']}")
            return None
    else:
        print(f"  [FAIL] HTTP {resp.status_code}: {resp.text[:200]}")
        return None


def list_tools():
    """List all available tools from the MCP server."""
    payload = {
        "jsonrpc": "2.0",
        "method": "tools/list",
        "params": {},
        "id": 1
    }
    
    try:
        resp = requests.post(MCP_URL, json=payload, timeout=10)
    except requests.ConnectionError:
        return None
    
    if resp.status_code == 200:
        data = resp.json()
        if "result" in data:
            tools = data["result"].get("tools", [])
            return tools
    return None


def main():
    print()
    print("  MCP TOOL TEST SUITE")
    print(f"  Server: {MCP_URL}")
    
    # Check connection
    try:
        requests.post(MCP_URL, json={"jsonrpc": "2.0", "method": "tools/list", "params": {}, "id": 0}, timeout=3)
    except requests.ConnectionError:
        print(f"\n  ERROR: Cannot connect to {MCP_URL}")
        print(f"  Start the server first: python 01_hello_mcp.py")
        sys.exit(1)
    
    # Discover tools
    separator("Tool Discovery")
    tools = list_tools()
    if tools:
        print(f"\n  Found {len(tools)} tools:")
        for t in tools:
            name = t.get("name", "unknown")
            desc = t.get("description", "No description")
            # Truncate description
            if len(desc) > 60:
                desc = desc[:57] + "..."
            print(f"    - {name}: {desc}")
    else:
        print("  Could not list tools")
    
    # Test each tool (for Hello MCP server)
    separator("Testing: hello_world")
    call_tool("hello_world")
    
    separator("Testing: add_numbers")
    call_tool("add_numbers", {"a": 42, "b": 58})
    
    separator("Testing: get_server_info")
    call_tool("get_server_info")
    
    print(f"\n{'='*60}")
    print(f"  Tests complete!")
    print(f"{'='*60}\n")


if __name__ == "__main__":
    main()
