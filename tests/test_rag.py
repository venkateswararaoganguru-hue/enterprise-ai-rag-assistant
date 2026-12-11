from langchain_core.documents import Document
from app.rag_pipeline import ask_question, build_context
from app.agents import route_question
from evaluation.evaluate import recall_at_k

class FakeStore:
    def similarity_search(self, question, k):
        return [Document(page_content="Submit an access request to the IT help desk.", metadata={"source": "it_access_policy.txt"})]

class FakeResponse:
    content = "Submit an access request [1]."
    text = "Submit an access request [1]."

class FakeLLM:
    def invoke(self, messages):
        return FakeResponse()

def test_rag_with_sources():
    result = ask_question("How do I request access?", retriever=FakeStore(), llm=FakeLLM())
    assert "[1]" in result["answer"]
    assert result["sources"][0]["source"] == "it_access_policy.txt"

def test_empty_question():
    import pytest
    with pytest.raises(ValueError):
        ask_question("  ", retriever=FakeStore(), llm=FakeLLM())

def test_router():
    assert route_question("Reset my password") == "it_support"
    assert route_question("What is the leave policy?") == "policy"

def test_recall():
    assert recall_at_k(["a.txt"], ["a.txt", "b.txt"]) == 0.5
