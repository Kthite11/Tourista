from pydantic import BaseModel, Field


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class LoginIn(BaseModel):
    email: str
    password: str = Field(min_length=4)


class PackageCreate(BaseModel):
    company_id: int
    title: str
    city: str
    price: float = Field(gt=0)
    rating: float = Field(default=0, ge=0, le=5)


class PackageOut(PackageCreate):
    id: int

    class Config:
        from_attributes = True
