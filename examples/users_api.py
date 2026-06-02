from framework.app import App

app = App()

@app.route("/users/<id>", methods=["GET"])
async def get_user(req, id):
    return {"user_id":id, "status":"ok"}

@app.route("/users", methods=["POST"])
async def create_user(req):
    data = req.json()
    return {"status": "created", "user": data}

async def error_handler(req, next_handler):
    try:
        return await next_handler(req)
    except Exception as e:
        return {"error":str(e)}
    
app.use(error_handler)


if __name__ == "__main__":
    app.run()