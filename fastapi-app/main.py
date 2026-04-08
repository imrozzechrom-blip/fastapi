from fastapi import FastAPI, Depends, HTTPException
from sqlalchemy.orm import Session
from models import Base, UserModel, TodoList
from database import engine, get_db
from schemas import UserCreate, UserOut, LoginSchema, TodoCreate, TodoUpdate
from auth import hash_password, verify_password, create_jwt, jwt_required

Base.metadata.create_all(bind=engine)

app = FastAPI()


@app.get("/")
def home():
    return {"message": "hello world"}


# Register user
@app.post("/users", response_model=UserOut)
def create_user(data: UserCreate, db: Session = Depends(get_db)):
    hashed = hash_password(data.password)

    user = UserModel(name=data.name, email=data.email, password=hashed)
    db.add(user)

    try:
        db.commit()
        db.refresh(user)
    except:
        raise HTTPException(400, "Email already exists")

    return user


# Get all users
@app.get("/users")
def list_users(db: Session = Depends(get_db)):
    return db.query(UserModel).all()


# Login
@app.post("/login")
def login(data: LoginSchema, db: Session = Depends(get_db)):
    user = db.query(UserModel).filter(UserModel.email == data.email).first()

    if not user:
        raise HTTPException(404, "User not found")

    if not verify_password(data.password, user.password):
        raise HTTPException(401, "Invalid password")

    token = create_jwt({"id": user.id, "email": user.email})

    return {
        "status": "success",
        "token": token,
        "user": {"id": user.id, "name": user.name, "email": user.email}
    }


# Create Todo
@app.post("/todos")
def create_todo(data: TodoCreate, user=Depends(jwt_required), db: Session = Depends(get_db)):
    todo = TodoList(title=data.title, task=data.task, user_id=user.id)
    db.add(todo)
    db.commit()
    db.refresh(todo)
    return {"status": "created", "todo_id": todo.id}


# Get all todos
@app.get("/todos")
def list_todos(user=Depends(jwt_required), db: Session = Depends(get_db)):
    todos = db.query(TodoList).filter(TodoList.user_id == user.id).all()
    return {"todos": todos}


# Todo detail
@app.get("/todos/{todo_id}")
def get_todo(todo_id: int, user=Depends(jwt_required), db: Session = Depends(get_db)):
    todo = db.query(TodoList).filter(
        TodoList.id == todo_id, TodoList.user_id == user.id
    ).first()

    if not todo:
        raise HTTPException(404, "Todo not found")

    return todo


# Update Todo
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, data: TodoUpdate, user=Depends(jwt_required), db: Session = Depends(get_db)):
    todo = db.query(TodoList).filter(
        TodoList.id == todo_id, TodoList.user_id == user.id
    ).first()

    if not todo:
        raise HTTPException(404, "Todo not found")

    if data.title is not None:
        todo.title = data.title

    if data.task is not None:
        todo.task = data.task

    if data.is_completed is not None:
        todo.is_completed = data.is_completed

    db.commit()
    return {"status": "updated"}


# Delete Todo
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int, user=Depends(jwt_required), db: Session = Depends(get_db)):
    todo = db.query(TodoList).filter(
        TodoList.id == todo_id, TodoList.user_id == user.id
    ).first()

    if not todo:
        raise HTTPException(404, "Todo not found")

    db.delete(todo)
    db.commit()
    return {"status": "deleted"}