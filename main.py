from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional

app = FastAPI(
    title="Client-Server API",
    description="Простий API на FastAPI",
    version="1.0.0",
)

# Універсальні CORS — дозволені будь-які джерела, методи та заголовки
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Демо-сховище в пам'яті
items_db: dict[int, dict] = {}
_next_id = 1


class ItemCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float = 0.0


class ItemResponse(BaseModel):
    id: int
    name: str
    description: Optional[str] = None
    price: float
    user_id: Optional[str] = None


@app.get("/")
def root(
    user_id: Optional[str] = Query(None, description="ID користувача для аналітики"),
):
    """Головна сторінка API."""
    return {
        "message": "Ласкаво просимо до API",
        "docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health(
    user_id: Optional[str] = Query(None, description="ID користувача для аналітики"),
):
    """Перевірка стану сервісу."""
    return {"status": "ok"}


@app.get("/items", response_model=list[ItemResponse])
def list_items(
    user_id: Optional[str] = Query(None, description="ID користувача для аналітики"),
):
    """Отримати список усіх елементів."""
    return [ItemResponse(id=k, **v) for k, v in items_db.items()]


@app.get("/items/{item_id}", response_model=ItemResponse)
def get_item(
    item_id: int,
    user_id: Optional[str] = Query(None, description="ID користувача для аналітики"),
):
    """Отримати елемент за ID."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Елемент не знайдено")
    return ItemResponse(id=item_id, **items_db[item_id])


@app.post("/items", response_model=ItemResponse, status_code=201)
def create_item(
    item: ItemCreate,
    user_id: Optional[str] = Query(None, description="ID користувача для аналітики"),
):
    """Створити новий елемент."""
    global _next_id
    item_id = _next_id
    _next_id += 1
    items_db[item_id] = {**item.model_dump(), "user_id": user_id}
    return ItemResponse(id=item_id, **items_db[item_id])


@app.delete("/items/{item_id}", status_code=204)
def delete_item(
    item_id: int,
    user_id: Optional[str] = Query(None, description="ID користувача для аналітики"),
):
    """Видалити елемент за ID."""
    if item_id not in items_db:
        raise HTTPException(status_code=404, detail="Елемент не знайдено")
    del items_db[item_id]
    return None
