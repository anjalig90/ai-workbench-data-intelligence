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

demo=gr.ChatInterface(respond,title="AI Workbench",description="Live small language model on CPU. Responses may be slow or inaccurate. Do not submit sensitive information.",examples=["Explain SQL joins with an example.","What is retrieval augmented generation?","Explain a business KPI."])
if __name__=="__main__":
    demo.queue(max_size=8,default_concurrency_limit=1).launch()
