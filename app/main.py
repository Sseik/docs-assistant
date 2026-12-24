from datetime import UTC, datetime
from uuid import UUID, uuid4

from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field


class DocumentCreate(BaseModel):
    title: str = Field(min_length=1)
    description: str | None = Field(default=None)


class DocumentUpdate(BaseModel):
    #title can be None only when it's unset so it can be excluded
    title: str = Field(default=None, min_length=1)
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


@app.patch("/documents/{document_id}")
async def update_document(document_id: UUID, doc: DocumentUpdate) -> Document:
    try:
        stored_document = documents[document_id]
        updated_data = doc.model_dump(exclude_unset=True)
        updated_document = stored_document.model_copy(update=updated_data)
        documents[document_id] = updated_document
        return updated_document
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Document not found"
        )


@app.delete("/documents/{document_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_document(document_id: UUID) -> None:
    try:
        del documents[document_id]
    except KeyError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND, detail="Document not found"
        )
