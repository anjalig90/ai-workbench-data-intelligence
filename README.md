# AI Workbench — Generative AI & Data Intelligence

A local-first conversational AI prototype for business analytics, document intelligence and professional productivity. Built with Python, Streamlit, Ollama, LangChain text splitters, Hugging Face embeddings and DuckDB.

## Workspaces
| Workspace | Capability |
|---|---|
| AI Chat | Session conversation history, SQL and writing assistance |
| Document Intelligence | PDF retrieval, page excerpts and generated answers |
| AI Data Analyst | CSV/XLSX profiling, reviewed SQL, charts and CSV exports |
| Productivity Studio | Six prompt templates and downloadable Markdown drafts |
| Model Playground | Two local models, side-by-side responses and latency |
| AI Evaluation | Known-answer SQL benchmark and citation membership checks |

## Run locally
Install Python 3.11 and [Ollama](https://ollama.com/), then:
```sh
ollama pull qwen2.5:1.5b
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-data.txt -r requirements-rag.txt
python -m pytest -q
streamlit run app.py
```
Try [synthetic sample sales data](samples/sales.csv). Expected total sales: 4700.

## Documentation
- [Architecture](docs/architecture.md)
- [Setup](docs/setup.md)
- [RAG](docs/rag.md)
- [Analytics](docs/analytics.md)
- [Productivity](docs/productivity.md)
- [Evaluation](docs/evaluation.md)
- [Learning and interview guide](docs/interview-guide.md)

## Validation and limitations
[Application CI run](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910286043) passed with analytics dependencies. This does not validate real LLM inference, embedding downloads, visual rendering or factual grounding. RAG uses in-memory retrieval rather than persistent ChromaDB. SQL validation is not a hardened multi-tenant sandbox. Public deployment is pending. No paid API required for local operation; hardware and internet for model downloads are needed. Use non-sensitive inputs only.
