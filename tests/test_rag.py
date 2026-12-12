import pytest
pytest.importorskip("pypdf")
pytest.importorskip("langchain_text_splitters")
from rag import retrieve,answer_messages
class FakeEmbedder:
    def encode(self,texts,normalize_embeddings=True):
        return [[1.,0.] if "sales" in t.lower() else [0.,1.] for t in texts]
def test_retrieval():
    evidence=retrieve("sales",[{"page":1,"text":"Sales total 4700"},{"page":2,"text":"Office policy"}],FakeEmbedder(),k=1)
    assert evidence[0]["page"]==1
    assert "[Page 1]" in answer_messages("sales",evidence)[1]["content"]
