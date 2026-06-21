# ⭐ Star Wars Movie Script Expert

A minimal Retrieval-Augmented Generation (RAG) example that scrapes original Star Wars movie scripts, splits them into chunks, stores embeddings in a Qdrant vector store, and answers user questions using a Chat LLM constrained to only cite the script content.

---

## 🚀 Features

- Scrapes scripts for the original trilogy from IMSDb
- Splits scripts into searchable chunks using a text splitter
- Stores and indexes embeddings in a local Qdrant collection
- Uses OpenAI embeddings + Chat model to answer queries using only script context

---

## 🧭 Quickstart

### Prerequisites

- **Python 3.12+**
- An OpenAI API key (set `OPENAI_API_KEY` in your environment)
- Docker (recommended) if you want to run a local Qdrant server

### Install

1. Create and activate a venv:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies (using pip):

```bash
pip install -e .
```

(Alternatively, use Poetry: `poetry install`)

Using `uv` (recommended)

If you use the `uv` developer tool, you can initialize the project, install the dependencies you need, and run the app with just a few commands. Install `uv` if you don't have it:

```bash
pip install uv
```

Then use the workflow below to set up and run the project:

```bash
uv init
uv add beautifulsoup4 langchain langchain-openai langchain-qdrant langchain-text-splitters qdrant-client
uv run main.py
```

Replace the deps in `uv add` with whatever you prefer or with `-e .` if you want to install the local package.

### Start Qdrant (optional — recommended for local use)

Run a local Qdrant instance with Docker:

```bash
docker run -p 6333:6333 qdrant/qdrant:latest
```

If you prefer using the embedded/local mode the script attempts to use a persist directory `./qdrant_db`.

### Run the app

```bash
python main.py
```

On first run the script will download and index the scripts (this may take a while). After indexing you'll see the prompt:

```
--- The Star Wars Movie Expert is ready to answer your questions ---
```

Type a question and press Enter. Type `exit` or `quit` to stop.

> Example: `Who says "I am your father"?`

---

## ⚙️ Configuration

- `PERSIST_PATH` — path to the Qdrant persistence directory (defaults to `./qdrant_db`)
- `COLLECTION_NAME` — name of the Qdrant collection (`star-wars-scripts`)
- Add or remove scripts by editing the `star_wars_scripts` list in `main.py`
- The code currently uses OpenAI embeddings and `ChatOpenAI` for responses. Set your OpenAI credentials in the environment.

---

## 🛠️ Extending

- Add more scripts (other movies or franchise content) by adding entries to `star_wars_scripts` and re-running the script.
- Swap LLMs/embeddings by replacing `OpenAIEmbeddings` or `ChatOpenAI` with alternatives that follow the same interfaces.
- Use a remote Qdrant cluster by configuring `QdrantClient` to point at a remote host instead of local persistence.

---

## ⚠️ Notes & Privacy

- The app scrapes public scripts from IMSDb — ensure you respect the source’s terms of service when using scraped content.
- Questions are answered based only on the ingested script text. If an answer isn't present in the scripts, the assistant replies: _"There is no information about this in the original Star Wars scripts."_

---

## 📦 Project

- Python: `>=3.12`
- Dependencies are listed in `pyproject.toml`

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Please open a PR or an issue describing the change.

---

## 📜 License

MIT

---

Happy exploring the galaxy far, far away! ✨
