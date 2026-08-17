from fastapi import APIRouter, Depends
from schemas.auth_schema import LoginRequest, TokenResponse, UserResponse
from services.auth_service import AuthService
from dependencies.auth_dep import get_current_user

router = APIRouter(tags=["Authentication & Users"])


@router.get("/health", tags=["Public"])
def health_check():
    return {"status": "UP"}


@router.post("/auth/login", response_model=TokenResponse)
def login(req: LoginRequest):
    return AuthService.login_user(req)


@router.get("/users/me", response_model=UserResponse)
def get_me(current_user: dict = Depends(get_current_user)):
    return {
        "username": current_user["username"],
        "role": current_user["role"],
        "is_active": current_user["is_active"],
    }