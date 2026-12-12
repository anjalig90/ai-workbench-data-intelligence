import pandas as pd
from engine import profile, chat
from unittest.mock import patch, MagicMock

def test_profile():
    assert profile(pd.DataFrame({'a':[1,1,None]}))=={'rows':3,'columns':1,'duplicate_rows':1,'missing_cells':1}

def test_chat_contract():
    response=MagicMock()
    response.__enter__.return_value.read.return_value=b'{"message":{"content":"hello"}}'
    with patch('engine.urlopen',return_value=response) as request:
        assert chat([{'role':'user','content':'hi'}])=='hello'
        assert request.call_args.args[0].full_url=='http://127.0.0.1:11434/api/chat'
