from fastapi import FastAPI

from app.routers.auth import router as auth_router 

app = FastAPI()

app.include_router(auth_router) 

#decorater's wrapper function is within FastAPI obj, .get("/") means home = app.get("/")(home)
@app.get("/")
def home(): 
    return {"message": "ATHENA is on the go nigga"} 