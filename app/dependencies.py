from typing import Annotated
from uuid import UUID

from fastapi import Depends, HTTPException, status

from app.schemas import Document

documents: dict[UUID, Document] = {}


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
