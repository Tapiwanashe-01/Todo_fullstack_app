# backend/routes/todo_routes.py
from fastapi import APIRouter, HTTPException, Depends
from models import TodoCreate, TodoUpdate, TodoResponse
from database import get_connection
from auth import get_current_user
from typing import List
import logging

router = APIRouter()
logger = logging.getLogger(__name__)

@router.get("/protected")
def protected_route(current_user: dict = Depends(get_current_user)):
    logger.info(f"Protected route accessed by: {current_user['sub']}")
    return {"message": f"Hello, {current_user['sub']}! You are authenticated."}

@router.get("/todos", response_model=List[TodoResponse])
def get_todos(current_user: dict = Depends(get_current_user)):
    conn = get_connection()
    rows = conn.execute(
        "SELECT * FROM todos WHERE user_id = ?", (current_user["user_id"],)
    ).fetchall()
    conn.close()
    return [dict(row) for row in rows]

@router.post("/todos", response_model=TodoResponse, status_code=201)
def create_todo(todo: TodoCreate, current_user: dict = Depends(get_current_user)):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO todos (user_id, title) VALUES (?, ?)",
        (current_user["user_id"], todo.title)
    )
    conn.commit()
    todo_id = cursor.lastrowid
    row = conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
    conn.close()
    return dict(row)

@router.put("/todos/{todo_id}", response_model=TodoResponse)
def update_todo(todo_id: int, todo: TodoUpdate, current_user: dict = Depends(get_current_user)):
    conn = get_connection()
    row = conn.execute(
        "SELECT * FROM todos WHERE id = ? AND user_id = ?",
        (todo_id, current_user["user_id"])
    ).fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Todo not found")

    new_title = todo.title if todo.title is not None else row["title"]
    new_completed = todo.completed if todo.completed is not None else row["completed"]

    conn.execute(
        "UPDATE todos SET title = ?, completed = ? WHERE id = ?",
        (new_title, new_completed, todo_id)
    )
    conn.commit()
    updated = conn.execute("SELECT * FROM todos WHERE id = ?", (todo_id,)).fetchone()
    conn.close()
    return dict(updated)

@router.delete("/todos/{todo_id}", status_code=204)
def delete_todo(todo_id: int, current_user: dict = Depends(get_current_user)):
    conn = get_connection()
    row = conn.execute(
        "SELECT id FROM todos WHERE id = ? AND user_id = ?",
        (todo_id, current_user["user_id"])
    ).fetchone()

    if not row:
        conn.close()
        raise HTTPException(status_code=404, detail="Todo not found")

    conn.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
    conn.close()
