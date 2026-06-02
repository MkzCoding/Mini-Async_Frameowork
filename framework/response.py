import json
class Response:
    @staticmethod
    def json(data, status=200):
        body = json.dumps(data)
        return f"HTTP/1.1 {status} OK\r\nContent-Type: application/json\r\n\r\n{body}"
    
    def text(data,status=200):
        return f"HTTP/1.1 {status} OK\r\nContent-Type: text/plain\r\n\r\n{data}"