# Enterprise decision intelligence release

Public Streamlit: https://ai-workbench-data-intelligence.streamlit.app/ (owner-confirmed URL; latest deployed revision not independently verified).

Synthetic data: seeded transaction generator → Pandas financial derivations → filters, approved SQLite queries, quality checks, rolling one-step forecast baselines and Isolation Forest rankings. Synthetic policies → TF-IDF retrieval; optional local sentence embeddings → comparative evaluation. Local PDF RAG and Ollama remain separate. No hosted LLM or paid API.

API: `cd public_demo; pip install -r requirements-api.txt; uvicorn service:app --host 127.0.0.1 --port 8000`. Open `/docs` for OpenAPI. Endpoints: health, metrics, search, analytics, quality. Local only; no authentication or production load testing.

Semantic evaluation: six manually labeled paraphrases, not a representative independent benchmark. Forecasts are rolling one-step baselines; anomaly scores are not fraud labels. All business results are synthetic.
