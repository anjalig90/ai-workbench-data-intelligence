# Architecture

```mermaid
flowchart TD
 U[Streamlit UI] --> C[Python application]
 C --> O[Ollama local LLM]
 C --> P[PDF extraction and LangChain splitting]
 P --> E[Hugging Face embeddings]
 E --> R[In-memory cosine retrieval]
 R --> O
 C --> D[Pandas data profiling]
 D --> S[SQLGlot validation]
 S --> Q[DuckDB read-only query]
 Q --> V[Results and evidence]
 V --> O
 C --> T[Evaluation checks]
```

Uploaded data is processed locally in the intended deployment. Chat history is session-scoped. No external LLM API is required. Model weights may require initial internet downloads. Do not expose unrestricted uploads or SQL execution to public users.
