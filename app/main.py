from fastapi import FastAPI
import os

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello from Local K8s!", "host": os.uname()[1]}

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/metrics") # Сюда будет приходить Prometheus
def metrics():
    return "custom_metric_requests_total 1"