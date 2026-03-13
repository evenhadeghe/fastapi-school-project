from typing import Optional 
from sqlmodel import SQLModel, Field

class User(SQLModel, table=TRUE):
    id: Optional[int] = Field(default=Nonde, primary_key=True)
    username: str
    emial: str
    hashed_password: str 