from collections.abc import Generator
from typing import Any
from uuid import UUID

import pytest
from fastapi.testclient import TestClient

from app.config import Settings, get_settings
from app.dependencies import get_document_store
from app.main import app
from app.schemas import Document


@pytest.fixture
def client() -> Generator[TestClient]:
    documents: dict[UUID, Document] = {}
    settings = Settings(app_name="tests", environment="test")
    app.dependency_overrides[get_document_store] = lambda: documents
    app.dependency_overrides[get_settings] = lambda: settings
    yield TestClient(app)
    app.dependency_overrides.clear()


@pytest.fixture
def documents(client: TestClient) -> list[Any]:
    titles: list[str] = ["test1", "test2"]
    return [client.post("/documents", json={"title": title}).json() for title in titles]
