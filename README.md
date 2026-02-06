# client-server-v1-back

Простий API на FastAPI з кількома ендпоїнтами.

## Встановлення

```bash
pip install -r requirements.txt
```

## Запуск

```bash
uvicorn main:app --reload
```

Сервер буде доступний за адресою: http://127.0.0.1:8000

## Документація ендпоїнтів

У всіх ендпоїнтах опційно: **query** `user_id` (string) — для аналітики.

---

**1. GET /** — головна сторінка

| | |
|---|--|
| **Вхід** | Query: `user_id` (string, опційно) |
| **Вихід** | 200, JSON: `message`, `docs`, `health` |

---

**2. GET /health** — перевірка стану

| | |
|---|--|
| **Вхід** | Query: `user_id` (string, опційно) |
| **Вихід** | 200, JSON: `status` ("ok") |

---

**3. GET /items** — список елементів

| | |
|---|--|
| **Вхід** | Query: `user_id` (string, опційно) |
| **Вихід** | 200, JSON-масив об'єктів Item (див. нижче) |

---

**4. GET /items/{item_id}** — один елемент

| | |
|---|--|
| **Вхід** | Path: `item_id` (int). Query: `user_id` (string, опційно) |
| **Вихід** | 200, JSON: Item |
| **Помилки** | 404 — елемент не знайдено |

---

**5. POST /items** — створити елемент

| | |
|---|--|
| **Вхід** | Body (JSON): `name` (string), `description` (string, опційно), `price` (float). Query: `user_id` (string, опційно) — зберігається в елементі |
| **Вихід** | 201, JSON: створений Item |
| **Помилки** | 422 — невалідний body |

---

**6. DELETE /items/{item_id}** — видалити елемент

| | |
|---|--|
| **Вхід** | Path: `item_id` (int). Query: `user_id` (string, опційно) |
| **Вихід** | 204, без тіла |
| **Помилки** | 404 — елемент не знайдено |

---

**Схема Item (відповідь):** `id` (int), `name` (string), `description` (string | null), `price` (float), `user_id` (string | null).

## API (технічно)

- **Base:** `http://127.0.0.1:8000`
- **Авторизація:** немає
- **Спільний query-параметр (опційно):** `user_id` — для аналітики, на всіх ендпоїнтах
- **Ендпоїнти:** REST, JSON request/response. Items: `id`, `name`, `description?`, `price`, `user_id?` (зберігається при POST)
- **OpenAPI:** `/openapi.json`, інтерактивна документація: `/docs` (Swagger), `/redoc` (ReDoc)

## Приклад створення елемента (POST /items)

```json
{
  "name": "Назва",
  "description": "Опис (необов'язково)",
  "price": 99.99
}
```
