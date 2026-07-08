from fastapi import FastAPI

app = FastAPI()

@app.middleware("http")
async def demo(request, call_next):

    print("1. Middleware Start")

    response = await call_next(request)

    print("3. Middleware End")

    return response

@app.get("/")
async def home():

    print("2. Inside Route")

    return {"msg": "Hello"}