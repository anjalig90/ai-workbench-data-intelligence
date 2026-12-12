from fastapi.testclient import TestClient
from service import app
client=TestClient(app)
def test_metrics():
    assert client.get("/metrics").json()["transactions"]==12000
def test_search():
    assert client.get("/search",params={"q":"refund unused products"}).json()["results"][0]["title"]=="Returns policy"
def test_bounds():
    assert client.get("/search",params={"q":"x"*301}).status_code==422
def test_unsupported():
    assert client.get("/analytics",params={"q":"zzzz"}).json()["sql"] is None
def test_quality():
    assert client.get("/quality").status_code==200
