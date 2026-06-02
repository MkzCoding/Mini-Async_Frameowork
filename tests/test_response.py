import json
from framework.response import Response

def test_json_response_encodes_correctly():
    data = {"status": "ok"}
    resp = Response.json(data)
    encoded = resp.encode()
    assert b"Content-Type: application/json" in encoded
    assert json.dumps(data).encode() in encoded

def test_text_response_encodes_correctly():
    resp = Response.text("Hello", status=200)
    encoded = resp.encode()
    assert b"Content-Type: text/plain" in encoded
    assert b"Hello" in encoded