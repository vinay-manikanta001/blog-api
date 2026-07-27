from fastapi import FastAPI
from routes.admin_routes import admin_router
from routes.auth_routes import router
from routes.like_routes import like_router
from routes.post_routes import post_router
from routes.comment_routes import comment_router
import time
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins = ["http://localhost:3000",
                     "http://localhost:5173",
                     "https://myblog.vercel.app"],
    allow_credentials = True,
    allow_methods = ["*"],
    allow_headers = ["*"]
)

@app.middleware("http")
async def timing_middleware(request,call_next):

    start = time.perf_counter()

    response = await call_next(request)

    end = time.perf_counter()

    print(f"Total time : {end-start:.6f} seconds")
    return response


app.include_router(router)
app.include_router(post_router)
app.include_router(comment_router)
app.include_router(like_router)
app.include_router(admin_router)



@app.get("/")
def message():
    return {
        "message":"now here a new testing again new"
    }
# just deleting that line
# this is a new line adding for branch testing and how it works on real projects

