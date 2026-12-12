import time
import numpy as np
import pandas as pd
from intelligence import DOCUMENTS,search

def semantic_search(question,model,k=3):
    if not question.strip(): return []
    texts=[t+" "+d for t,d in DOCUMENTS]
    vectors=model.encode(texts,normalize_embeddings=True)
    q=model.encode([question],normalize_embeddings=True)[0]
    scores=vectors@q
    return [(DOCUMENTS[i][0],DOCUMENTS[i][1],float(scores[i])) for i in np.argsort(scores)[::-1][:k]]

CASES=[
("Can I get my money back after sending an item back?","Returns policy"),
("How quickly can my package arrive?","Shipping policy"),
("How much money remains after product expenses?","Margin definition"),
("How do we check for repeated transactions?","Data quality policy"),
("How should we measure predictions on unseen dates?","Forecasting policy"),
("When should we replenish stock?","Inventory policy")]
def compare(model):
    rows=[]
    for q,expected in CASES:
        for name,fn in [("TF-IDF",search),("Embeddings",lambda x:semantic_search(x,model))]:
            start=time.perf_counter()
            hits=fn(q)
            rank=next((i+1 for i,h in enumerate(hits) if h[0]==expected),0)
            rows.append(dict(question=q,expected=expected,method=name,top1=int(rank==1),recall_at_3=int(rank>0),reciprocal_rank=1/rank if rank else 0,latency_ms=(time.perf_counter()-start)*1000))
    return pd.DataFrame(rows)
