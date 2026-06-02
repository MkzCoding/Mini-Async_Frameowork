import re
import pytest
from framework.router import Router

def test_static_route_match():
    router = Router()
    router.add_route("/hello", lambda req: "hi", methods=["GET"])
    handler, params = router.match("/hello", "GET")
    assert handler is not None
    assert params == {}

def test_dynamic_route_match():
    router = Router()
    router.add_route("/users/<id>", lambda req, id: id, methods=["GET"])
    handler, params = router.match("/users/42", "GET")
    assert handler is not None
    assert params["id"] == "42"

def test_method_mismatch_returns_none():
    router = Router()
    router.add_route("/users", lambda req: "ok", methods=["POST"])
    handler, params = router.match("/users", "GET")
    assert handler is None
    assert params == {}