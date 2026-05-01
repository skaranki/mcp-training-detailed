"""
EXAMPLE 2: Calculator MCP Server — Working with Parameters
============================================================

Building on Example 1, this server shows:
  - Multiple tools with typed parameters
  - Different return types (int, float, dict)
  - Input validation and error handling
  - How docstrings guide the AI

Run:
  python 02_calculator_mcp.py

Then ask the AI:
  "What is 15 divided by 4?"
  "Calculate 2 to the power of 10"
  "What's 20% of 150?"
"""

from fastmcp import FastMCP
import math
import os
import asyncio

# Create the server
mcp = FastMCP("Calculator MCP Server")


# ============================================================================
# BASIC ARITHMETIC TOOLS
# ============================================================================

@mcp.tool()
def add(a: float, b: float) -> float:
    """
    Add two numbers.
    
    Args:
        a: First number
        b: Second number
    
    Example: add(10.5, 3.2) → 13.7
    """
    return round(a + b, 10)


@mcp.tool()
def subtract(a: float, b: float) -> float:
    """
    Subtract b from a.
    
    Args:
        a: Number to subtract from
        b: Number to subtract
    
    Example: subtract(10, 3) → 7
    """
    return round(a - b, 10)


@mcp.tool()
def multiply(a: float, b: float) -> float:
    """
    Multiply two numbers.
    
    Args:
        a: First number
        b: Second number
    
    Example: multiply(4, 5) → 20
    """
    return round(a * b, 10)


@mcp.tool()
def divide(a: float, b: float) -> dict:
    """
    Divide a by b. Returns both the result and the remainder.
    
    Args:
        a: Dividend (number to divide)
        b: Divisor (number to divide by) — cannot be zero
    
    Returns:
        Dictionary with 'result' and 'remainder'
    
    Example: divide(10, 3) → {"result": 3.333..., "remainder": 1}
    """
    if b == 0:
        return {"error": "Cannot divide by zero"}
    
    return {
        "result": round(a / b, 10),
        "remainder": round(a % b, 10),
        "integer_division": int(a // b)
    }


# ============================================================================
# ADVANCED MATH TOOLS
# ============================================================================

@mcp.tool()
def power(base: float, exponent: float) -> float:
    """
    Calculate base raised to the power of exponent.
    
    Args:
        base: The base number
        exponent: The power to raise to
    
    Example: power(2, 10) → 1024
    """
    return round(base ** exponent, 10)


@mcp.tool()
def square_root(number: float) -> dict:
    """
    Calculate the square root of a number.
    
    Args:
        number: The number to find the square root of (must be non-negative)
    
    Example: square_root(144) → 12.0
    """
    if number < 0:
        return {"error": "Cannot calculate square root of a negative number"}
    
    return {
        "input": number,
        "square_root": round(math.sqrt(number), 10)
    }


@mcp.tool()
def percentage(value: float, percent: float) -> dict:
    """
    Calculate a percentage of a value.
    
    Args:
        value: The base value
        percent: The percentage to calculate
    
    Example: percentage(200, 15) → 30.0 (15% of 200 is 30)
    """
    result = (value * percent) / 100
    return {
        "calculation": f"{percent}% of {value}",
        "result": round(result, 2)
    }


# ============================================================================
# UTILITY TOOLS
# ============================================================================

@mcp.tool()
def convert_temperature(value: float, from_unit: str, to_unit: str) -> dict:
    """
    Convert temperature between Celsius, Fahrenheit, and Kelvin.
    
    Args:
        value: The temperature value to convert
        from_unit: Source unit - 'C' (Celsius), 'F' (Fahrenheit), or 'K' (Kelvin)
        to_unit: Target unit - 'C', 'F', or 'K'
    
    Example: convert_temperature(100, "C", "F") → 212.0
    """
    from_unit = from_unit.upper()
    to_unit = to_unit.upper()
    valid_units = ["C", "F", "K"]
    
    if from_unit not in valid_units or to_unit not in valid_units:
        return {"error": f"Invalid unit. Use: {valid_units}"}
    
    # Convert to Celsius first
    if from_unit == "C":
        celsius = value
    elif from_unit == "F":
        celsius = (value - 32) * 5 / 9
    else:  # Kelvin
        celsius = value - 273.15
    
    # Convert from Celsius to target
    if to_unit == "C":
        result = celsius
    elif to_unit == "F":
        result = (celsius * 9 / 5) + 32
    else:  # Kelvin
        result = celsius + 273.15
    
    return {
        "input": f"{value}°{from_unit}",
        "output": f"{round(result, 2)}°{to_unit}",
        "result": round(result, 2)
    }


@mcp.tool()
def list_tools() -> dict:
    """
    List all available calculator tools and their descriptions.
    """
    return {
        "server": "Calculator MCP Server",
        "tools": {
            "add": "Add two numbers",
            "subtract": "Subtract b from a",
            "multiply": "Multiply two numbers",
            "divide": "Divide with remainder",
            "power": "Base raised to exponent",
            "square_root": "Square root of a number",
            "percentage": "Calculate percentage of a value",
            "convert_temperature": "Convert between C, F, K",
            "list_tools": "This list"
        }
    }


# ============================================================================
# RUN
# ============================================================================
if __name__ == "__main__":
    port = int(os.getenv("PORT", "8002"))
    
    print("=" * 60)
    print("  MCP SERVER: Calculator")
    print("=" * 60)
    print()
    print("  9 tools available — try asking the AI:")
    print('    "What is 15 divided by 4?"')
    print('    "Calculate 2 to the power of 10"')
    print('    "Convert 98.6 degrees Fahrenheit to Celsius"')
    print('    "What is 20% of 350?"')
    print()
    print(f"  MCP endpoint: http://localhost:{port}/mcp")
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    
    asyncio.run(
        mcp.run_http_async(
            host="0.0.0.0",
            port=port,
            transport="http",
            stateless_http=True
        )
    )
