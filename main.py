from fastapi import FastAPI
from pydantic import BaseModel, Field

# Создаем приложение с описанием для Swagger
app = FastAPI(
    title="Book API",
    description="Практическое задание: глобальная переменная book",
    version="1.0.0"
)

# 1. Глобальная переменная
book: str = "это я"


# Модель запроса: принимает JSON с обязательным строковым полем book
class BookRequest(BaseModel):
    book: str = Field(
        ...,
        description="Название любимой книги",
        examples=["Мастер и Маргарита"]
    )


# 2. POST эндпоинт: принимает JSON и записывает книгу в глобальную переменную
@app.post("/book", summary="Сохранить любимую книгу")
def set_book(request: BookRequest):
    """
    Принимает JSON вида `{"book": "Название книги"}`
    и сохраняет значение в глобальную переменную `book`.
    """
    global book
    book = request.book
    return {
        "status": "success",
        "message": f"Книга '{book}' успешно сохранена"
    }


# 3. GET эндпоинт: возвращает строку с текущей книгой
@app.get("/book", summary="Получить любимую книгу")
def get_book():
    """
    Возвращает строку: `Любимая книга: <book>`
    """
    return f"Любимая книга: {book}"


а теперь я
