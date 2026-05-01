"""
EXAMPLE 4: PUT, PATCH, DELETE — Update & Remove Data
=====================================================

What you'll learn:
  - PUT: Replace an entire resource
  - PATCH: Update specific fields only
  - DELETE: Remove a resource
  - The critical difference between PUT and PATCH

Run this file:
  python 04_put_patch_delete.py

Test it:
  # See all books
  curl http://localhost:5000/books

  # PUT — Replace book #1 entirely
  curl -X PUT http://localhost:5000/books/1 -H "Content-Type: application/json" -d '{"title":"New Title","author":"New Author","genre":"science","price":49.99}'

  # PATCH — Update just the price of book #2
  curl -X PATCH http://localhost:5000/books/2 -H "Content-Type: application/json" -d '{"price":14.99}'

  # DELETE — Remove book #3
  curl -X DELETE http://localhost:5000/books/3
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# ============================================================================
# SAMPLE DATA
# ============================================================================

books = [
    {"id": 1, "title": "Python Crash Course",   "author": "Eric Matthes",        "genre": "programming", "price": 29.99},
    {"id": 2, "title": "The Great Gatsby",       "author": "F. Scott Fitzgerald", "genre": "fiction",     "price": 12.99},
    {"id": 3, "title": "Clean Code",             "author": "Robert C. Martin",    "genre": "programming", "price": 34.99},
    {"id": 4, "title": "1984",                   "author": "George Orwell",       "genre": "fiction",     "price": 9.99},
]

next_id = 5

# Helper function: find a book by ID
def find_book(book_id):
    return next((b for b in books if b["id"] == book_id), None)


# ============================================================================
# GET /books — List all (for reference)
# ============================================================================

@app.route("/books", methods=["GET"])
def get_all_books():
    return jsonify({"total": len(books), "books": books})

@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    book = find_book(book_id)
    if not book:
        return jsonify({"error": f"Book {book_id} not found"}), 404
    return jsonify(book)


# ============================================================================
# POST /books — Create (for reference)
# ============================================================================

@app.route("/books", methods=["POST"])
def create_book():
    global next_id
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    
    required = ["title", "author", "genre", "price"]
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({"error": f"Missing fields: {', '.join(missing)}"}), 400
    
    new_book = {
        "id": next_id,
        "title": data["title"],
        "author": data["author"],
        "genre": data["genre"],
        "price": float(data["price"])
    }
    books.append(new_book)
    next_id += 1
    return jsonify({"message": "Created", "book": new_book}), 201


# ============================================================================
# PUT /books/<id> — REPLACE a book entirely
# ============================================================================
# PUT replaces ALL fields of a resource.
# You MUST send ALL fields in the request body.
# Any field you don't send will be lost.
#
# Think of it like erasing a whiteboard and rewriting everything.

@app.route("/books/<int:book_id>", methods=["PUT"])
def update_book_put(book_id):
    """
    Replace a book entirely.
    
    ALL fields (title, author, genre, price) must be provided.
    The book's ID stays the same, but everything else is replaced.
    """
    book = find_book(book_id)
    if not book:
        return jsonify({"error": f"Book {book_id} not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    
    # PUT requires ALL fields (it's a complete replacement)
    required = ["title", "author", "genre", "price"]
    missing = [f for f in required if f not in data]
    if missing:
        return jsonify({
            "error": "PUT requires ALL fields",
            "missing": missing,
            "hint": "Use PATCH if you only want to update some fields"
        }), 400
    
    # Replace all fields (ID stays the same)
    book["title"]  = data["title"]
    book["author"] = data["author"]
    book["genre"]  = data["genre"]
    book["price"]  = float(data["price"])
    
    return jsonify({
        "message": f"Book {book_id} fully replaced",
        "book": book
    })


# ============================================================================
# PATCH /books/<id> — UPDATE specific fields only
# ============================================================================
# PATCH updates only the fields you send.
# Fields you don't send remain unchanged.
#
# Think of it like using correction tape on a document — you only
# change the specific parts that need updating.

@app.route("/books/<int:book_id>", methods=["PATCH"])
def update_book_patch(book_id):
    """
    Partially update a book.
    
    Send only the fields you want to change.
    All other fields remain untouched.
    """
    book = find_book(book_id)
    if not book:
        return jsonify({"error": f"Book {book_id} not found"}), 404
    
    data = request.get_json()
    if not data:
        return jsonify({"error": "JSON body required"}), 400
    
    # Track what changed for the response
    changes = {}
    
    # Only update fields that were actually sent
    allowed_fields = ["title", "author", "genre", "price"]
    for field in allowed_fields:
        if field in data:
            old_value = book[field]
            new_value = data[field]
            if field == "price":
                new_value = float(new_value)
            book[field] = new_value
            changes[field] = {"from": old_value, "to": new_value}
    
    if not changes:
        return jsonify({
            "message": "No valid fields provided to update",
            "updatable_fields": allowed_fields
        }), 400
    
    return jsonify({
        "message": f"Book {book_id} partially updated",
        "changes": changes,
        "book": book
    })


# ============================================================================
# DELETE /books/<id> — Remove a book
# ============================================================================
# DELETE removes a resource from the server.
# Returns 204 (No Content) on success — there's nothing to send back.

@app.route("/books/<int:book_id>", methods=["DELETE"])
def delete_book(book_id):
    """
    Delete a book by ID.
    
    Returns 204 No Content on success.
    Returns 404 if the book doesn't exist.
    """
    book = find_book(book_id)
    if not book:
        return jsonify({"error": f"Book {book_id} not found"}), 404
    
    books.remove(book)
    
    # 204 = No Content (success, nothing to return)
    # Some APIs return the deleted item; we return a confirmation message
    return jsonify({
        "message": f"Book {book_id} ('{book['title']}') deleted successfully",
        "remaining_books": len(books)
    })


# ============================================================================
# RUN THE SERVER
# ============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  EXAMPLE 4: PUT, PATCH, DELETE")
    print("=" * 60)
    print()
    print("  Endpoints:")
    print("    GET    /books       → List all books")
    print("    GET    /books/<id>  → Get a book")
    print("    POST   /books       → Create a book")
    print("    PUT    /books/<id>  → Replace a book entirely")
    print("    PATCH  /books/<id>  → Update specific fields")
    print("    DELETE /books/<id>  → Remove a book")
    print()
    print("  Try the PUT vs PATCH difference:")
    print()
    print("  # PUT — must send ALL fields:")
    print('    curl -X PUT http://localhost:5000/books/1 \\')
    print('      -H "Content-Type: application/json" \\')
    print('      -d \'{"title":"New Title","author":"New Author","genre":"new","price":99.99}\'')
    print()
    print("  # PATCH — send only what you want to change:")
    print('    curl -X PATCH http://localhost:5000/books/2 \\')
    print('      -H "Content-Type: application/json" \\')
    print('      -d \'{"price":14.99}\'')
    print()
    print("  # DELETE:")
    print('    curl -X DELETE http://localhost:5000/books/3')
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    
    app.run(debug=True, port=5000)
