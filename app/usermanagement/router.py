from fastapi import APIRouter, HTTPException, Depends, Query
from app.usermanagement.schemas import UserCreate, UserUpdate, UserResponse
from app.usermanagement.service import UserService
from app.core.security import get_current_user

router = APIRouter(prefix="/api/users", tags=["Users"])

@router.post("/", response_model=UserResponse, status_code=201)
async def create_user(data: UserCreate, current_user = Depends(get_current_user)):
    user = await UserService.create(data)
    return user

@router.get("/", response_model=list[UserResponse])
async def list_users(skip: int = Query(0), limit: int = Query(100)):
    return await UserService.get_all(skip, limit)

@router.get("/{id}", response_model=UserResponse)
async def get_user(id: str):
    user = await UserService.get_by_id(id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.put("/{id}", response_model=UserResponse)
async def update_user(id: str, data: UserUpdate):
    user = await UserService.update(id, data)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@router.delete("/{id}", status_code=204)
async def delete_user(id: str):
    success = await UserService.delete(id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")
