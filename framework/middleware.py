class MiddlewareManager:
    def __init__(self):
        self.middlewares = []

    def add(self, middleware):
        self.middlewares.append(middleware)

    async def run(self, req, handler):
        async def call_next(index, req):
            if index < len(self.middlewares):
                return await self.middlewares[index](req,lambda r: call_next(index+1, r))
            else:
                return await handler(req)
        return await call_next(0,req)