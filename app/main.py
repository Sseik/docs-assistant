from datetime import UTC, datetime
from typing import Annotated
from uuid import UUID, uuid4

from fastapi import Depends, FastAPI, HTTPException, status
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


async def get_document_store() -> dict[UUID, Document]:
    return documents


DocumentStore = Annotated[dict[UUID, Document], Depends(get_document_store)]


async def find_document(
    document_id: UUID,
    store: DocumentStore,
) -> Document:
    try:
        return store[document_id]
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Document not found"
        )


DocumentById = Annotated[Document, Depends(find_document)]


app = FastAPI()
documents: dict[UUID, Document] = {}


@app.get("/health")
async def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/documents", status_code=status.HTTP_201_CREATED)
async def create_document(
    doc: DocumentCreate,
    store: DocumentStore,
) -> Document:
    document_id = uuid4()
    document = Document(
        **doc.model_dump(), id=document_id, created_at=datetime.now(UTC)
    )
    store[document_id] = document
    return document


@app.get("/documents")
async def get_documents(
    store: DocumentStore,
) -> list[Document]:
    return list(store.values())


@app.get("/documents/{document_id}")
async def get_document(
    document: DocumentById,
) -> Document:
    return document


@app.patch("/documents/{document_id}")
async def update_document(
    document: DocumentById,
    doc: DocumentUpdate,
    store: DocumentStore,
) -> Document:
    updated_data = doc.model_dump(exclude_unset=True)
    document = document.model_copy(update=updated_data)
    store[document.id] = document
    return document


@app.delete("/documents/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(document: DocumentById, store: DocumentStore) -> None:
    del store[document.id]
