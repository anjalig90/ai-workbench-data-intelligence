FROM python:3.11-slim
WORKDIR /app
COPY public_demo/requirements.txt /tmp/requirements.txt
RUN pip install --no-cache-dir -r /tmp/requirements.txt
COPY public_demo /app/public_demo
COPY samples /app/samples
EXPOSE 8501
CMD ["streamlit","run","public_demo/app.py","--server.address=0.0.0.0"]
