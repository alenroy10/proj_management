from pydantic import BaseModel, Field


class PaginationQuery(BaseModel):
    page: int = Field(default=1, ge=1)
    size: int = Field(default=10, ge=1, le=100)


class PaginatedResponse(BaseModel):
    page: int
    size: int
    total: int

