from pydantic import BaseModel


class UserCreate(BaseModel):
    name: str
    email: str
    password: str


class UserOut(BaseModel):
    id: int
    name: str
    email: str

    class Config:
        orm_mode = True


class LoginSchema(BaseModel):
    email: str
    password: str


class TodoCreate(BaseModel):
    title: str
    task: str


class TodoUpdate(BaseModel):
    title: str | None = None
    task: str | None = None
    is_completed: bool | None = None