# Changelog

All notable changes to this project are documented here. Dates are the
actual dates changes were made.

## 2026-12-17

### Added
- Architecture guide in `docs/architecture.md` (component map, data
  flow, design decisions, limitations).
- `Makefile` with install/test/ingest/run/ui/evaluate targets matching
  the README commands, and an MIT `LICENSE`.
- Edge-case tests for empty retrieval/context inputs; 6 tests passing.
  Live Pinecone/Gemini paths require the user's own API keys.

### Fixed
- README merge conflict resolved, LLM provider documentation aligned
  with the code (Gemini), lazy imports, and manual credential checks
  moved out of the test suite into `scripts/`.

## 2026-12-10

Initial commit: document ingestion and chunking, MiniLM embeddings,
Pinecone retrieval, Gemini answer generation via LangChain with cited
sources, FastAPI and Streamlit front ends, a deterministic intent
router, and recall@4 retrieval evaluation over synthetic sample
policies.
