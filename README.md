# Pratik Sah Assistant

A RAG chatbot that answers questions about Pratik Sah — his work, experience, projects, and blog — by scraping content from his website and retrieving relevant chunks via Qdrant.

## How it works

1. **Ingest** — Scrapes `https://pratik.dev/`, extracts text (stripping scripts/styles/nav), splits into chunks (1000 chars, 150 overlap), and stores embeddings in a local Qdrant collection.
2. **Retrieve** — On each query, the top-10 most similar chunks are fetched from the vector store.
3. **Generate** — A chat model (`deepseek-r1:1.5b` via OpenAI-compatible API) answers using only the retrieved context.

## Setup

```bash
pip install requests beautifulsoup4 langchain-core langchain-text-splitters langchain-qdrant qdrant-client langchain-openai
```

Set `OPENAI_API_KEY` and `OPENAI_BASE_URL` to point at a local Ollama instance (or any OpenAI-compatible endpoint):

**macOS / Linux:**

```bash
export OPENAI_BASE_URL=http://localhost:11434/v1
export OPENAI_API_KEY=ollama
```

**Windows (CMD):**

```cmd
set OPENAI_BASE_URL=http://localhost:11434/v1
set OPENAI_API_KEY=ollama
```

**Windows (PowerShell):**

```powershell
$env:OPENAI_BASE_URL="http://localhost:11434/v1"
$env:OPENAI_API_KEY="ollama"
```

## Usage

```bash
python main.py
```

The first run scrapes and indexes the website. Subsequent runs reuse the persisted Qdrant store. Type `exit` or `quit` to stop.

## Configuration

- `URLS` — list of pages to scrape
- `PERSIST_PATH` — local Qdrant storage directory
- `COLLECTION_NAME` — Qdrant collection name
- `template` — system prompt for the LLM
