import pandas as pd
import numpy as np
import sqlite3
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.ensemble import IsolationForest

QUERIES={
"total revenue sales":"SELECT SUM(revenue) AS revenue FROM transactions",
"gross margin profit contribution":"SELECT SUM(margin) AS gross_margin FROM transactions",
"sales revenue by region":"SELECT region, SUM(revenue) AS revenue FROM transactions GROUP BY region",
"sales revenue by category":"SELECT category, SUM(revenue) AS revenue FROM transactions GROUP BY category",
"number of transactions count":"SELECT COUNT(*) AS transactions FROM transactions"}
def query_business(question,df):
    labels=list(QUERIES)
    model=TfidfVectorizer(ngram_range=(1,2))
    matrix=model.fit_transform(labels)
    scores=cosine_similarity(model.transform([question]),matrix)[0]
    i=int(scores.argmax())
    if scores[i]<.25: return None,None,float(scores[i])
    sql=QUERIES[labels[i]]
    with sqlite3.connect(":memory:") as conn:
        df.to_sql("transactions",conn,index=False)
        result=pd.read_sql_query(sql,conn)
    return sql,result,float(scores[i])

def forecast(df):
    daily=df.groupby("date").revenue.sum().sort_index().asfreq("D",fill_value=0)
    actual=daily.iloc[-30:]
    naive=daily.shift(1).reindex(actual.index)
    weekly=daily.shift(7).reindex(actual.index)
    rolling=daily.shift(1).rolling(7).mean().reindex(actual.index)
    results=pd.DataFrame({"actual":actual,"naive":naive,"weekly":weekly,"rolling7":rolling})
    errors=results.drop(columns="actual").sub(actual,axis=0).abs().mean()
    return results,errors

def anomalies(df):
    features=df[["units","unit_price","revenue","margin"]]
    model=IsolationForest(n_estimators=100,contamination=.02,random_state=42,n_jobs=1)
    out=df.copy()
    out["anomaly_score"]=-model.fit(features).score_samples(features)
    return out.sort_values("anomaly_score",ascending=False).head(50)

def quality(df):
    return {"missing cells":int(df.isna().sum().sum()),"duplicate rows":int(df.duplicated().sum()),"nonpositive units":int((df.units<=0).sum()),"negative revenue":int((df.revenue<0).sum()),"margin reconciliation failures":int((~np.isclose(df.revenue-df.cost,df.margin)).sum())}
