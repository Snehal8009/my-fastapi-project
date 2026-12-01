import os
import mysql.connector
from dotenv import load_dotenv
from fastapi import FastAPI
from src.task.router import task_router
from src.user.router import router as user_router
from src.user.models import create_user_table

app = FastAPI(title="This is my Task management Application ")
app.include_router(task_router)

app.include_router(user_router)
@app.on_event("startup")
def startup():
    create_user_table()
@app.get("/")
def home():
    return{"message":"Task Management API running"}

# Connect to MySQL
load_dotenv()
def get_connection():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME", "task"),
    )





