import pytest
import asyncio
from framework.app import App
from framework.response import Response

@pytest.mark.asyncio
async def test_get_user_route():
    app = App()

    @app.route("/users/<id>", methods=["GET"])
    async def get_user(req, id):
        return {"user_id": id}

    # Simulate request
    req = type("Req", (), {"method": "GET", "path": "/users/42", "headers": {}, "body": None})
    handler, params = app.router.match(req.path, req.method)
    result = await handler(req, **params)
    resp = Response.json(result)
    encoded = resp.encode()

    assert b"200 OK" in encoded
    assert b'"user_id": "42"' in encoded

@pytest.mark.asyncio
async def test_post_users_route():
    app = App()

    @app.route("/users", methods=["POST"])
    async def create_user(req):
        return {"status": "created", "user": req.json()}

    # Fake request with JSON body
    req = type("Req", (), {
        "method": "POST",
        "path": "/users",
        "headers": {"Content-Type": "application/json"},
        "body": '{"name":"Alice"}',
        "json": lambda self=None: {"name": "Alice"}
    })

    handler, params = app.router.match(req.path, req.method)
    result = await handler(req, **params)
    resp = Response.json(result)
    encoded = resp.encode()

    assert b"200 OK" in encoded
    assert b'"status": "created"' in encoded
    assert b'"name": "Alice"' in encoded

@pytest.mark.asyncio
async def test_error_handler_middleware():
    app = App()

    async def error_handler(req, next_handler):
        try:
            return await next_handler(req)
        except Exception as e:
            return {"error": str(e)}

    app.use(error_handler)

    @app.route("/not_open", methods=["GET"])
    async def not_open(req):
        raise ValueError("opened")

    req = type("Req", (), {"method": "GET", "path": "/open", "headers": {}, "body": None})
    handler, params = app.router.match(req.path, req.method)
    result = await app.middleware.run(req, lambda r: handler(r, **params))
    resp = Response.json(result)
    encoded = resp.encode()

    assert b"200 OK" in encoded
    assert b'{"error": "opened"}'
