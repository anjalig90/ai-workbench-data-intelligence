# Optional ChromaDB retrieval

Install `pip install -r requirements-vector.txt`. Select ChromaDB in Document Intelligence. Each retrieval uses a temporary isolated collection that is deleted afterward. This intentionally avoids persistent storage of uploaded documents. The default NumPy retrieval remains available. Similarity scores are not calibrated confidence. ChromaDB execution and compatibility require testing.
