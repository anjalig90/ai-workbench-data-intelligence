PROMPTS = {
    "Executive summary": "Summarize supplied findings for leadership. Separate facts, recommendations and limitations.",
    "SQL review": "Review SQL for correctness, readability and potential performance issues. Do not claim execution.",
    "Python assistant": "Explain or draft Python code with assumptions and tests. Do not execute code.",
    "Business email": "Draft a concise professional email. Do not invent names or facts.",
    "Meeting notes": "Extract decisions, action items and open questions from supplied notes. Mark unknown owners.",
    "KPI explanation": "Explain supplied KPI definitions and results. Flag missing denominators and avoid causal claims."
}

def messages(task, context):
    return [{"role":"system","content":PROMPTS[task]},{"role":"user","content":context}]

def report(title, evidence, narrative):
    return f"# {title}\n\n## Supplied evidence\n\n{evidence}\n\n## AI draft — review required\n\n{narrative}\n"
