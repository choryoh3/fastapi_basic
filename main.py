from fastapi import FastAPI
from routers import contact
app = FastAPI()


# APIRouterを使用しないパターン
@app.get("/")
async def root():
    return {"message": "Hello World"}

# APIRouterを使用するパターン
app.include_router(contact.router)


