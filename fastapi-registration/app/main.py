"""Application entry point. Run with:  uvicorn app.main:app --reload"""
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.config import get_settings
from app.database import Base, engine
from app.routers import auth, users

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Code before yield runs once at startup, code after yield once at shutdown.
    # Creating tables here is fine for learning; real projects use migrations (Alembic).
    Base.metadata.create_all(bind=engine)
    yield


app = FastAPI(title=settings.app_name, version="1.0.0", lifespan=lifespan)

# Middleware wraps EVERY request. CORS lets a browser frontend on another origin
# (e.g. a React app on localhost:5173) call this API. List exact origins in production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(users.router)


@app.get("/health", tags=["meta"])
def health() -> dict[str, str]:
    # Load balancers and uptime monitors call this to check the app is alive.
    return {"status": "ok"}
