"""Deterministic, zero-API enterprise analytics and retrieval."""
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

def business_data():
    rng=np.random.default_rng(42)
    n=12000
    dates=pd.date_range("2024-01-01",periods=730)
    df=pd.DataFrame({"date":rng.choice(dates,n),"region":rng.choice(["North","South","East","West"],n),"category":rng.choice(["Technology","Office","Furniture"],n),"units":rng.integers(1,12,n),"unit_price":rng.uniform(10,200,n).round(2)})
    df["revenue"]=(df.units*df.unit_price).round(2)
    df["cost"]=(df.revenue*rng.uniform(.45,.85,n)).round(2)
    df["margin"]=df.revenue-df.cost
    return df

DOCUMENTS=[
("Returns policy","Customers may return unused products within 30 days of delivery. Refunds require proof of purchase."),
("Shipping policy","Standard shipping takes three to five business days. Expedited shipping takes one to two business days."),
("Revenue definition","Revenue equals units sold multiplied by unit price before returns and taxes."),
("Margin definition","Gross margin equals revenue minus direct product cost. Margin percentage divides gross margin by revenue."),
("Data quality policy","Validate missing values, duplicate records, nonnegative quantities and valid transaction dates."),
("Privacy policy","Do not upload personal customer information. Use aggregated or synthetic data for demonstrations."),
("Forecasting policy","Evaluate forecasts on chronological holdout periods using mean absolute error. Avoid future data leakage."),
("Inventory policy","Reorder when available stock falls below expected lead-time demand plus safety stock.")]
def search(query,k=3):
    if not query.strip(): return []
    corpus=[t+" "+d for t,d in DOCUMENTS]
    model=TfidfVectorizer(ngram_range=(1,2),stop_words="english")
    matrix=model.fit_transform(corpus)
    scores=cosine_similarity(model.transform([query]),matrix)[0]
    return [(DOCUMENTS[i][0],DOCUMENTS[i][1],float(scores[i])) for i in np.argsort(scores)[::-1][:k] if scores[i]>0]
def benchmark():
    cases=[("refund unused products","Returns policy"),("expedited shipping","Shipping policy"),("gross margin direct cost","Margin definition"),("duplicate records missing values","Data quality policy"),("chronological holdout forecast","Forecasting policy")]
    return pd.DataFrame([{"question":q,"expected":e,"retrieved":(hits[0][0] if hits else "No match"),"correct":bool(hits and hits[0][0]==e)} for q,e in cases for hits in [search(q)]])
