from urllib.parse import urlparse, parse_qs

class Request:
    def __init__(self, method, path, headers, body):
        self.method = method
        self.path = path
        self.headers = headers
        self.body = body
    
        parsed = urlparse(path)
        self.query_params = parse_qs(parsed.query)
    
    def json(self):
        import json
        try:
            return json.loads(self.body) if self.body else {}
        except Exception:
            return {}