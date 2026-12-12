# Security and deployment boundary

The public showcase uses synthetic data, deterministic analytics and recorded AI test outputs. It does not read API secrets, call inference providers, accept uploads or execute visitor SQL. Remove any previously configured Groq secret from the hosting dashboard and revoke unused keys. Local Ollama inference is intended for trusted single-user execution, not public hosting. Local SQL validation is defense in depth, not a hardened sandbox. Avoid sensitive documents. No security guarantee is implied. Docker packages only the public showcase.
