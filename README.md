# Docs Assistant

An API that answers questions about uploaded documents and cites the passages it used. Files are processed in the background, searched by meaning, and answers are streamed as they are generated.

> **Status:** in development. The roadmap below shows what is finished.

## What makes it interesting

- **Cited answers.** Each answer links to its source passages, and the assistant says so when the documents do not contain an answer.
- **Asynchronous throughout.** The API stays responsive while files are processed and answers are streamed.
- **Measured quality.** Retrieval is scored against a fixed set of questions, so changes can be compared.
- **Replaceable models.** The language model sits behind an interface and runs locally by default, with no paid API needed.

## Planned stack

| Area | Technology | Used for |
|---|---|---|
| API | Python, FastAPI, Pydantic | Async REST API, validation, settings |
| Database | PostgreSQL, SQLAlchemy 2 (async), Alembic | Users, documents, migrations |
| Vector search | pgvector | Finding relevant passages |
| Document database | MongoDB | Conversation transcripts |
| Messaging | RabbitMQ, aio-pika | Document processing queue |
| File storage | MinIO (S3-compatible) | Uploaded files |
| Cache | Redis | Rate limits, cached embeddings |
| AI | Ollama | Local embeddings and answers |
| Streaming | Server-Sent Events | Answers sent as they are generated |
| Tests | pytest, Testcontainers | Unit tests, and tests against real services |
| Quality | Ruff, mypy, pre-commit | Linting, formatting, type checks |
| Delivery | Docker Compose, GitHub Actions | Local environment, CI, images |
| Monitoring | OpenTelemetry, Prometheus, Grafana | Traces, metrics, dashboards |

## Architecture

```mermaid
flowchart LR
    Client --> API[FastAPI]
    API --> PG[(PostgreSQL + pgvector)]
    API --> Mongo[(MongoDB)]
    API --> Redis[(Redis)]
    API --> S3[(MinIO)]
    API --> MQ[RabbitMQ]
    MQ --> Worker[Processing worker]
    Worker --> S3
    Worker --> PG
    Worker --> LLM[Ollama]
    API --> LLM
```

## Roadmap

### 1. FastAPI basics
- [x] FastAPI project managed with uv
- [x] Document metadata CRUD with Pydantic, stored in memory
- [x] Dependency injection, settings and error handling
- [x] App split into routers, schemas and dependencies
- [x] API tests, Ruff and mypy

### 2. Persistence
- [ ] Docker Compose with PostgreSQL
- [ ] Async SQLAlchemy models and Alembic migrations
- [ ] JWT authentication and per-user documents
- [ ] CI running linters and tests

### 3. Document processing
- [ ] File uploads to MinIO, with type and size limits
- [ ] RabbitMQ worker with retries and a dead-letter queue
- [ ] Text extraction, chunking and embeddings
- [ ] Processing status endpoint

### 4. Answers
- [ ] Similarity search with pgvector, limited to the user's documents
- [ ] Answers with citations, streamed over SSE
- [ ] Conversation transcripts in MongoDB
- [ ] Rate limiting with Redis
- [ ] Retrieval evaluation set and score

### 5. Release
- [ ] Traces, metrics and a Grafana dashboard
- [ ] Production Docker image
- [ ] Deployed demo or recorded walkthrough
- [ ] Example requests and setup instructions in this README

### Optional extensions
- [ ] Usage counters in DynamoDB, using DynamoDB Local
- [ ] AWS deployment described with Terraform
- [ ] Booking Platform integration: answer questions from a business's documents

## Design decisions

Significant choices are recorded in `docs/decisions/`: the context, the decision and its trade-offs.
