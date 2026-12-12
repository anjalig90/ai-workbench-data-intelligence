import time
import re
import pandas as pd
from analytics import execute_query

def evaluate_sql():
    df=pd.DataFrame({'region':['East','West','East'],'sales':[10,20,30]})
    cases=[('Total sales','SELECT SUM(sales) FROM uploaded_data',60),('Row count','SELECT COUNT(*) FROM uploaded_data',3),('East sales',"SELECT SUM(sales) FROM uploaded_data WHERE region='East'",40),('Average sales','SELECT AVG(sales) FROM uploaded_data',20)]
    rows=[]
    for name,sql,expected in cases:
        start=time.perf_counter()
        try:
            actual=execute_query(df,sql).iloc[0,0]
            passed=bool(actual==expected)
        except Exception as e:
            actual=str(e); passed=False
        rows.append(dict(test=name,expected=expected,actual=str(actual),passed=passed,elapsed_ms=round((time.perf_counter()-start)*1000,2)))
    return rows

def citation_check(answer,evidence):
    cited={int(n) for n in re.findall(r'\bpage\s+(\d+)',answer,re.I)}
    available={c['page'] for c in evidence}
    return {'cited_pages':sorted(cited),'unsupported_pages':sorted(cited-available),'has_citations':bool(cited)}
