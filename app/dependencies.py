from typing import Annotated
from uuid import UUID

from fastapi import Depends

from app.exceptions import DocumentNotFoundError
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
    except KeyError as ke:
        raise DocumentNotFoundError(document_id) from ke


DocumentById = Annotated[Document, Depends(find_document)]
