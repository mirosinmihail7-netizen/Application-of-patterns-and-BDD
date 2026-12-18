from pydantic import BaseModel, Field


class NoteCreate(BaseModel):
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)


class NoteUpdate(BaseModel):
    title: str = Field(min_length=1)
    content: str = Field(min_length=1)


class Note(BaseModel):
    id: int
    title: str
    content: str
