from fastapi import FastAPI

from app.db import Base, engine
from app.routers import auth, packages


app = FastAPI(title="Tourista API", version="0.2.0")
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(packages.router, prefix="/packages", tags=["packages"])


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.on_event("startup")
def create_tables() -> None:
    Base.metadata.create_all(bind=engine)
