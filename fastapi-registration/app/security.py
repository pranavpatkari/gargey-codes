"""Security helpers: password hashing and JWT access tokens."""
from datetime import datetime, timedelta, timezone

import jwt
from pwdlib import PasswordHash

from app.config import get_settings

settings = get_settings()

# Argon2: a slow, salted hash designed for passwords. "Slow" is the point: it makes
# guessing billions of passwords from a stolen database impractical. Never use md5/sha256 here.
password_hash = PasswordHash.recommended()


def hash_password(plain: str) -> str:
    return password_hash.hash(plain)  # a new random salt each time, so equal passwords get different hashes


def verify_password(plain: str, hashed: str) -> bool:
    return password_hash.verify(plain, hashed)


def create_access_token(subject: str, expires_minutes: int | None = None) -> str:
    # A JWT is a signed (not encrypted!) JSON payload. Anyone can READ it, but nobody can
    # CHANGE it without the secret key, because the signature would no longer match.
    minutes = expires_minutes if expires_minutes is not None else settings.access_token_expire_minutes
    expire = datetime.now(timezone.utc) + timedelta(minutes=minutes)
    payload = {"sub": subject, "exp": expire}  # "sub" = who the token is for, "exp" = when it dies
    return jwt.encode(payload, settings.secret_key, algorithm=settings.algorithm)


def decode_access_token(token: str) -> str | None:
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.algorithm])
    except jwt.PyJWTError:  # bad signature, expired, malformed...
        return None
    return payload.get("sub")
