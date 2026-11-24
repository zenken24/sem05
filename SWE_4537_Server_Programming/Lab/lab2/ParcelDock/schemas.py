from pydantic import BaseModel

class UserCreate(BaseModel):
    name: str
    email: str

class ParcelCreate(BaseModel):
    tracking_number: str
    courier: str
    description: str
    recipient_id: int
