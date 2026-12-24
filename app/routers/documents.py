from datetime import UTC, datetime
from uuid import uuid4

from fastapi import APIRouter, status

from app.dependencies import DocumentById, DocumentStore
from app.schemas import Document, DocumentCreate, DocumentUpdate

router = APIRouter(prefix="/documents", tags=["documents"])


@router.post("", status_code=status.HTTP_201_CREATED)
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


@router.get("")
async def get_documents(
    store: DocumentStore,
) -> list[Document]:
    return list(store.values())


@router.get("/{document_id}")
async def get_document(
    document: DocumentById,
) -> Document:
    return document


@router.patch("/{document_id}")
async def update_document(
    document: DocumentById,
    doc: DocumentUpdate,
    store: DocumentStore,
) -> Document:
    updated_data = doc.model_dump(exclude_unset=True)
    document = document.model_copy(update=updated_data)
    store[document.id] = document
    return document


@router.delete("/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(document: DocumentById, store: DocumentStore) -> None:
    del store[document.id]
