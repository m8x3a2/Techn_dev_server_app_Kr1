from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.models import User, UserWithAge, Feedback, FeedbackValidated
from app.feedback_store import add_feedback


#  1.1

app = FastAPI(
    title="КР1 — FastAPI",
    description="Контрольная работа №1. Все задания в одном проекте.",
    version="1.0.0",
)

app.mount("/static", StaticFiles(directory="static"), name="static")


#    1.1 — GET /
@app.get("/")
async def root():
    """   1.1 — приветственный JSON"""
    return {"message": "Добро пожаловать в моё приложение FastAPI!"}


#    1.2 — GET /html
@app.get("/html")
async def read_html():
    """   1.2 — возвращает HTML-страницу"""
    return FileResponse("static/index.html")


#    1.3  POST /calculate
class CalculateRequest(BaseModel):
    num1: float
    num2: float


@app.post("/calculate")
async def calculate(request: CalculateRequest):
    """   1.3 — возвращает сумму num1 и num2"""
    return {"result": request.num1 + request.num2}


#    1.4  GET /users
current_user = User(name="Иван Иванов", id=1)


@app.get("/users")
async def get_users():
    """   1.4 — возвращает данные пользователя"""
    return current_user


#    1.5  POST /user
@app.post("/user")
async def check_adult(user: UserWithAge):
    """   1.5 — добавляет поле is_adult"""
    return {"name": user.name, "age": user.age, "is_adult": user.age >= 18}


#    2.1  POST /feedback
@app.post("/feedback")
async def submit_feedback(feedback: Feedback):
    """   2.1 — сохраняет отзыв"""
    add_feedback(feedback.name, feedback.message)
    return {"message": f"Feedback received. Thank you, {feedback.name}."}


#    2.2 — POST /feedback/validated
@app.post("/feedback/validated")
async def submit_validated_feedback(feedback: FeedbackValidated):
    add_feedback(feedback.name, feedback.message)
    return {"message": f"Спасибо, {feedback.name}! Ваш отзыв сохранён."}
