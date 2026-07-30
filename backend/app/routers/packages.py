from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Query, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db import get_db
from app.models import Package
from app.schemas import PackageCreate, PackageOut
from app.security import decode_access_token


router = APIRouter()
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def current_subject(token: Annotated[str, Depends(oauth2_scheme)]) -> str:
    return decode_access_token(token)


@router.get("", response_model=list[PackageOut])
def list_packages(
    db: Annotated[Session, Depends(get_db)],
    city: str | None = None,
    min_price: float | None = Query(default=None, ge=0),
    max_price: float | None = Query(default=None, ge=0),
    min_rating: float | None = Query(default=None, ge=0, le=5),
) -> list[PackageOut]:
    stmt = select(Package)
    if city:
        stmt = stmt.where(Package.city.ilike(city))
    if min_price is not None:
        stmt = stmt.where(Package.price >= min_price)
    if max_price is not None:
        stmt = stmt.where(Package.price <= max_price)
    if min_rating is not None:
        stmt = stmt.where(Package.rating >= min_rating)
    return list(db.execute(stmt).scalars().all())


@router.post("", response_model=PackageOut, status_code=status.HTTP_201_CREATED)
def create_package(
    payload: PackageCreate,
    db: Annotated[Session, Depends(get_db)],
    subject: Annotated[str, Depends(current_subject)],
) -> PackageOut:
    if not subject:
        raise HTTPException(status_code=401, detail="Unauthorized")
    new_package = Package(**payload.model_dump())
    db.add(new_package)
    db.commit()
    db.refresh(new_package)
    return PackageOut.model_validate(new_package)
