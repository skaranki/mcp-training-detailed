"""
EXAMPLE 3: POST Method — Creating Data
=======================================

What you'll learn:
  - How to accept data from the client
  - How to validate incoming data
  - How to create new resources
  - How to return proper status codes (201 Created)

Run this file:
  python 03_post_examples.py

Test it (use curl or the test script):
  curl http://localhost:5000/books                                 (GET all)
  curl -X POST http://localhost:5000/books -H "Content-Type: application/json" -d '{"title":"New Book","author":"You","genre":"tutorial","price":19.99}'
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# ============================================================================
# SAMPLE DATA (same as Example 2)
# ============================================================================

books = [
    {"id": 1, "title": "Python Crash Course",   "author": "Eric Matthes",     "genre": "programming", "price": 29.99},
    {"id": 2, "title": "The Great Gatsby",       "author": "F. Scott Fitzgerald", "genre": "fiction",  "price": 12.99},
    {"id": 3, "title": "Clean Code",             "author": "Robert C. Martin", "genre": "programming", "price": 34.99},
]

# Track the next available ID
next_id = 4

# ============================================================================
# GET /books — List all books (same as before)
# ============================================================================

@app.route("/books", methods=["GET"])
def get_all_books():
    """Return all books."""
    return jsonify({"total": len(books), "books": books})


# ============================================================================
# POST /books — Create a new book
# ============================================================================
# POST is used to CREATE new resources.
#
# The client sends data in the REQUEST BODY (as JSON).
# The server:
#   1. Validates the data
#   2. Assigns an ID
#   3. Stores the new resource
#   4. Returns the created resource with 201 status code

@app.route("/books", methods=["POST"])
def create_book():
    """
    Create a new book.
    
    Expected JSON body:
    {
        "title": "Book Title",      (required)
        "author": "Author Name",    (required)
        "genre": "genre-name",      (required)
        "price": 29.99              (required, must be positive)
    }
    """
    global next_id
    
    # ---- Step 1: Get the JSON data from the request body ----
    data = request.get_json()
    
    # Check if JSON was actually sent
    if data is None:
        return jsonify({
            "error": "Bad Request",
            "message": "Request body must be JSON. Did you set Content-Type: application/json?"
        }), 400
    
    # ---- Step 2: Validate required fields ----
    required_fields = ["title", "author", "genre", "price"]
    missing_fields = [f for f in required_fields if f not in data]
    
    if missing_fields:
        return jsonify({
            "error": "Validation Error",
            "message": f"Missing required fields: {', '.join(missing_fields)}",
            "required_fields": required_fields,
            "example": {
                "title": "My Book",
                "author": "Author Name",
                "genre": "fiction",
                "price": 19.99
            }
        }), 400
    
    # ---- Step 3: Validate data types ----
    if not isinstance(data["title"], str) or len(data["title"].strip()) == 0:
        return jsonify({"error": "title must be a non-empty string"}), 400
    
    if not isinstance(data["price"], (int, float)) or data["price"] <= 0:
        return jsonify({"error": "price must be a positive number"}), 400
    
    # ---- Step 4: Create the new book ----
    new_book = {
        "id": next_id,
        "title": data["title"].strip(),
        "author": data["author"].strip(),
        "genre": data["genre"].strip().lower(),
        "price": round(float(data["price"]), 2)
    }
    
    # Add to our list
    books.append(new_book)
    next_id += 1
    
    # ---- Step 5: Return the created book with 201 status ----
    # 201 = "Created" — the standard response for successful creation
    return jsonify({
        "message": "Book created successfully",
        "book": new_book
    }), 201


# ============================================================================
# POST /books/bulk — Create multiple books at once (bonus example)
# ============================================================================

@app.route("/books/bulk", methods=["POST"])
def create_books_bulk():
    """
    Create multiple books at once.
    
    Expected JSON body:
    {
        "books": [
            {"title": "Book 1", "author": "Author 1", "genre": "fiction", "price": 10.99},
            {"title": "Book 2", "author": "Author 2", "genre": "science", "price": 24.99}
        ]
    }
    """
    global next_id
    
    data = request.get_json()
    if data is None or "books" not in data:
        return jsonify({
            "error": "Expected JSON with 'books' array",
            "example": {
                "books": [
                    {"title": "Book 1", "author": "Author", "genre": "fiction", "price": 10.99}
                ]
            }
        }), 400
    
    created = []
    for book_data in data["books"]:
        # Simple validation
        required = ["title", "author", "genre", "price"]
        if all(f in book_data for f in required):
            new_book = {
                "id": next_id,
                "title": book_data["title"].strip(),
                "author": book_data["author"].strip(),
                "genre": book_data["genre"].strip().lower(),
                "price": round(float(book_data["price"]), 2)
            }
            books.append(new_book)
            created.append(new_book)
            next_id += 1
    
    return jsonify({
        "message": f"Created {len(created)} books",
        "books": created
    }), 201


# ============================================================================
# RUN THE SERVER
# ============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  EXAMPLE 3: POST Method — Creating Data")
    print("=" * 60)
    print()
    print("  Endpoints:")
    print("    GET  /books       → List all books")
    print("    POST /books       → Create a single book")
    print("    POST /books/bulk  → Create multiple books")
    print()
    print("  Try these commands:")
    print()
    print("  # List existing books:")
    print('    curl http://localhost:5000/books')
    print()
    print("  # Create a new book:")
    print('    curl -X POST http://localhost:5000/books \\')
    print('      -H "Content-Type: application/json" \\')
    print('      -d \'{"title":"Learning APIs","author":"You","genre":"tutorial","price":19.99}\'')
    print()
    print("  # Try creating with missing fields (will get error):")
    print('    curl -X POST http://localhost:5000/books \\')
    print('      -H "Content-Type: application/json" \\')
    print('      -d \'{"title":"Incomplete Book"}\'')
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    
    app.run(debug=True, port=5000)
