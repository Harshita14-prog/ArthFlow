
from fastapi import FastAPI
from app.auth import router as auth_router
from fastapi import Depends
from app.dependencies import get_current_user
from app.models import User
from app.schemas import UserResponse

app = FastAPI(
    title="ArthFlow API",
    description="Project Management Platform",
    version="1.0.0"
)

app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to ArthFlow!",
        "status": "Running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}
    
    
@app.get("/api/auth/me", response_model=UserResponse)
def get_profile(current_user: User = Depends(get_current_user)):
    return current_user
