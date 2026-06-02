import pytest
from framework.request import Request

def test_request_basic_fields():
    req = Request("GET", "/hello", {"Host": "localhost"}, None)
    assert req.method == "GET"
    assert req.path == "/hello"
    assert req.headers["Host"] == "localhost"
    assert req.body is None

def test_query_params_parsing():
    req = Request("GET", "/search?q=python&lang=en", {}, None)
    assert req.query_params["q"] == ["python"]
    assert req.query_params["lang"] == ["en"]

def test_json_body_parsing_valid():
    body = '{"name":"Alice","age":30}'
    req = Request("POST", "/users", {"Content-Type": "application/json"}, body)
    parsed = req.json()
    assert parsed["name"] == "Alice"
    assert parsed["age"] == 30

def test_json_body_parsing_empty():
    req = Request("POST", "/users", {"Content-Type": "application/json"}, None)
    parsed = req.json()
    assert parsed == {}

def test_json_body_parsing_invalid():
    # Invalid JSON should return {}
    req = Request("POST", "/users", {"Content-Type": "application/json"}, "{bad json}")
    parsed = req.json()
    assert parsed == {}