from fastapi import FastAPI
from app.routes import ping, health, users

app = FastAPI(title="FastAPI School Project")

app.include_router(ping.router)
app.include_router(health.router)
app.include_router(users.router)



