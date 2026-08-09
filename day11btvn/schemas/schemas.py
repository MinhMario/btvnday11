from pydantic import BaseModel, ConfigDict, Field


class BookCreateSchema(BaseModel):
    title: str = Field(..., max_length=255)
    author: str = Field(..., max_length=100)
    category: str = Field(..., max_length=100)
    price: float
    borrow_count: int = 0
    available_quantity: int = 0


class BookUpdateSchema(BaseModel):
    title: str | None = Field(default=None, max_length=255)
    author: str | None = Field(default=None, max_length=100)
    category: str | None = Field(default=None, max_length=100)
    price: float | None = None
    borrow_count: int | None = None
    available_quantity: int | None = None


class BookResponseSchema(BaseModel):
    id: int
    title: str
    author: str
    category: str
    price: float
    borrow_count: int
    available_quantity: int

    model_config = ConfigDict(from_attributes=True)