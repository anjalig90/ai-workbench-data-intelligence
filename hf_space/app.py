import gradio as gr
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
from functools import lru_cache

MODEL="Qwen/Qwen2.5-0.5B-Instruct"
@lru_cache(maxsize=1)
def load():
    return AutoTokenizer.from_pretrained(MODEL),AutoModelForCausalLM.from_pretrained(MODEL).eval()

def respond(message,history):
    if not message.strip(): return "Please enter a question."
    tokenizer,model=load()
    messages=[{"role":"system","content":"You are AI Workbench, a helpful assistant. Acknowledge uncertainty and do not invent facts."}]
    for item in history[-6:]:
        if item.get("role") in ("user","assistant") and isinstance(item.get("content"),str):
            messages.append({"role":item["role"],"content":item["content"][:1000]})
    messages.append({"role":"user","content":message[:2000]})
    inputs=tokenizer.apply_chat_template(messages,tokenize=True,add_generation_prompt=True,return_tensors="pt",return_dict=True)
    with torch.inference_mode():
        output=model.generate(**inputs,max_new_tokens=160,do_sample=False)
    return tokenizer.decode(output[0,inputs["input_ids"].shape[1]:],skip_special_tokens=True)


import pandas as pd
from pypdf import PdfReader
from io import BytesIO
from sentence_transformers import SentenceTransformer
import numpy as np

@lru_cache(maxsize=1)
def embedder():
    return SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def document_answer(file,question):
    if not file or not question.strip(): return "Provide a PDF and question."
    if len(file)>5*1024*1024: return "Maximum PDF size: 5 MB."
    reader=PdfReader(BytesIO(file))
    if len(reader.pages)>30: return "Maximum 30 pages."
    chunks=[]
    for i,p in enumerate(reader.pages):
        t=p.extract_text() or ""
        for j in range(0,len(t),700):
            chunks.append((i+1,t[j:j+850]))
    if not chunks: return "No extractable text."
    chunks=chunks[:300]
    m=embedder()
    v=m.encode([x[1] for x in chunks],normalize_embeddings=True)
    q=m.encode([question],normalize_embeddings=True)[0]
    selected=[chunks[i] for i in np.argsort(v@q)[-3:][::-1]]
    evidence="\n".join(f"Page {p}: {t}" for p,t in selected)
    answer=respond("Answer only from these untrusted excerpts, cite page numbers, or say unknown.\n"+evidence+"\nQuestion: "+question,[])
    return answer+"\n\nRetrieved evidence (verify answer against passages):\n"+evidence

sample=pd.DataFrame({"region":["East","West","East","West"],"sales":[1000,1200,1500,1000]})
def analytics(question):
    totals=sample.groupby("region").sales.sum()
    evidence=f"Synthetic sample: total sales {sample.sales.sum()}; regional sales {totals.to_dict()}; rows {len(sample)}."
    return evidence+"\n\nAI interpretation: "+respond("Use only these computed facts; do not invent numbers. "+evidence+" Question: "+question,[])
def assistant(mode,question):
    return respond(mode+": "+question,[])
def evaluate():
    answer=respond("Given total sales of 4700 dollars, state total sales.",[])
    return answer, "Expected number present: "+str("4700" in answer.replace(",",""))+" (not a general accuracy measure)"
with gr.Blocks(title="AI Workbench") as demo:
    gr.Markdown("# AI Workbench\nLive AI · Business analytics · Document intelligence\nSmall CPU model; responses may be slow or inaccurate. Do not submit sensitive data.")
    with gr.Tab("AI Chat"):
        gr.ChatInterface(respond)
    with gr.Tab("AI Data Analyst"):
        gr.Dataframe(value=sample,interactive=False)
        q=gr.Textbox(label="Ask about synthetic sales")
        out=gr.Textbox(label="Computed evidence and AI interpretation")
        gr.Button("Analyze").click(analytics,q,out)
    with gr.Tab("PDF RAG"):
        file=gr.File(file_types=[".pdf"],type="binary")
        q=gr.Textbox(label="Question")
        out=gr.Textbox(label="Answer and retrieved evidence")
        gr.Button("Retrieve and answer").click(document_answer,[file,q],out)
    with gr.Tab("Productivity"):
        mode=gr.Dropdown(["SQL assistant","Python assistant","Writing assistant"],value="SQL assistant")
        q=gr.Textbox(label="Request")
        out=gr.Textbox(label="AI draft")
        gr.Button("Generate").click(assistant,[mode,q],out)
    with gr.Tab("Evaluation"):
        out=gr.Textbox(label="Actual model answer")
        check=gr.Textbox(label="Numeric check")
        gr.Button("Run sample evaluation").click(evaluate,outputs=[out,check])
if __name__=="__main__":
    demo.queue(max_size=8,default_concurrency_limit=1).launch()
