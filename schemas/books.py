from pydantic import BaseModel, Field, ConfigDict



class SBookAdd(BaseModel):
    title: str
    author: str
    year: int
    pages: int = Field(gt=10)
    is_read: bool = False




class SBook(SBookAdd):
    id: int

    model_config = ConfigDict(from_attributes=True)






class SBookUpdate(BaseModel):
    title: str | None = None
    author: str | None = None
    year: int | None = None
    pages: int | None = None
    is_read: bool | None = None
