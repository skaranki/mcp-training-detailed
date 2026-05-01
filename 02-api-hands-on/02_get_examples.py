"""
EXAMPLE 2: GET Method — Reading Data
=====================================

What you'll learn:
  - How to return a list of items
  - How to get a single item by ID
  - How to filter with query parameters
  - How to handle "not found" errors

Run this file:
  python 02_get_examples.py

Test it:
  curl http://localhost:5000/books
  curl http://localhost:5000/books/1
  curl http://localhost:5000/books?genre=fiction
"""

from flask import Flask, jsonify, request

app = Flask(__name__)

# ============================================================================
# SAMPLE DATA
# ============================================================================
# In a real app, this would come from a database.
# For learning, we use a simple Python list.

books = [
    {"id": 1, "title": "Python Crash Course",   "author": "Eric Matthes",     "genre": "programming", "price": 29.99},
    {"id": 2, "title": "The Great Gatsby",       "author": "F. Scott Fitzgerald", "genre": "fiction",  "price": 12.99},
    {"id": 3, "title": "Clean Code",             "author": "Robert C. Martin", "genre": "programming", "price": 34.99},
    {"id": 4, "title": "1984",                   "author": "George Orwell",    "genre": "fiction",     "price": 9.99},
    {"id": 5, "title": "Flask Web Development",  "author": "Miguel Grinberg",  "genre": "programming", "price": 39.99},
]


# ============================================================================
# ENDPOINT 1: Get ALL books
# ============================================================================
# GET /books → Returns the full list of books
#
# This is the most basic GET endpoint — it returns everything.

@app.route("/books", methods=["GET"])
def get_all_books():
    """Return all books in the store."""
    return jsonify({
        "total": len(books),
        "books": books
    })


# ============================================================================
# ENDPOINT 2: Get a SINGLE book by ID
# ============================================================================
# GET /books/1 → Returns just book #1
# GET /books/99 → Returns 404 (not found)
#
# The <int:book_id> part captures the number from the URL and passes it
# as a parameter to the function.

@app.route("/books/<int:book_id>", methods=["GET"])
def get_book(book_id):
    """Return a single book by its ID."""
    
    # Search for the book
    book = next((b for b in books if b["id"] == book_id), None)
    
    if book is None:
        # Return 404 status code if book doesn't exist
        return jsonify({
            "error": "Book not found",
            "message": f"No book with ID {book_id} exists",
            "hint": "Use GET /books to see all available books"
        }), 404
    
    return jsonify(book)


# ============================================================================
# ENDPOINT 3: Search/Filter books with QUERY PARAMETERS
# ============================================================================
# GET /books/search?genre=fiction         → Books in the fiction genre
# GET /books/search?author=orwell         → Books by authors matching "orwell"
# GET /books/search?min_price=20          → Books costing $20 or more
# GET /books/search?genre=fiction&max_price=15 → Combine filters!
#
# Query parameters are the ?key=value pairs in the URL.
# Flask gives us access to them via request.args

@app.route("/books/search", methods=["GET"])
def search_books():
    """
    Search books with optional filters.
    
    Query Parameters:
      - genre: Filter by genre (exact match)
      - author: Filter by author name (partial match, case-insensitive)
      - min_price: Minimum price
      - max_price: Maximum price
    """
    
    # Start with all books
    results = books.copy()
    
    # Filter by genre (if provided)
    genre = request.args.get("genre")
    if genre:
        results = [b for b in results if b["genre"].lower() == genre.lower()]
    
    # Filter by author (partial match)
    author = request.args.get("author")
    if author:
        results = [b for b in results if author.lower() in b["author"].lower()]
    
    # Filter by minimum price
    min_price = request.args.get("min_price", type=float)
    if min_price is not None:
        results = [b for b in results if b["price"] >= min_price]
    
    # Filter by maximum price
    max_price = request.args.get("max_price", type=float)
    if max_price is not None:
        results = [b for b in results if b["price"] <= max_price]
    
    return jsonify({
        "filters_applied": {
            "genre": genre,
            "author": author,
            "min_price": min_price,
            "max_price": max_price
        },
        "total_results": len(results),
        "books": results
    })


# ============================================================================
# ENDPOINT 4: Get summary statistics
# ============================================================================
# GET /books/stats → Returns aggregate information about the book collection

@app.route("/books/stats", methods=["GET"])
def get_stats():
    """Return statistics about the book collection."""
    
    genres = {}
    for book in books:
        genre = book["genre"]
        genres[genre] = genres.get(genre, 0) + 1
    
    prices = [b["price"] for b in books]
    
    return jsonify({
        "total_books": len(books),
        "genres": genres,
        "price_range": {
            "min": min(prices),
            "max": max(prices),
            "average": round(sum(prices) / len(prices), 2)
        }
    })


# ============================================================================
# RUN THE SERVER
# ============================================================================
if __name__ == "__main__":
    print("=" * 60)
    print("  EXAMPLE 2: GET Method — Reading Data")
    print("=" * 60)
    print()
    print("  Available endpoints:")
    print("    GET /books                → All books")
    print("    GET /books/1              → Book #1")
    print("    GET /books/search?genre=fiction → Filter books")
    print("    GET /books/stats          → Collection statistics")
    print()
    print("  Try these curl commands:")
    print('    curl http://localhost:5000/books')
    print('    curl http://localhost:5000/books/1')
    print('    curl http://localhost:5000/books/99')
    print('    curl "http://localhost:5000/books/search?genre=fiction"')
    print('    curl "http://localhost:5000/books/search?min_price=20&max_price=40"')
    print('    curl http://localhost:5000/books/stats')
    print()
    print("  Press Ctrl+C to stop")
    print("=" * 60)
    
    app.run(debug=True, port=5000)
