import re

from pydantic import BaseModel, Field, field_validator


#     1.4
class User(BaseModel):
    name: str
    id: int


#     1.5
class UserWithAge(BaseModel):
    name: str
    age: int


#     2.1
class Feedback(BaseModel):
    name: str
    message: str


#     2.2
BANNED_WORDS = ["кринж", "рофл", "вайб"]


class FeedbackValidated(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    message: str = Field(..., min_length=10, max_length=500)

    @field_validator("message")
    @classmethod
    def validate_message(cls, v: str) -> str:
        message_lower = v.lower()
        for word in BANNED_WORDS:
            # Проверяем слово в любом падеже
            pattern = r"\b" + re.escape(word) + r"(а|у|ом|е|ов)?\b"
            if re.search(pattern, message_lower, re.IGNORECASE):
                raise ValueError("Использование недопустимых слов")
        return v
