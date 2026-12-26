from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = Field(default=None)


class DocumentUpdate(BaseModel):
    # "" only means "not sent"; exclude_unset removes it before saving
    title: str = Field(default="", min_length=1)
    description: str | None = Field(default=None)


class Document(DocumentCreate):
    id: UUID
    created_at: datetime
