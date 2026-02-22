from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.db_test import router as db_router

app = FastAPI()

app.include_router(health_router)
app.include_router(db_router)

