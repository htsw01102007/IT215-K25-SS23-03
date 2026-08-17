from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from middlewares.logging import custom_logging_middleware
from routers.auth_router import router as auth_router
from routers.resource_router import router as resource_router

app = FastAPI(title="Learning Resources Management API")


ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:5173",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PATCH", "DELETE", "OPTIONS"],
    allow_headers=["Authorization", "Content-Type"],
)


app.middleware("http")(custom_logging_middleware)


app.include_router(auth_router)
app.include_router(resource_router)