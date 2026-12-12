# Learning and interview guide

1. Explain an LLM: pretrained model predicting tokens; this project integrates rather than trains one.
2. Explain RAG: extract PDF text, split, embed, retrieve relevant chunks, then supply evidence to the model.
3. Explain embeddings: numerical representations used for similarity search, not factual guarantees.
4. Explain SQL grounding: model drafts SQL, user reviews it, DuckDB computes the answer from the uploaded table.
5. Explain safety: restricted SQL syntax and disabled external access reduce risk but are not a hardened sandbox.
6. Explain evaluation: deterministic expected SQL answers and citation membership checks; neither proves general LLM accuracy.
7. Reproduce: run local chat, upload samples/sales.csv, query total sales (4700), then test a PDF with known answers.
8. Explain limitations: small local models can make mistakes, scanned PDFs unsupported, public inference not validated.

## Enterprise upgrade interview preparation

- Why synthetic data? Reproducibility and privacy; no real business outcomes claimed.
- Why fixed SQL templates? Bound query execution; unsupported intents abstain, similarity is not calibrated confidence.
- Why embeddings? Paraphrase retrieval; six cases yielded 5/6 top-1 versus 2/6 lexical, but margin ranked third.
- Why rolling forecast? Each prediction uses earlier observations only; 7-day baseline MAE 3186.52 versus 4345.38 naive.
- Why Isolation Forest? Unsupervised unusual-record ranking, not fraud classification.
- Why FastAPI? Reusable validated local endpoints; no production authentication or load tests.
- How was CI repaired? Installed API and RAG dependencies and set module search path rather than suppressing tests.
- Reproduce locally before describing personal implementation in interviews.
