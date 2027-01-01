"""Tests with TestClient and a throwaway in-memory database (dependency_overrides)."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app
from app.security import create_access_token

# One in-memory SQLite database shared by every connection (StaticPool), fresh for each test.
engine = create_engine("sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool)
TestingSession = sessionmaker(bind=engine, autoflush=False, expire_on_commit=False)


def override_get_db():
    db = TestingSession()
    try:
        yield db
    finally:
        db.close()


@pytest.fixture
def client():
    Base.metadata.create_all(bind=engine)
    app.dependency_overrides[get_db] = override_get_db  # swap the real DB for the test DB
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()
    Base.metadata.drop_all(bind=engine)


ASHA = {"email": "Asha@Example.com", "full_name": "  Asha   Rao ", "password": "gargey123"}


def register(client, **changes):
    return client.post("/auth/register", json={**ASHA, **changes})


def login(client, email="asha@example.com", password="gargey123"):
    return client.post("/auth/login", data={"username": email, "password": password})


def test_register_returns_201_and_hides_password(client):
    r = register(client)
    assert r.status_code == 201
    body = r.json()
    assert body["email"] == "asha@example.com"  # stored lower-case
    assert body["full_name"] == "Asha Rao"  # cleaned by the validator
    assert "password" not in body and "hashed_password" not in body
    assert body["is_active"] is True and body["id"] == 1


def test_duplicate_email_is_409(client):
    register(client)
    r = register(client, email="asha@example.com")
    assert r.status_code == 409
    assert r.json() == {"detail": "Email already registered"}


@pytest.mark.parametrize("changes, field", [
    ({"email": "not-an-email"}, "email"),
    ({"password": "short1"}, "password"),
    ({"password": "onlyletters"}, "password"),
    ({"full_name": "A"}, "full_name"),
])
def test_invalid_input_is_422(client, changes, field):
    r = register(client, **changes)
    assert r.status_code == 422
    assert r.json()["detail"][0]["loc"] == ["body", field]


def test_missing_field_is_422(client):
    r = client.post("/auth/register", json={"email": "a@b.com"})
    assert r.status_code == 422
    assert {e["loc"][-1] for e in r.json()["detail"]} == {"full_name", "password"}


def test_login_and_me(client):
    register(client)
    r = login(client)
    assert r.status_code == 200
    token = r.json()["access_token"]
    assert r.json()["token_type"] == "bearer"
    me = client.get("/users/me", headers={"Authorization": f"Bearer {token}"})
    assert me.status_code == 200 and me.json()["email"] == "asha@example.com"


def test_wrong_password_and_unknown_user_look_the_same(client):
    register(client)
    a, b = login(client, password="wrong999"), login(client, email="nobody@example.com")
    assert a.status_code == b.status_code == 401
    assert a.json() == b.json() == {"detail": "Incorrect email or password"}
    assert a.headers["www-authenticate"] == "Bearer"


def test_me_requires_a_valid_token(client):
    register(client)
    assert client.get("/users/me").status_code == 401
    assert client.get("/users/me", headers={"Authorization": "Bearer garbage"}).status_code == 401
    expired = create_access_token("asha@example.com", expires_minutes=-1)
    assert client.get("/users/me", headers={"Authorization": f"Bearer {expired}"}).status_code == 401


def test_passwords_are_hashed_with_a_salt(client):
    from app.security import hash_password, verify_password
    h1, h2 = hash_password("gargey123"), hash_password("gargey123")
    assert h1 != h2 and h1.startswith("$argon2")
    assert verify_password("gargey123", h1) and not verify_password("gargey124", h1)


def test_health_and_docs(client):
    assert client.get("/health").json() == {"status": "ok"}
    schema = client.get("/openapi.json").json()
    assert {"/auth/register", "/auth/login", "/users/me"} <= set(schema["paths"])
