# Lesson 3: Anatomy of HTTP Requests & Responses

> Every API call is made up of a **request** and a **response**. This lesson shows you exactly what each piece is.

---

## The Full Picture

```
         ┌─────────────────────────────────┐
         │          HTTP REQUEST            │
         │                                  │
  Client │  1. Method + URL (GET /users)    │  Server
    ──────│  2. Headers (metadata)          │──────▶
         │  3. Body (data, if any)          │
         │                                  │
         └─────────────────────────────────┘

         ┌─────────────────────────────────┐
         │          HTTP RESPONSE           │
         │                                  │
  Client │  1. Status Code (200 OK)         │  Server
    ◀─────│  2. Headers (metadata)          │──────
         │  3. Body (the data you asked for)│
         │                                  │
         └─────────────────────────────────┘
```

---

## Part 1: The HTTP Request

A request has **three parts**:

### 1. Request Line (Method + URL)

```http
GET /api/users/42 HTTP/1.1
```

| Part | Example | Meaning |
|------|---------|---------|
| Method | `GET` | What to do (read, create, etc.) |
| Path | `/api/users/42` | Which resource to act on |
| Version | `HTTP/1.1` | Protocol version |

### 2. Headers (Metadata)

Headers provide extra information about the request. Think of them as the "envelope" around your letter.

```http
Host: api.example.com
Content-Type: application/json
Authorization: Bearer eyJhbGciOiJIUzI1NiJ9...
Accept: application/json
User-Agent: Mozilla/5.0
```

**Common headers explained:**

| Header | Purpose | Example |
|--------|---------|---------|
| `Content-Type` | Format of the data you're sending | `application/json` |
| `Accept` | Format you want back | `application/json` |
| `Authorization` | Your identity / API key | `Bearer abc123...` |
| `Host` | Which server to talk to | `api.example.com` |
| `User-Agent` | Who's making the request | `Python/3.12 requests/2.31` |

### 3. Body (Data Payload)

The body contains data you're sending to the server. Only used with POST, PUT, and PATCH.

```json
{
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "role": "admin"
}
```

### Complete Request Example

```http
POST /api/users HTTP/1.1
Host: api.example.com
Content-Type: application/json
Authorization: Bearer my-api-key-here
Accept: application/json

{
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "role": "admin"
}
```

---

## Part 2: The HTTP Response

A response also has **three parts**:

### 1. Status Line

```http
HTTP/1.1 201 Created
```

### 2. Response Headers

```http
Content-Type: application/json
Content-Length: 142
Date: Wed, 15 Jan 2025 10:30:00 GMT
```

### 3. Response Body

```json
{
    "id": 43,
    "name": "Alice Johnson",
    "email": "alice@example.com",
    "role": "admin",
    "created_at": "2025-01-15T10:30:00Z"
}
```

---

## Part 3: HTTP Status Codes

Status codes tell you what happened. They're grouped by the first digit:

### 2xx — Success ✅

| Code | Name | Meaning |
|------|------|---------|
| **200** | OK | Request succeeded (general success) |
| **201** | Created | New resource was created (POST success) |
| **204** | No Content | Success, but nothing to return (DELETE success) |

### 3xx — Redirect ↪️

| Code | Name | Meaning |
|------|------|---------|
| **301** | Moved Permanently | Resource has a new URL |
| **304** | Not Modified | Data hasn't changed (use your cache) |

### 4xx — Client Error ❌ (Your fault)

| Code | Name | Meaning |
|------|------|---------|
| **400** | Bad Request | Your request is malformed |
| **401** | Unauthorized | You need to log in |
| **403** | Forbidden | You're logged in but don't have permission |
| **404** | Not Found | The resource doesn't exist |
| **405** | Method Not Allowed | You used GET but this endpoint only accepts POST |
| **422** | Unprocessable Entity | Data format is right but values are invalid |
| **429** | Too Many Requests | You're sending too many requests (rate limited) |

### 5xx — Server Error 💥 (Server's fault)

| Code | Name | Meaning |
|------|------|---------|
| **500** | Internal Server Error | Something broke on the server |
| **502** | Bad Gateway | Server got a bad response from another server |
| **503** | Service Unavailable | Server is down or overloaded |

### Memory Trick

```
2xx = 😊 "All good!"
3xx = 🔀 "Go somewhere else"
4xx = 🙅 "You messed up"  
5xx = 🔥 "Server messed up"
```

---

## Part 4: Query Parameters vs Request Body

There are two ways to send data to an API:

### Query Parameters (in the URL)

Used with **GET** requests for filtering, sorting, and pagination.

```
GET /users?role=admin&sort=name&page=2
         └─────────────────────────┘
           These are query parameters
```

**Characteristics:**
- Visible in the URL
- Can be bookmarked
- Limited in size
- Only for simple key-value pairs

### Request Body (in the payload)

Used with **POST, PUT, PATCH** for sending structured data.

```http
POST /users
Content-Type: application/json

{
    "name": "Alice",
    "email": "alice@example.com",
    "address": {
        "street": "123 Main St",
        "city": "Springfield"
    }
}
```

**Characteristics:**
- Not visible in the URL
- Can contain complex nested data
- Not limited in size (practically)
- Supports multiple formats (JSON, XML, etc.)

### When to Use Which?

| Situation | Use | Example |
|-----------|-----|---------|
| Filtering a list | Query params | `GET /users?role=admin` |
| Pagination | Query params | `GET /products?page=3&limit=20` |
| Searching | Query params | `GET /search?q=python+flask` |
| Creating a resource | Request body | `POST /users` with JSON body |
| Updating a resource | Request body | `PUT /users/42` with JSON body |

---

## Part 5: A Real API Call — Step by Step

Let's trace a complete API call to create a new user:

```
Step 1: Client prepares the request
┌─────────────────────────────────────────┐
│ POST /api/users HTTP/1.1                │
│ Host: myapp.com                         │
│ Content-Type: application/json          │
│ Authorization: Bearer secret-token      │
│                                         │
│ {"name": "Bob", "email": "bob@test.com"}│
└─────────────────────────────────────────┘
                    │
                    ▼
Step 2: Server receives and processes
┌─────────────────────────────────────────┐
│ ✓ Valid token? → Yes, proceed           │
│ ✓ Valid JSON? → Yes, proceed            │
│ ✓ Required fields? → Yes, proceed      │
│ ✓ Email unique? → Yes, proceed         │
│ → INSERT INTO users ... → ID = 43      │
└─────────────────────────────────────────┘
                    │
                    ▼
Step 3: Server sends the response
┌─────────────────────────────────────────┐
│ HTTP/1.1 201 Created                    │
│ Content-Type: application/json          │
│ Location: /api/users/43                 │
│                                         │
│ {"id": 43, "name": "Bob",              │
│  "email": "bob@test.com",              │
│  "created_at": "2025-01-15T10:30:00Z"} │
└─────────────────────────────────────────┘
                    │
                    ▼
Step 4: Client reads the response
┌─────────────────────────────────────────┐
│ Status: 201 → Success! User created.   │
│ New user ID: 43                         │
│ Can access at: /api/users/43            │
└─────────────────────────────────────────┘
```

---

## Summary

| Concept | What It Is |
|---------|-----------|
| **Request** | Method + URL + Headers + Body → sent by client |
| **Response** | Status Code + Headers + Body → sent by server |
| **Headers** | Metadata about the request/response |
| **Body** | The actual data (JSON for APIs) |
| **Status Code** | 3-digit number indicating success/failure |
| **Query Params** | Key-value pairs in the URL for filtering |

---

## What's Next?

You now understand all the theory. Time to **build real APIs!**

→ [Module 2: API Hands-On](../02-api-hands-on/README.md)
