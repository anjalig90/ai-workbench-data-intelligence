from fastapi import FastAPI, Query
from intelligence import business_data, search
from decision import query_business, quality
app=FastAPI(title="AI Workbench Decision API",version="1.0")
@app.get("/health")
def health(): return {"status":"ok"}
@app.get("/metrics")
def metrics():
    d=business_data()
    return {"transactions":len(d),"revenue":float(d.revenue.sum()),"margin":float(d.margin.sum()),"synthetic":True}
@app.get("/search")
def retrieve(q:str=Query(min_length=1,max_length=300)):
    return {"results":[{"title":t,"evidence":b,"similarity":s} for t,b,s in search(q)]}
@app.get("/analytics")
def analytics(q:str=Query(min_length=1,max_length=300)):
    sql,result,score=query_business(q,business_data())
    return {"sql":sql,"rows":result.to_dict("records") if result is not None else [],"similarity":score}
@app.get("/quality")
def checks(): return quality(business_data())
