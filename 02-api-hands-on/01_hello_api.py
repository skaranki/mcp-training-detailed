"""
EXAMPLE 1: Your First API — Hello World
========================================

What you'll learn:
  - How to create the simplest possible API
  - How to define a route (endpoint)
  - How to return a JSON response

Run this file:
  python 01_hello_api.py

Test it:
  Open your browser to: http://localhost:5000/
  Or use curl:  curl http://localhost:5000/
"""

# ============================================================================
# STEP 1: Import Flask
# ============================================================================
# Flask is a library that lets you create web servers in Python.
# It handles all the networking — you just define what to do when
# someone visits a URL.

from flask import Flask, jsonify

# ============================================================================
# STEP 2: Create the application
# ============================================================================
# This creates your web server. __name__ tells Flask the name of this module.

app = Flask(__name__)

# ============================================================================
# STEP 3: Define a route (endpoint)
# ============================================================================
# @app.route("/") means: "When someone visits http://localhost:5000/, run this function"
#
# Think of it like this:
#   URL               →  Function
#   /                  →  hello_world()
#   /about             →  about()
#   /users             →  get_users()

@app.route("/")
def hello_world():
    """
    The simplest API endpoint.
    
    Returns a JSON greeting when you visit http://localhost:5000/
    """
    return jsonify({
        "message": "Hello, World! This is your first API!",
        "status": "success"
    })


@app.route("/about")
def about():
    """
    A second endpoint to show that APIs can have multiple routes.
    
    Visit: http://localhost:5000/about
    """
    return jsonify({
        "app_name": "My First API",
        "version": "1.0.0",
        "author": "Your Name",
        "description": "A simple Flask API for learning"
    })


# ============================================================================
# STEP 4: Run the server
# ============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  EXAMPLE 1: Hello World API")
    print("=" * 60)
    print()
    print("  Your API is starting...")
    print()
    print("  Test these URLs in your browser or with curl:")
    print("    http://localhost:5000/       → Hello World greeting")
    print("    http://localhost:5000/about  → About this API")
    print()
    print("  Press Ctrl+C to stop the server")
    print("=" * 60)
    
    # debug=True means:
    #   - Auto-restarts when you change the code
    #   - Shows helpful error messages
    app.run(debug=True, port=5000)
