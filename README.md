# Vector DB Benchmarking for RAG

Portfolio-grade mini poc for AI Solution Architects.

**Category:** RAG


## Problem Statement
Enterprise AI teams need structured tooling for vector db benchmarking for rag.

## Architecture
See [docs/architecture.md](docs/architecture.md)

## Setup
```bash
cd backend && pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Project structure
```
backend/     # FastAPI API + lab runtime
frontend/    # HTML/CSS/JS UI served at /lab-ui
tests/       # pytest suite
docs/        # architecture & research notes
```

## Run
```bash
docker compose up --build
```

## Tests
```bash
pytest tests/
```

## Security Notes
- No secrets in repository
- Environment variables via `.env`
- Input validation on all endpoints

## Future Roadmap
See [docs/roadmap.md](docs/roadmap.md)

## Portfolio Positioning
Demonstrates AI architecture, implementation, and operational readiness.
