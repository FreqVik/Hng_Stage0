from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.routes import router as user

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(user)

@app.get("/")
def read_root():
    return {"User Profile Endpoint": "Welcome to the User Profile API"}

