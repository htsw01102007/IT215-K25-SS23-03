from fastapi import HTTPException, status
from database import USERS
from schemas.auth_schema import LoginRequest
from security.jwt import create_access_token


class AuthService:
    @staticmethod
    def login_user(req: LoginRequest) -> dict:
        user = USERS.get(req.username)


        if not user or user["password"] != req.password:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid username or password",
            )


        if not user["is_active"]:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Account is locked",
            )


        access_token = create_access_token(
            data={"sub": user["username"], "role": user["role"]}
        )
        return {"access_token": access_token, "token_type": "bearer"}