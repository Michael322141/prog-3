from datetime import datetime
from pydantic import BaseModel, ConfigDict

class Currency(BaseModel):
    id: int
    code: str
    name: str
    model_config = ConfigDict(from_attributes=True)
    
class Subscription(BaseModel):
    user_id: int
    currency_id: int

class UserCreate(BaseModel):
    username: str
    email: str

class UserUpdate(BaseModel):
    username: str
    email: str | None = None

class User(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    username: str
    email: str
    created_at: datetime