# Registration API (FastAPI)

A small, real-world style user registration and login API, built step by step in the
**⚡ FastAPI Registration** course in Gargey Codes. Every file is commented to explain the FastAPI concept it uses.

## Run it

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env                                    # then set SECRET_KEY
uvicorn app.main:app --reload
```

Open http://127.0.0.1:8000/docs for the interactive docs: register a user, press 🔒 **Authorize**,
log in with the email as the username, then call `GET /users/me`.

## Test it

```bash
pytest -q
```

## Endpoints

| Method | Path | What it does |
|---|---|---|
| POST | `/auth/register` | JSON `{email, full_name, password}` → 201 with the public user (no password) · 409 duplicate email · 422 invalid input |
| POST | `/auth/login` | form fields `username` (the email) and `password` → `{access_token, token_type}` · 401 wrong credentials |
| GET | `/users/me` | needs `Authorization: Bearer <token>` → the current user · 401 without a valid token |
| GET | `/health` | `{"status": "ok"}` |

## Files

| File | Concept |
|---|---|
| `app/config.py` | Settings from environment variables (pydantic-settings), cached with `lru_cache` |
| `app/database.py` | SQLAlchemy engine, session factory, `get_db` dependency with `yield` |
| `app/models.py` | ORM model: how a user is stored (unique, indexed email; only the password hash) |
| `app/schemas.py` | Pydantic request/response models, `Field` limits, `field_validator`, `from_attributes` |
| `app/security.py` | Argon2 password hashing, JWT creation and decoding |
| `app/deps.py` | `Annotated` + `Depends`, `OAuth2PasswordBearer`, `get_current_user` dependency chain |
| `app/routers/auth.py` | `APIRouter`, `status_code`, `response_model`, `HTTPException`, `IntegrityError`, `BackgroundTasks`, `OAuth2PasswordRequestForm` |
| `app/routers/users.py` | A protected route |
| `app/main.py` | `lifespan`, CORS middleware, `include_router` |
| `tests/test_auth.py` | `TestClient`, `dependency_overrides`, in-memory SQLite |
