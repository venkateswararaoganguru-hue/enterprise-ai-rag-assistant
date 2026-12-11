"""Read-only tool routing demo. Add LangGraph orchestration after baseline evaluation."""
from app.rag_pipeline import ask_question

def route_question(question):
    text = question.lower()
    if any(word in text for word in ("access", "password", "ticket", "login")):
        return "it_support"
    if any(word in text for word in ("policy", "benefit", "leave", "eligibility")):
        return "policy"
    return "knowledge"

def run_agent(question):
    agent = route_question(question)
    result = ask_question(question)
    return {"agent": agent, **result}
