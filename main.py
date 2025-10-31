from fastapi import FastAPI
from auth import router

app = FastAPI(title="Secure Auth App", version="1.0")

app.include_router(router.router)


@app.get("/")
def greeting():
    return "Welcome to Our Site!"
