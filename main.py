from fastapi import FastAPI
from app.api.health import router as health_router
from app.api.db_test import router as db_router
from app.api.users import router as users_router
from app.api.tasks import router as tasks_router
from app.core.database import Base, engine
from app.models import user, task

app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(health_router)
app.include_router(db_router)
app.include_router(users_router)
app.include_router(tasks_router)

