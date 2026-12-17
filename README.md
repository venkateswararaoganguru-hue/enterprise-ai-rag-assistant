# Enterprise AI Knowledge Assistant (RAG Demo)

An educational, **read-only** RAG assistant with document ingestion, Pinecone retrieval, Gemini answer generation (via LangChain), FastAPI, Streamlit, a simple intent router, and basic retrieval evaluation. Sample policies are **synthetic**, not real health or human services guidance.

## Architecture
Local PDF/TXT/MD → loader → chunker → MiniLM embeddings (384 dimensions) → Pinecone → similarity retrieval → Gemini LLM → cited answer.

## Setup
Requires Python 3.11+, a Pinecone account and Google Gemini API access (may incur charges).

```bash
python -m venv .venv
source .venv/bin/activate  # Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
cp .env.example .env  # On Windows: copy .env.example .env
```

Fill in `PINECONE_API_KEY`, `GOOGLE_API_KEY`, and `PINECONE_INDEX_NAME` in `.env`. In Pinecone, **create a dense index with dimension 384 and cosine metric** before ingestion. Index configuration must match the embedding model.

```bash
python -m ingestion.ingest
streamlit run frontend/streamlit_app.py
```

Alternatively run the API:

```bash
uvicorn app.main:app --reload
```

Visit `http://127.0.0.1:8000/docs` and try `POST /ask` with `{"question":"How do I request access?"}`.

## Tests and evaluation

```bash
pytest -q
cp evaluation/questions.example.json evaluation/questions.json
python -m evaluation.evaluate
```

Evaluation computes simple document-source recall@4, not answer faithfulness. Expand with labeled test questions, precision, citation validation, and latency before claiming accuracy gains.

## Docker

```bash
docker build -t enterprise-rag .
docker run --env-file .env -p 8501:8501 enterprise-rag
```

## GitHub

```bash
git init
git add .
git commit -m "Initial RAG assistant"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/enterprise-ai-rag-assistant.git
git push -u origin main
```

## Scope and security
- Confluence, SharePoint, ServiceNow, S3 connectors, OpenSearch hybrid retrieval, and LangGraph multi-agent orchestration are **future extensions**, not implemented in this starter.
- The router in `app/agents.py` is a deterministic demo, **not** an autonomous multi-agent system.
- No authentication, authorization, tenant isolation, per-document ACL filtering, or PHI safeguards are implemented. **Do not deploy with private or regulated data.**
- Never commit `.env`, tokens, private documents, or real employee/patient data.
- Retrieved citations identify source documents but are not independently verified claims.

## Portfolio note

Built as a portfolio implementation with synthetic sample policies to
demonstrate enterprise RAG architecture. It is not employer code and contains
no employer or customer data. See
[my profile](https://github.com/venkateswararaoganguru-hue) for related
projects on agentic workflows, LLM evaluation, fraud detection,
recommendations, and MLOps.
