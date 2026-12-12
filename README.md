# AI Workbench — Applied AI & Enterprise Decision Intelligence

![Python](https://img.shields.io/badge/Python-technical%20stack-475569?style=flat-square) ![SQL](https://img.shields.io/badge/SQL-technical%20stack-475569?style=flat-square) ![Generative AI](https://img.shields.io/badge/Generative%20AI-technical%20stack-475569?style=flat-square) ![LangChain](https://img.shields.io/badge/LangChain-technical%20stack-475569?style=flat-square) ![Hugging Face](https://img.shields.io/badge/Hugging%20Face-technical%20stack-475569?style=flat-square) ![ChromaDB](https://img.shields.io/badge/ChromaDB-technical%20stack-475569?style=flat-square) ![Scikit-learn](https://img.shields.io/badge/Scikit--learn-technical%20stack-475569?style=flat-square) ![FastAPI](https://img.shields.io/badge/FastAPI-technical%20stack-475569?style=flat-square) ![Streamlit](https://img.shields.io/badge/Streamlit-technical%20stack-475569?style=flat-square) ![GitHub Actions](https://img.shields.io/badge/GitHub%20Actions-technical%20stack-475569?style=flat-square) ![Pytest](https://img.shields.io/badge/Pytest-technical%20stack-475569?style=flat-square)

[Live Streamlit showcase](https://ai-workbench-data-intelligence.streamlit.app/) · [Verified benchmark](docs/final-benchmark.md)

A local-first conversational AI prototype for business analytics, document intelligence and professional productivity. Built with Python, Streamlit, Ollama, LangChain text splitters, Hugging Face embeddings and DuckDB.

## Performance Benchmarks & Validation

| Metric | Measured result |
|---|---:|
| Synthetic transactions | 12,000 |
| Semantic retrieval top-1 | 83.33% (5/6) |
| TF-IDF top-1 | 33.33% (2/6) |
| Semantic Recall@3 | 100% (6/6) |
| Semantic MRR | 0.889 |
| Mean embedding retrieval latency | 43.01 ms |
| Mean TF-IDF retrieval latency | 3.09 ms |
| Previous-day forecast MAE | 4,345.38 |
| Rolling seven-day forecast MAE | 3,186.52 |
| MAE reduction | 26.67% |
| Synthetic quality rules passed | 5/5 |

[Benchmark evidence](docs/final-benchmark.md) · [Automated performance workflow](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/workflows/performance.yml) · [Benchmark source](public_demo/performance.py).

The automated workflow measures mean/P50/P95 latency, sequential operations per second, end-to-end SQL latency, RMSE, MAPE and test coverage. Generated JSON reports are published after successful execution. Timing is environment-dependent; in-process API tests are not concurrent network load tests. Six retrieval questions do not establish general model accuracy.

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
pip install -r requirements-data.txt -r requirements-rag.txt -r public_demo/requirements-api.txt
PYTHONPATH=.:public_demo python -m pytest -q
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
[Application CI run](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910286043) passed with analytics dependencies. This does not validate real LLM inference, embedding downloads, visual rendering or factual grounding. RAG uses in-memory retrieval rather than persistent ChromaDB. SQL validation is not a hardened multi-tenant sandbox. The public showcase URL is owner-confirmed; latest hosted revision verification is pending. No paid API required for local operation; hardware and internet for model downloads are needed. Use non-sensitive inputs only.

## Verified release evidence

![Local chat interface](docs/screenshots/local-chat.png)

[Public demo screenshot](docs/screenshots/public-demo.png) · [Integration results](docs/integration-results.md)

- [AI integration](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48910488627): 12 tests, six initial UI smoke tests, actual Qwen inference.
- [PDF and vector validation](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48911055150): generated two-page PDF; both NumPy and ChromaDB retrieved the correct page.
- [Browser review](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48911096354): local chat and isolated sample demo rendered.

Optional ChromaDB: `pip install -r requirements-vector.txt`. Public demo entry point: `public_demo/app.py`; see [deployment instructions](docs/public-demo.md). The public showcase is deployed at the linked URL; it does not run a live LLM. These small tests do not establish production readiness or general model accuracy.

## Final deployment scope — zero additional cost

The public application is the sample analytics demonstration (`public_demo/app.py`). No hosted conversational chatbot, external inference API, API key, paid GPU, or paid hosting is required. Local Ollama inference and document retrieval remain optional technical demonstrations on the user's own computer. The experimental `hf_space/` prototype is outside the supported release scope and should not be deployed. Recorded AI output in the public demo is explicitly labeled, not live inference. Public deployment URL has not yet been independently verified.

## Enterprise upgrade

[Public Streamlit showcase](https://ai-workbench-data-intelligence.streamlit.app/) · [Enterprise release guide](docs/enterprise-release.md)

Includes 12,000 seeded synthetic transactions, interactive TF-IDF search, approved natural-language SQL, rolling forecast baselines, Isolation Forest screening, quality checks, measured semantic retrieval comparison and local FastAPI endpoints. The latest release validation is pending; no paid inference or hosted chatbot is required.

## Project objective

Build a zero-cost applied AI decision-support platform that connects business analytics, information retrieval, local generative AI and measurable engineering validation. The goal is to turn structured transactions and unstructured policy documents into traceable answers, rather than merely demonstrate a chatbot.

## Business and engineering questions answered

| Area | Questions |
|---|---|
| Business intelligence | What are total revenue, direct cost and gross margin? How do revenue and margin vary by region and category? How does monthly revenue change? |
| Conversational analytics | Which approved SQL query matches a supported business question? Can the returned result be reconciled with source transactions? |
| Document intelligence | Which policy passage is relevant to a question? What page supports a local PDF answer? |
| Retrieval evaluation | Does lexical or embedding retrieval rank the labeled relevant policy higher? What are top-1 accuracy, recall@3, reciprocal rank and latency? |
| Forecasting | Which of yesterday, last-week and trailing-seven-day baselines has the lowest rolling one-step holdout MAE? |
| Anomaly screening | Which transactions are unusual relative to the modeled feature distribution? |
| Data quality | Are values missing, rows duplicated, quantities nonpositive, revenues negative or margins inconsistent? |
| API engineering | Can bounded requests return reproducible metrics, policy evidence and approved query results? |

## End-to-end workflow

```mermaid
flowchart TD
 A[Seeded synthetic transactions] --> B[Pandas derivation and validation]
 B --> C[Business dashboards]
 B --> D[Approved SQLite queries]
 B --> E[Forecast and anomaly screening]
 F[Synthetic policy documents] --> G[TF-IDF retrieval]
 F --> H[Local pretrained embeddings]
 G --> I[Ranked retrieval evaluation]
 H --> I
 J[Local PDF documents] --> K[Page extraction and chunking]
 K --> L[Embedding retrieval / optional ChromaDB]
 L --> M[Local Ollama answer and citation checks]
 C --> N[Streamlit showcase]
 D --> N
 E --> N
 G --> N
 I --> N
 B --> O[Local FastAPI service]
 G --> O
 D --> O
```

The public showcase uses synthetic data and bounded queries. Semantic benchmark results are recorded from validation runs when available; local PDF processing and generative inference are separate. Forecasts are not long-horizon projections, anomaly scores are not fraud labels, and the small labeled retrieval benchmark does not establish production accuracy.

## Technology Stack & Technical Competencies

| Domain | Technologies & Techniques | Application |
|---|---|---|
| Programming | Python, SQL, Pandas, NumPy | Data processing and analytical computations |
| Databases | SQLite, DuckDB, SQLGlot | Approved queries and controlled SQL execution |
| Generative AI | LLMs, Ollama, Qwen, prompt engineering | Local model inference and AI-assisted workflows |
| RAG | LangChain text splitters, PyPDF, ChromaDB | Document extraction, chunking, retrieval and citation checks |
| NLP | TF-IDF, Sentence Transformers, Hugging Face, cosine similarity | Document ranking and intent matching |
| Machine Learning | Scikit-learn, Isolation Forest | Unsupervised anomaly screening |
| Predictive Analytics | Time series, rolling averages, MAE | Rolling one-step revenue forecasts and baseline comparison |
| Business Intelligence | Streamlit, Plotly, KPI development | Interactive dashboards and decision support |
| Data Engineering | Transformation, profiling, validation | Structured and unstructured data processing |
| Data Governance | Quality rules, reconciliation, lineage documentation | Consistency checks and traceability |
| AI Evaluation | Top-1 accuracy, Recall@3, MRR, latency | Comparative retrieval benchmarking |
| API Engineering | FastAPI, REST, JSON, OpenAPI | Validated local analytical endpoints |
| Software Engineering | Modular architecture, Git, GitHub | Reproducible application development |
| Testing & Deployment | Pytest, GitHub Actions, Playwright, Streamlit Cloud | Automated validation and application delivery |

## Technical Highlights

- 12,000 reproducible synthetic enterprise transactions.
- Semantic retrieval top-1 accuracy: 83.3% versus 33.3% for TF-IDF; Recall@3: 100% versus 33.3%, on six labeled paraphrases.
- Rolling seven-day forecast MAE 26.7% below the previous-day baseline.
- Five automated data quality rules and five local REST endpoints.
- [Measured benchmark and limitations](docs/final-benchmark.md).

**Engineering principles:** Reproducibility · Evidence-based AI · Controlled SQL execution · Data privacy · Modular design · Automated testing · Cost-efficient deployment.

Results are synthetic and experimental, not production outcomes. Local generative inference is separate from the public showcase.
