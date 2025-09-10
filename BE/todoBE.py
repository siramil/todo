from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()  

# Model Todo
class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False

# Dummy database
todos = []


# Get all
@app.get("/todos")
def get_todos():
    return todos

# Add new
@app.post("/todos")
def add_todo(todo: Todo):
    todos.append(todo.dict())
    return {"msg": "Todo added"}

# Update
@app.put("/todos/{todo_id}")
def update_todo(todo_id: int, todo: Todo):
    for t in todos:
        if t["id"] == todo_id:
            t.update(todo.dict())
            return {"msg": "Todo updated"}
    raise HTTPException(status_code=404, detail="Todo not found")

# Delete
@app.delete("/todos/{todo_id}")
def delete_todo(todo_id: int):
    for t in todos:
        if t["id"] == todo_id:
            todos.remove(t)
            return {"msg": "Todo deleted"}
    raise HTTPException(status_code=404, detail="Todo not found")
