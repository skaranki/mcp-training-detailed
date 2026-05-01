# Lesson 2: HTTP Methods — The Complete Guide

> Every API action maps to an **HTTP method**. This lesson covers all five with clear examples.

---

## Overview: The Five HTTP Methods

Think of these as **verbs** — they tell the server what action to perform:

| Method | Action | Real-World Analogy | Safe? | Idempotent? |
|--------|--------|--------------------|-------|-------------|
| **GET** | Read / Retrieve | Looking at a menu | Yes | Yes |
| **POST** | Create / Submit | Placing an order | No | No |
| **PUT** | Replace entirely | Rewriting your entire order | No | Yes |
| **PATCH** | Update partially | Changing just the drink in your order | No | Yes |
| **DELETE** | Remove | Canceling your order | No | Yes |

> **Safe** = Doesn't change data on the server  
> **Idempotent** = Calling it multiple times gives the same result

---

## 1. GET — "Give me data"

### What it does
Retrieves data from the server. **Never changes anything** on the server.

### When to use it
- Fetching a list of items
- Getting details about a specific item
- Searching / filtering data

### Examples

```
GET /users              → Get all users
GET /users/42           → Get user #42
GET /users?role=admin   → Get all admin users
GET /products?page=2    → Get page 2 of products
```

### Example Response
```http
GET /users/42

HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 42,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "role": "admin"
}
```

### Key Rules
- ✅ No request body (data goes in the URL as query parameters)
- ✅ Can be cached by browsers
- ✅ Can be bookmarked
- ✅ Should NEVER modify data
- ✅ Calling it 100 times = same result every time

### Real-World Example
```
When you type "google.com" in your browser:
→ Your browser sends: GET https://www.google.com/
→ Google's server responds with the HTML page
```

---

## 2. POST — "Create something new"

### What it does
Sends data to the server to **create a new resource**.

### When to use it
- Creating a new user account
- Submitting a form
- Uploading a file
- Placing an order

### Examples

```
POST /users             → Create a new user
POST /orders            → Place a new order
POST /messages          → Send a new message
POST /files/upload      → Upload a new file
```

### Example Request & Response
```http
POST /users
Content-Type: application/json

{
    "name": "Bob Smith",
    "email": "bob@example.com",
    "role": "user"
}

───────────────────────────────

HTTP/1.1 201 Created
Content-Type: application/json

{
    "id": 43,
    "name": "Bob Smith",
    "email": "bob@example.com",
    "role": "user",
    "created_at": "2025-01-15T10:30:00Z"
}
```

### Key Rules
- ✅ Data goes in the **request body** (not the URL)
- ✅ Server assigns an ID to the new resource
- ✅ Returns `201 Created` on success
- ⚠️ **NOT idempotent** — calling it twice creates TWO resources
- ⚠️ Cannot be cached or bookmarked

### Real-World Example
```
When you fill out a registration form and click "Sign Up":
→ Browser sends: POST /register with your name, email, password
→ Server creates your account and responds with your profile
```

---

## 3. PUT — "Replace this entirely"

### What it does
**Replaces an entire resource** with new data. If user #42 has 5 fields and you PUT with only 3 fields, the other 2 are removed.

### When to use it
- Updating all fields of a resource
- Replacing a configuration file
- Overwriting a document

### Examples

```
PUT /users/42           → Replace ALL data for user #42
PUT /settings           → Replace ALL application settings
PUT /documents/100      → Replace document #100 entirely
```

### Example Request & Response
```http
PUT /users/42
Content-Type: application/json

{
    "name": "Alice Johnson-Smith",
    "email": "alice.new@example.com",
    "role": "superadmin",
    "phone": "+1-555-0199"
}

───────────────────────────────

HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 42,
    "name": "Alice Johnson-Smith",
    "email": "alice.new@example.com",
    "role": "superadmin",
    "phone": "+1-555-0199"
}
```

### Key Rules
- ✅ Data goes in the **request body**
- ✅ Must include **ALL fields** (it's a complete replacement)
- ✅ **Idempotent** — calling it 10 times = same result as calling it once
- ⚠️ Any field you don't include will be removed/set to default
- ✅ Returns `200 OK` on success

### PUT vs POST — When to Use Which?

| Scenario | Use |
|----------|-----|
| Creating a new item (server assigns ID) | POST |
| Replacing an existing item completely | PUT |
| "I know the ID, replace everything" | PUT |
| "Create this, give me an ID" | POST |

---

## 4. PATCH — "Update just these fields"

### What it does
**Partially updates** a resource. Only the fields you send are changed; everything else stays the same.

### When to use it
- Changing just a user's email (without touching name, role, etc.)
- Updating a product's price
- Toggling a setting

### Examples

```
PATCH /users/42          → Update specific fields of user #42
PATCH /products/10       → Update just the price of product #10
PATCH /settings          → Change one setting
```

### Example Request & Response
```http
PATCH /users/42
Content-Type: application/json

{
    "email": "alice.updated@example.com"
}

───────────────────────────────

HTTP/1.1 200 OK
Content-Type: application/json

{
    "id": 42,
    "name": "Alice Johnson",
    "email": "alice.updated@example.com",
    "role": "admin",
    "phone": "+1-555-0100"
}
```

Notice: Only `email` changed. All other fields (`name`, `role`, `phone`) remain untouched.

### Key Rules
- ✅ Only send the fields you want to change
- ✅ All other fields remain unchanged
- ✅ **Idempotent** — same PATCH applied twice = same result
- ✅ More efficient than PUT for small changes

### PUT vs PATCH — The Critical Difference

```
Original user #42:
{
    "name": "Alice",
    "email": "alice@example.com",
    "role": "admin",
    "phone": "+1-555-0100"
}

────────────────────────────────────────────

PUT /users/42 with {"email": "new@example.com"}
Result:
{
    "email": "new@example.com"
}
⚠️ name, role, and phone are GONE!

────────────────────────────────────────────

PATCH /users/42 with {"email": "new@example.com"}
Result:
{
    "name": "Alice",
    "email": "new@example.com",
    "role": "admin",
    "phone": "+1-555-0100"
}
✅ Only email changed. Everything else preserved.
```

---

## 5. DELETE — "Remove this"

### What it does
**Removes** a resource from the server.

### When to use it
- Deleting a user account
- Removing a product from a catalog
- Canceling an order

### Examples

```
DELETE /users/42         → Delete user #42
DELETE /orders/100       → Cancel order #100
DELETE /comments/55      → Remove comment #55
```

### Example Request & Response
```http
DELETE /users/42

───────────────────────────────

HTTP/1.1 204 No Content
```

### Key Rules
- ✅ Usually no request body needed
- ✅ Returns `204 No Content` (nothing to send back — it's deleted)
- ✅ **Idempotent** — deleting something twice won't cause an error (resource is just gone)
- ⚠️ Usually irreversible — be careful!

---

## Complete Example: Managing a Bookstore

Here's how all five methods work together to manage books:

```
┌───────────────────────────────────────────────────────────────────┐
│                     BOOKSTORE API                                 │
│                                                                   │
│  GET    /books          → List all books                         │
│  GET    /books/1        → Get book #1 details                    │
│  POST   /books          → Add a new book to the store            │
│  PUT    /books/1        → Replace ALL info for book #1           │
│  PATCH  /books/1        → Update just the price of book #1       │
│  DELETE /books/1        → Remove book #1 from the store          │
│                                                                   │
└───────────────────────────────────────────────────────────────────┘
```

### Scenario walkthrough:

```
1. List books:           GET    /books         → []  (empty store)

2. Add a book:           POST   /books
                         Body: {"title": "Python 101", "price": 29.99}
                         → {"id": 1, "title": "Python 101", "price": 29.99}

3. Add another:          POST   /books
                         Body: {"title": "Flask Guide", "price": 19.99}
                         → {"id": 2, "title": "Flask Guide", "price": 19.99}

4. List all:             GET    /books
                         → [{"id": 1, ...}, {"id": 2, ...}]

5. Get one:              GET    /books/1
                         → {"id": 1, "title": "Python 101", "price": 29.99}

6. Update price only:    PATCH  /books/1
                         Body: {"price": 24.99}
                         → {"id": 1, "title": "Python 101", "price": 24.99}

7. Replace completely:   PUT    /books/1
                         Body: {"title": "Python 101 (2nd Ed)", "price": 34.99}
                         → {"id": 1, "title": "Python 101 (2nd Ed)", "price": 34.99}

8. Delete a book:        DELETE /books/2
                         → 204 No Content

9. List all:             GET    /books
                         → [{"id": 1, "title": "Python 101 (2nd Ed)", ...}]
```

---

## Quick Reference Card

```
╔══════════╦════════════════╦═══════════╦════════════╦══════════════╗
║  Method  ║   Purpose      ║   Body?   ║   Safe?    ║  Idempotent? ║
╠══════════╬════════════════╬═══════════╬════════════╬══════════════╣
║  GET     ║  Read          ║   No      ║   Yes      ║   Yes        ║
║  POST    ║  Create        ║   Yes     ║   No       ║   No         ║
║  PUT     ║  Replace all   ║   Yes     ║   No       ║   Yes        ║
║  PATCH   ║  Update some   ║   Yes     ║   No       ║   Yes        ║
║  DELETE  ║  Remove        ║   No      ║   No       ║   Yes        ║
╚══════════╩════════════════╩═══════════╩════════════╩══════════════╝
```

---

## Next Up

Now let's look at what actually travels over the wire — the anatomy of HTTP requests and responses.

→ [Lesson 3: Request & Response Anatomy](03_request_response.md)
