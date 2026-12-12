"""Local sequential benchmark; not a network or concurrent load test."""
import json
import time
import platform
from pathlib import Path
import numpy as np
from fastapi.testclient import TestClient
from service import app
from intelligence import business_data
from decision import forecast, query_business
from semantic import compare
from sentence_transformers import SentenceTransformer

def measure(fn, n=30):
    fn()
    times=[]
    for _ in range(n):
        start=time.perf_counter()
        fn()
        times.append((time.perf_counter()-start)*1000)
    return {"samples":n,"mean_ms":float(np.mean(times)),"p50_ms":float(np.percentile(times,50)),"p95_ms":float(np.percentile(times,95)),"sequential_ops_per_second":1000/float(np.mean(times))}

def main():
    d=business_data()
    client=TestClient(app)
    def request(path,params=None):
        response=client.get(path,params=params)
        response.raise_for_status()
        return response.json()
    model=SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")
    retrieval=compare(model)
    forecasts,mae=forecast(d)
    actual=forecasts.actual
    errors=forecasts.drop(columns="actual").sub(actual,axis=0)
    report={"environment":{"python":platform.python_version(),"platform":platform.platform(),"processor":platform.processor()},"scope":"Warm sequential in-process CPU benchmark; no network or concurrent traffic","retrieval":retrieval.groupby("method")[["top1","recall_at_3","reciprocal_rank","latency_ms"]].mean().to_dict("index"),"forecast":{"mae":mae.to_dict(),"rmse":(errors.pow(2).mean()**.5).to_dict(),"mape_percent":errors.loc[actual!=0].div(actual[actual!=0],axis=0).abs().mean().mul(100).to_dict()},"api":{path:measure(lambda:request(path,params)) for path,params in [("/health",None),("/metrics",None),("/quality",None),("/search",{"q":"returns policy"}),("/analytics",{"q":"total revenue sales"})]},"sql_end_to_end":measure(lambda:query_business("total revenue sales",d))}
    Path(__file__).with_name("performance_results.json").write_text(json.dumps(report,indent=2,allow_nan=False))
    print(json.dumps(report,indent=2,allow_nan=False))

if __name__=="__main__":
    main()
