from fastapi import FastAPI

from src.api import user_router_v1

app = FastAPI(
    title="Canopy Admin Panel API",
    version="0.1",
)

app.include_router(user_router_v1)
