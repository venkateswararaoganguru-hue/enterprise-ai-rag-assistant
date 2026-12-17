.PHONY: install test ingest run ui evaluate docker clean

install:
	pip install -r requirements.txt

test:
	python -m pytest -q

# Live paths below need PINECONE_API_KEY / GOOGLE_API_KEY in .env
# (see .env.example) and may incur charges.
ingest:
	python -m ingestion.ingest

run:
	uvicorn app.main:app --reload

ui:
	streamlit run frontend/streamlit_app.py

evaluate:
	python -m evaluation.evaluate

docker:
	docker build -t enterprise-rag .
	docker run --rm --env-file .env -p 8501:8501 enterprise-rag

clean:
	rm -rf .pytest_cache **/__pycache__
