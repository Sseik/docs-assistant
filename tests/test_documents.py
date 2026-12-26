from typing import Any
from uuid import UUID, uuid4

import pytest
from fastapi import status
from fastapi.testclient import TestClient


def test_get_empty_documents(client: TestClient) -> None:
    res = client.get("/documents")
    documents = res.json()
    assert res.status_code == 200
    assert documents == []


def test_get_documents(client: TestClient, documents: list[Any]) -> None:
    res = client.get("/documents")
    fetched_documents = res.json()
    assert res.status_code == 200
    assert documents == fetched_documents
    assert fetched_documents[0]["id"] is not None


def test_get_document_by_id(client: TestClient, documents: list[Any]) -> None:
    document_id = documents[0]["id"]
    res = client.get(f"/documents/{document_id}")
    fetched_document = res.json()
    assert res.status_code == 200
    assert documents[0] == fetched_document


def test_create_document(client: TestClient) -> None:
    document_create: dict[str, str] = {"title": "test"}
    res = client.post("/documents", json=document_create)
    document = res.json()
    assert res.status_code == status.HTTP_201_CREATED
    assert document["id"] is not None
    assert document["created_at"] is not None
    assert document["title"] == "test"
    assert document["description"] is None


def test_update_document(client: TestClient, documents: list[Any]) -> None:
    document_id = documents[0]["id"]
    description = "Test Description"
    res = client.patch(f"/documents/{document_id}", json={"description": description})
    updated_document = res.json()
    fetched_document = client.get(f"/documents/{updated_document['id']}").json()
    assert res.status_code == 200
    assert updated_document["description"] == description
    assert documents[0]["title"] == updated_document["title"]
    assert updated_document == fetched_document


def test_delete_document(client: TestClient, documents: list[Any]) -> None:
    document_id = documents[0]["id"]
    res = client.delete(f"/documents/{document_id}")
    assert res.status_code == 204
    res = client.get(f"/documents/{document_id}")
    assert res.status_code == 404
    fetched_documents = client.get("/documents").json()
    assert fetched_documents == [documents[1]]


@pytest.mark.parametrize("method", ["GET", "PATCH", "DELETE"])
@pytest.mark.parametrize(
    ("document_id", "expected"), [(uuid4(), 404), ("not-a-uuid", 422)]
)
def test_wrong_id(
    client: TestClient, method: str, document_id: str | UUID, expected: int
) -> None:
    json = {"title": "title"} if method == "PATCH" else None
    res = client.request(method, f"/documents/{document_id}", json=json)
    assert res.status_code == expected


@pytest.mark.parametrize("method", ["PATCH", "POST"])
@pytest.mark.parametrize("title", ["", None])
def test_wrong_title(
    client: TestClient, documents: list[Any], method: str, title: str | None
) -> None:
    path = f"/documents/{documents[0]['id']}" if method == "PATCH" else "/documents"
    res = client.request(method, path, json={"title": title})
    assert res.status_code == 422
