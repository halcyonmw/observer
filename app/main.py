import random
import time
from fastapi import FastAPI, Response
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST

app = FastAPI()

REQUESTS = Counter('app_requests_total', 'Total requests')
ERRORS = Counter('app_errors_total', 'Total errors')
RANDOM_VALUE = Histogram('app_random_value', 'Random generated value')

@app.get("/metrics")
async def metrics():
    return Response(content=generate_latest(), media_type=CONTENT_TYPE_LATEST)

@app.get("/health")
async def health():
    REQUESTS.inc()
    return {"status": "ok"}

@app.get("/random")
async def random_endpoint():
    REQUESTS.inc()
    val = random.uniform(0, 100)
    RANDOM_VALUE.observe(val)
    if val > 90:
        ERRORS.inc()
    return {"random": val}

@app.get("/error")
async def error_endpoint():
    REQUESTS.inc()
    ERRORS.inc()
    raise Exception("Simulated error")
