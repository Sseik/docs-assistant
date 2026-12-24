from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = Field(default=None)


class DocumentUpdate(BaseModel):
    # title can be None only when it's unset so it can be excluded
    title: str = Field(default=None, min_length=1)
    description: str | None = Field(default=None)


class Document(DocumentCreate):
    id: UUID
    created_at: datetime
