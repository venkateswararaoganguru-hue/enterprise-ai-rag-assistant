"""Small manual retrieval evaluation with labeled relevant source filenames."""
import json
from pathlib import Path

def recall_at_k(candidates, relevant):
    if not relevant:
        return 0.0
    return len(set(candidates) & set(relevant)) / len(set(relevant))

def main():
    path = Path("evaluation/questions.json")
    if not path.exists():
        print("Create evaluation/questions.json from the example in README.md")
        return
    cases = json.loads(path.read_text(encoding="utf-8"))
    from app.vector_store import get_vector_store
    store = get_vector_store()
    scores = []
    for case in cases:
        docs = store.similarity_search(case["question"], k=4)
        found = [Path(d.metadata.get("source", "")).name for d in docs]
        score = recall_at_k(found, case["relevant_sources"])
        scores.append(score)
        print(f"{case['question']}: recall@4={score:.2f}")
    print(f"Mean recall@4: {sum(scores)/len(scores):.2f}" if scores else "No evaluation cases")

if __name__ == "__main__":
    main()
