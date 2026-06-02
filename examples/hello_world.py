from framework.app import App

app = App()

async def logger(req, next_handler):
    print(f"{req.method} {req.path}")
    return await next_handler(req)

app.use(logger)

@app.route("/hello")
async def hello(req):
    return {"message":"hello world"}

if __name__ == "__main__":
    app.run()