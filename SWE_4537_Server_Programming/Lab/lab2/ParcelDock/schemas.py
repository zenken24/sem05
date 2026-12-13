from typing import Literal
from pydantic import BaseModel, Field

# Largest value a PostgreSQL integer column can hold
MAX_ID = 2_147_483_647

class UserCreate(BaseModel):
    name: str
    email: str

class ParcelCreate(BaseModel):
    tracking_number: str
    courier: str
    description: str
    recipient_id: int = Field(ge=1, le=MAX_ID)

class StatusUpdate(BaseModel):
    status: Literal["registered", "in_transit", "ready", "collected"]
    actor_id: int = Field(ge=1, le=MAX_ID)  # staff ID given by the instructor
    note: str = ""
