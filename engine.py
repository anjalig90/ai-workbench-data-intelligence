import json
from urllib.request import Request, urlopen

def chat(messages, model='qwen2.5:1.5b'):
    payload=json.dumps({'model':model,'messages':messages,'stream':False}).encode()
    req=Request('http://127.0.0.1:11434/api/chat',data=payload,headers={'Content-Type':'application/json'})
    with urlopen(req,timeout=120) as response:
        return json.load(response)['message']['content']

def profile(df):
    return {'rows':len(df),'columns':len(df.columns),'duplicate_rows':int(df.duplicated().sum()),'missing_cells':int(df.isna().sum().sum())}
