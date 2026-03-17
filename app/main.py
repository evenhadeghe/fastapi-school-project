from fastapi import FastAPI
from app.routes import ping, health, users
from app.database import create_db_and_tables

app = FastAPI(title="FastAPI School Project")

@app.on_event("startup")
def on_startup():
    create_db_and_tables()

@app.get("/")
def root():
    return {"message": "API is running"}

app.include_router(ping.router)
app.include_router(health.router)
app.include_router(users.router)



