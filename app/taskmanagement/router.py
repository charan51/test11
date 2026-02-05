from fastapi import APIRouter, HTTPException, Depends, Query
from app.taskmanagement.schemas import TaskCreate, TaskUpdate, TaskResponse
from app.taskmanagement.service import TaskService
from app.core.security import get_current_user

router = APIRouter(prefix="/api/tasks", tags=["Tasks"])

@router.post("/", response_model=TaskResponse, status_code=201)
async def create_task(data: TaskCreate, current_user = Depends(get_current_user)):
    try:
        task = await TaskService.create(data)
        return task
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/", response_model=list[TaskResponse])
async def list_tasks(skip: int = Query(0), limit: int = Query(100)):
    return await TaskService.get_all(skip, limit)

@router.get("/{id}", response_model=TaskResponse)
async def get_task(id: str):
    task = await TaskService.get_by_id(id)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.put("/{id}", response_model=TaskResponse)
async def update_task(id: str, data: TaskUpdate):
    task = await TaskService.update(id, data)
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    return task

@router.delete("/{id}", status_code=204)
async def delete_task(id: str):
    success = await TaskService.delete(id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
