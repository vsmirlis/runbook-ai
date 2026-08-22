# Runbook AI

An approval-gated operations assistant that retrieves approved runbooks, cites its evidence, proposes typed diagnostic actions, and records every human decision.

**Live demo:** <https://runbook-ai.kilobyte.gr/>  
**Portfolio:** <https://portfolio.kilobyte.gr/>

![Runbook AI operations assistant](docs/runbook-ai-dashboard.png)

## Why this project exists

Operational AI becomes dangerous when generated text is treated as authorization. Runbook AI separates four responsibilities:

1. Retrieval finds relevant approved knowledge.
2. The assistant explains evidence with citations.
3. A typed tool registry limits what can be proposed.
4. A human approval engine decides whether an action may execute.

The public demo uses synthetic runbooks and simulated tools. It does not connect to production infrastructure or an external LLM.

## Features

- Search and ranking across approved operational runbooks
- Grounded answers with source excerpts and confidence indicators
- Typed, allowlisted diagnostic-action proposals
- Explicit approve/deny workflow
- Risk levels and command previews
- Audit trail for questions, decisions, and simulated outcomes
- Provider boundary for deterministic, local, or cloud model adapters
- FastAPI validation, bounded inputs, API tests, UI tests, Docker, and CI

## Technology

- **API:** Python 3.11+, FastAPI, Pydantic
- **Retrieval:** transparent lexical ranking with source excerpts
- **Frontend:** React 19, TypeScript, Vite
- **Testing:** Pytest, FastAPI TestClient, Vitest, Testing Library
- **Delivery:** Docker, Nginx, Compose, GitHub Actions

## Quick start

```bash
make install
```

Run the API:

```bash
api/.venv/bin/uvicorn app.main:app --app-dir api --port 4500
```

Run the interface in another terminal:

```bash
npm run dev --prefix web
```

- Interface: <http://localhost:4600>
- API documentation: <http://localhost:4500/api/docs>

Run the complete quality pipeline:

```bash
make check
```

## API routes

| Method | Route | Purpose |
|---|---|---|
| `GET` | `/api/health` | Service and safety mode |
| `GET` | `/api/runbooks` | Approved knowledge sources |
| `POST` | `/api/search` | Retrieve relevant citations |
| `POST` | `/api/ask` | Produce grounded guidance and optional action proposal |
| `GET` | `/api/audit` | Decision and tool-event history |
| `POST` | `/api/actions/:id/approve` | Approve a simulated action |
| `POST` | `/api/actions/:id/deny` | Deny a proposed action |

## Trust model

The model/provider is never an authorization boundary. Generated output may propose only typed actions. Independent policy, actor identity, argument validation, and audit persistence are required before execution.

See [docs/architecture.md](docs/architecture.md) for provider, retrieval, approval, tool, and production trust boundaries.

## Docker

```bash
docker compose up --build
```

Then open <http://localhost:8080>.

## License

MIT © 2026 Vasileios Smyrlis
