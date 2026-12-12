import pandas as pd
import pytest
pytest.importorskip('duckdb')
pytest.importorskip('sqlglot')
from analytics import execute_query

def test_sum():
    assert execute_query(pd.DataFrame({'sales':[10,20]}),'SELECT SUM(sales) AS total FROM uploaded_data').iloc[0,0]==30

@pytest.mark.parametrize('sql',["DROP TABLE uploaded_data","SELECT * FROM read_csv_auto('/etc/passwd')","SELECT * FROM uploaded_data; SELECT 1","SELECT * FROM information_schema.tables"])
def test_reject(sql):
    with pytest.raises(ValueError): execute_query(pd.DataFrame({'sales':[10]}),sql)
