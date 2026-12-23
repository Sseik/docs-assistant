from datetime import UTC, datetime
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = Field(default=None)


class Document(DocumentCreate):
    id: UUID
    created_at: datetime


app = FastAPI()
documents: dict[UUID, Document] = {}


@app.get("/health")
async def healthcheck() -> dict[str, str]:
    return {"status": "ok"}


@app.post("/documents", status_code=status.HTTP_201_CREATED)
async def create_document(doc: DocumentCreate) -> Document:
    document_id = uuid4()
    document = Document(
        **doc.model_dump(), id=document_id, created_at=datetime.now(UTC)
    )
    documents[document_id] = document
    return document


@app.get("/documents")
async def get_documents() -> list[Document]:
    return list(documents.values())


@app.get("/documents/{document_id}")
async def get_document(document_id: UUID) -> Document:
    try:
        return documents[document_id]
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Document not found"
        )
