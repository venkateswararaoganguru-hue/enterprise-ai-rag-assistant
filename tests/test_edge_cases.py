"""Edge cases for retrieval evaluation and context building."""

from app.rag_pipeline import build_context
from evaluation.evaluate import recall_at_k


def test_recall_with_no_relevant_sources_is_zero():
    assert recall_at_k(["a.txt"], []) == 0.0
    assert recall_at_k([], ["a.txt"]) == 0.0


def test_build_context_with_no_documents():
    context, sources = build_context([])
    assert context == ""
    assert sources == []
