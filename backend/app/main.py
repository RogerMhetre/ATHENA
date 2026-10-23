from fastapi import FastAPI

from app.routers.auth import router as auth_router
from app.routers.mentor import router as mentor_router

app = FastAPI()

app.include_router(auth_router)
app.include_router(mentor_router)

@app.get("/")
def home():
    return {"message": "ATHENA is on the go nigga"}