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

## Verified release evidence

![Local chat interface](docs/screenshots/local-chat.png)

[Public demo screenshot](docs/screenshots/public-demo.png) · [Integration results](docs/integration-results.md)

- [AI integration](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910488627): 12 tests, six initial UI smoke tests, actual Qwen inference.
- [PDF and vector validation](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48911055150): generated two-page PDF; both NumPy and ChromaDB retrieved the correct page.
- [Browser review](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48911096354): local chat and isolated sample demo rendered.

Optional ChromaDB: `pip install -r requirements-vector.txt`. Public demo entry point: `public_demo/app.py`; see [deployment instructions](docs/public-demo.md). Public hosting is not yet deployed; sample demo does not run a live LLM. These small tests do not establish production readiness or general model accuracy.

## Final deployment scope — zero additional cost

The public application is the sample analytics demonstration (`public_demo/app.py`). No hosted conversational chatbot, external inference API, API key, paid GPU, or paid hosting is required. Local Ollama inference and document retrieval remain optional technical demonstrations on the user's own computer. The experimental `hf_space/` prototype is outside the supported release scope and should not be deployed. Recorded AI output in the public demo is explicitly labeled, not live inference. Public deployment URL has not yet been independently verified.

## Enterprise upgrade

[Public Streamlit showcase](https://ai-workbench-data-intelligence.streamlit.app/) · [Enterprise release guide](docs/enterprise-release.md)

Includes 12,000 seeded synthetic transactions, interactive TF-IDF search, approved natural-language SQL, rolling forecast baselines, Isolation Forest screening, quality checks, measured semantic retrieval comparison and local FastAPI endpoints. The latest release validation is pending; no paid inference or hosted chatbot is required.
