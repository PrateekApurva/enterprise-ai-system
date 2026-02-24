from pydantic import BaseModel

class TaskCreate(BaseModel):
    title: str
    description: str
    owner_id: int