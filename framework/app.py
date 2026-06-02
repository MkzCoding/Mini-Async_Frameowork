import asyncio
from framework.router import Router
from framework.response import Response
from framework.request import Request
from framework.middleware import MiddlewareManager
class App:
    def __init__(self):
        self.router = Router()
        self.middleware = MiddlewareManager()
    
    def route(self,path, methods=None):
        def decorator(handler):
            self.router.add_route(path, handler, methods)
            return handler
        return decorator
    
    def use(self,middleware_func):
        self.middleware.add(middleware_func)
    
    async def handle_request(self, reader, writer):

        data = await reader.read(1024)
        raw = data.decode()
        lines = raw.split("\r\n")
        method, path, _ = lines[0].split()


        headers = {}
        for line in lines[1:]:
            if not line:  # stop at blank line
                break
            if ":" in line:
                parts = line.split(":", 1)
            if len(parts) == 2:
                k, v = parts
                headers[k.strip()] = v.strip()

        body = raw.split("\r\n\r\n", 1)[1] if "\r\n\r\n" in raw else None
        req = Request(method, path, headers, body)

        handler, params = self.router.match(path, method)

        if handler:
            result = await self.middleware.run(req, lambda r: handler(r, **params))
            response = Response.json(result)
        else:
            response = Response.text("Not Found", status=404)

        writer.write(response.encode())
        await writer.drain()
        writer.close()


    def run(self, host="127.0.0.1", port=8000):
        async def _main():
            server = await asyncio.start_server(self.handle_request, host, port)
            print(f"Serving on {host}:{port}")
            async with server:
                await server.serve_forever()
        asyncio.run(_main())