# Lesson 1: What Is an API?

---

## The Simplest Explanation

**API** stands for **Application Programming Interface**.

An API is a **set of rules that lets one piece of software talk to another**.

That's it. No magic. Just rules for communication.

---

## Real-World Analogy: The Restaurant

Imagine you're at a restaurant:

```
┌──────────┐          ┌──────────┐          ┌──────────┐
│          │  Order   │          │  Request  │          │
│   YOU    │ ───────▶ │  WAITER  │ ───────▶ │  KITCHEN │
│ (Client) │          │  (API)   │          │ (Server)  │
│          │ ◀─────── │          │ ◀─────── │          │
│          │  Food    │          │ Response  │          │
└──────────┘          └──────────┘          └──────────┘
```

- **You (Client):** Want food, but can't go into the kitchen
- **Waiter (API):** Takes your order, brings it to the kitchen, and brings back your food
- **Kitchen (Server):** Prepares the food, but doesn't interact with you directly

The **waiter is the API** — a middleman that knows:
- What you can order (the **menu** = API documentation)
- How to ask the kitchen (the **protocol** = HTTP)
- How to deliver the response (the **format** = JSON)

---

## Why Do APIs Exist?

### 1. Separation of Concerns
The kitchen doesn't need to know who ordered the food. You don't need to know how the food is made. Each side focuses on what it does best.

### 2. Security
You can't walk into the kitchen and grab things. The waiter controls what you can access.

### 3. Standardization
Every customer orders the same way (look at menu → tell waiter → get food). This is consistent and predictable.

### 4. Reusability
The same kitchen serves hundreds of customers. The same API serves millions of applications.

---

## APIs in the Real World

You use APIs every day without realizing it:

| When you... | The API involved |
|-------------|-----------------|
| Check the weather on your phone | Weather API sends temperature data |
| Log in with Google on a website | Google OAuth API handles authentication |
| Pay with a credit card online | Payment API (Stripe, PayPal) processes the charge |
| See a map in an app | Google Maps API provides the map tiles |
| Ask ChatGPT a question | OpenAI API processes your prompt |

---

## What Is a REST API?

**REST** (Representational State Transfer) is the most common style of API on the web.

A REST API has these characteristics:

### 1. Uses Standard HTTP Methods
Instead of inventing custom commands, REST uses the same methods your browser uses:
- `GET` — Read data
- `POST` — Create data
- `PUT` — Replace data
- `PATCH` — Partially update data
- `DELETE` — Remove data

### 2. Is Organized Around Resources
Everything is a "resource" with a URL:
```
https://api.example.com/users          ← All users
https://api.example.com/users/42       ← User #42
https://api.example.com/users/42/posts ← Posts by User #42
```

### 3. Uses JSON for Data
Data is sent and received in **JSON** (JavaScript Object Notation) format:
```json
{
    "id": 42,
    "name": "Alice",
    "email": "alice@example.com"
}
```

### 4. Is Stateless
Each request is independent. The server doesn't remember previous requests. Every request must contain all the information needed.

---

## The Big Picture

```
┌─────────────────────────────────────────────────────────────┐
│                      THE INTERNET                           │
│                                                             │
│  ┌──────────┐    HTTP Request     ┌──────────────────┐     │
│  │  Client   │ ──────────────────▶│    REST API       │     │
│  │ (Browser, │                    │    Server         │     │
│  │  App,     │ ◀──────────────────│                   │     │
│  │  Script)  │    HTTP Response   │  ┌─────────────┐ │     │
│  └──────────┘                    │  │  Database    │ │     │
│                                   │  └─────────────┘ │     │
│                                   └──────────────────┘     │
└─────────────────────────────────────────────────────────────┘
```

1. **Client** sends a **request** (e.g., "Give me user #42")
2. **Server** processes the request (e.g., looks up user #42 in the database)
3. **Server** sends back a **response** (e.g., user #42's data in JSON)

---

## Key Vocabulary

| Term | Meaning |
|------|---------|
| **Client** | The program making the request (browser, mobile app, Python script) |
| **Server** | The program responding to requests (runs your API code) |
| **Endpoint** | A specific URL that accepts requests (e.g., `/users/42`) |
| **Request** | What the client sends (method + URL + optional data) |
| **Response** | What the server sends back (status code + data) |
| **JSON** | A text format for structured data: `{"key": "value"}` |
| **REST** | A design pattern for building web APIs |
| **HTTP** | The protocol (set of rules) for web communication |

---

## Next Up

Now that you know what APIs are, let's dive into the **HTTP methods** — the verbs that tell the server what to do.

→ [Lesson 2: HTTP Methods Deep Dive](02_http_methods_explained.md)
