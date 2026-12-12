# Evaluation protocol

The SQL benchmark uses a synthetic three-row dataset with four known answers. Citation checks detect page numbers outside retrieved evidence, not hallucinations within a valid page. For actual model evaluation, record model version, prompt, expected answer, retrieved pages, generated answer, manual factual correctness, abstention and latency. Do not report model accuracy until real inference has been tested. ChromaDB persistence remains optional; in-memory retrieval avoids retaining uploaded documents by default.
