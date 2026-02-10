from fastapi import FastAPI
from contextlib import asynccontextmanager
from app.database import init_database
from app.schemas import UserCreate,UserResponse
from app.crud import create_user,get_users


@asynccontextmanager
async def lifespan(app : FastAPI):
    init_database()
    yield

app = FastAPI(lifespan=lifespan)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/users", response_model=UserResponse)
def create_user_endpoint(user : UserCreate):
    return create_user(user)

@app.get("/users",response_model=list[UserResponse])
def list_users_endpoint():
    return get_users()