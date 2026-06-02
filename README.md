# Mini Async REST Framework

A lightweight asynchronous Python web framework built from scratch with `asyncio`.  
It demonstrates the core mechanics behind frameworks like Flask or FastAPI — routing, middleware, request/response handling — while staying minimal and educational.

---

## Features

- **Async server loop** powered by `asyncio.start_server`
- **Router** with static and dynamic routes (`/users/<id>`)
- **Request class** with method, path, headers, body, and query params
- **Response helpers** (`Response.json()`, `Response.text()`)
- **Middleware support** for logging, error handling, etc.
- **RESTful API design** (GET, POST, PUT, DELETE)

---

## Project Structure

framework/
app.py # App class, router, middleware
router.py # Route matching
request.py # Request parsing
response.py # Response helpers
examples/
users_api.py # Demo REST API
tests/
test_router.py
test_response.py
test_request.py
test_integration.py

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the example API

```bash
python examples/users_api.py
```

## Testing

```bash
pytest -v
```

## Purpose

- This project is designed as a learning exercise and portfolio piece
- Understand how web frameworks work under the hood
- Practice async programming in Python
- Showcase professional project structure, tests, and documentation
