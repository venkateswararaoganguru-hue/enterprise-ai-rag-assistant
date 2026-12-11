from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from app.agents import run_agent

app = FastAPI(title="Enterprise AI Knowledge Assistant")

class Query(BaseModel):
    question: str = Field(min_length=1, max_length=2000)

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask(query: Query):
    try:
        return run_agent(query.question)
    except (ValueError, RuntimeError) as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc
