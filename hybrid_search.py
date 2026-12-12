import re
import numpy as np
from rag import retrieve

def hybrid_retrieve(question,chunks,embedder,k=4):
    if not chunks: return []
    semantic=retrieve(question,chunks,embedder,k=len(chunks))
    terms=set(re.findall(r"\w+",question.lower()))
    def lexical(c):
        words=set(re.findall(r"\w+",c["text"].lower()))
        return len(terms & words)/max(1,len(terms))
    ranked=sorted(semantic,key=lexical,reverse=True)
    ranks={(c["page"],c["text"]):i+1 for i,c in enumerate(ranked)}
    results=[]
    for i,c in enumerate(semantic):
        score=1/(60+i+1)+1/(60+ranks[(c["page"],c["text"])])
        results.append(dict(c,hybrid_score=score))
    return sorted(results,key=lambda c:c["hybrid_score"],reverse=True)[:k]
