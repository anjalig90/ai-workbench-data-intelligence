import pytest
pytest.importorskip('duckdb')
pytest.importorskip('sqlglot')
from evaluation import evaluate_sql,citation_check

def test_benchmark():
    assert all(r['passed'] for r in evaluate_sql())

def test_citations():
    assert citation_check('Page 1 and Page 9',[{'page':1}])['unsupported_pages']==[9]
