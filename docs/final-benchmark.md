# Verified benchmark

[Release validation](https://github.com/anjalig90/ai-workbench-data-intelligence/actions/runs/48916635626) passed. [Raw retrieval results](../public_demo/retrieval_results.csv) and [forecast and quality results](../public_demo/validation_results.json).

Six labeled paraphrases: TF-IDF top-1 2/6, recall@3 2/6, MRR 0.3333; embeddings top-1 5/6, recall@3 6/6, MRR 0.8889. Embeddings were slower and ranked the margin question third. Small synthetic benchmark, no generalization claim.

Rolling one-step MAE: previous day 4345.383; previous week 3912.008; trailing seven days 3186.5246 (26.7% below previous-day baseline). All five synthetic quality rules reported zero failures. No actual enterprise savings or fraud labels.

General CI previously failed during collection because FastAPI was missing. CI dependency installation corrected; confirm subsequent run before declaring all checks green.
