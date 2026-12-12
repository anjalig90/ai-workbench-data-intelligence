# Local setup

Install Ollama from https://ollama.com/ and Python 3.11 or 3.12.

```sh
ollama pull qwen2.5:1.5b
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m pytest
streamlit run app.py
```

Start Ollama before chatting. Data Explorer works without a model except AI explanations. Use non-sensitive CSV files only. SQL is drafted, not executed. Chat history is session-only.
