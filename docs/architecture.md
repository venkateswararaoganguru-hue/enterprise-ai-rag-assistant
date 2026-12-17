# Architecture

An educational, read-only RAG assistant built as a portfolio
implementation with **synthetic sample policies** — not employer
code, no employer or customer data, and the sample documents are not
real health or human services guidance.

## Data flow

```text
Ingestion (offline):
  data/sample_documents (PDF/TXT/MD)
    ─► ingestion/document_loader.py   load_documents()
    ─► ingestion/text_splitter.py     split_documents(chunk 900 / overlap 150)
    ─► app/embeddings.py              MiniLM embeddings (384-dim)
    ─► app/vector_store.py            Pinecone index (dense, cosine)
         via ingestion/ingest.py / create_index.py

Query (online):
  POST /ask ─► app/agents.py route_question()   deterministic intent router
            ─► app/rag_pipeline.py ask_question()
                 retriever similarity search ─► build_context()
                 ─► Gemini via LangChain ─► cited answer + sources
  Streamlit UI (frontend/streamlit_app.py) calls the same pipeline.

Evaluation:
  evaluation/evaluate.py ─► document-source recall@4 over
  evaluation/questions.json (copied from questions.example.json)
```

## Components

| Module | Responsibility |
|---|---|
| `ingestion/` | Load local documents, split into overlapping chunks, embed, and index into Pinecone. Index dimension (384) and cosine metric must match the embedding model. |
| `app/embeddings.py` | Single place that constructs the MiniLM embedding model, so ingestion and query paths cannot drift apart. |
| `app/vector_store.py` | Pinecone access: `get_vector_store()` for retrieval, `index_documents()` for writes. |
| `app/rag_pipeline.py` | `build_context()` assembles retrieved chunks with source markers; `ask_question()` accepts injected retriever/LLM, which is what makes the unit tests run without Pinecone or Gemini. |
| `app/agents.py` | Deterministic keyword router (`it_support`, `policy`, …). A demo router, **not** an autonomous multi-agent system. |
| `app/main.py` | FastAPI `GET /health`, `POST /ask`. |
| `app/config.py` | Environment-backed settings (`PINECONE_API_KEY`, `GOOGLE_API_KEY`, `PINECONE_INDEX_NAME`); secrets live in `.env`, never in git. |
| `evaluation/` | Recall@4 over labelled questions — retrieval quality only, not answer faithfulness. |
| `scripts/` | Manual credential/connectivity checks, kept out of the test suite. |

## Design decisions

- **Dependency injection at the pipeline seam.** `ask_question`
  takes retriever and LLM as parameters, so tests use fakes and the
  suite passes with no cloud accounts or charges.
- **One embedding definition.** Ingestion and querying share
  `get_embeddings()`; a dimension/model mismatch is the classic
  silent RAG failure and this removes the easiest way to cause it.
- **Citations identify sources, nothing more.** Retrieved citations
  name the source document; they are not independently verified
  claims, and the README says so.
- **Manual checks are scripts, not tests.** Anything needing real
  Pinecone/Gemini credentials lives in `scripts/`, so `pytest -q`
  stays hermetic.

## Limitations / not implemented

- No authentication, authorization, tenant isolation, per-document
  ACL filtering, or PHI safeguards. **Do not deploy with private or
  regulated data.**
- Confluence/SharePoint/ServiceNow/S3 connectors, OpenSearch hybrid
  retrieval, reranking, and multi-agent orchestration are future
  extensions, not present in this starter.
- Evaluation is source recall@4 only; faithfulness, citation
  validation, precision, and latency need labelled data before any
  accuracy claim.
- Requires Pinecone and Google Gemini accounts for the live path,
  which may incur charges.
