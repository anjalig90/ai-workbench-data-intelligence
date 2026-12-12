def retrieve_chroma(question,chunks,embedder,k=4):
    """Temporary, isolated vector collection; no document persistence."""
    if not chunks: return []
    import chromadb
    from uuid import uuid4
    client=chromadb.EphemeralClient()
    name="document-"+uuid4().hex
    collection=client.create_collection(name,metadata={"hnsw:space":"cosine"},embedding_function=None)
    try:
        vectors=embedder.encode([c["text"] for c in chunks],normalize_embeddings=True)
        collection.add(ids=[str(i) for i in range(len(chunks))],embeddings=[list(map(float,v)) for v in vectors],documents=[c["text"] for c in chunks],metadatas=[{"page":c["page"]} for c in chunks])
        query=embedder.encode([question],normalize_embeddings=True)
        result=collection.query(query_embeddings=[list(map(float,query[0]))],n_results=min(k,len(chunks)),include=["documents","metadatas","distances"])
        return [{"text":t,"page":m["page"],"score":1-float(d)} for t,m,d in zip(result["documents"][0],result["metadatas"][0],result["distances"][0])]
    finally:
        client.delete_collection(name)
