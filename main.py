import time
from fastapi import Request
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import os
import uvicorn
from fastapi import FastAPI, Response

app = FastAPI()
REQUEST_COUNT = Counter(
    "http_requests_total",
    "Total HTTP requests",
    ["method", "route", "code"]
)

REQUEST_DURATION = Histogram(
    "http_request_duration_seconds",
    "HTTP request duration in seconds",
    ["method", "route"]
)


@app.middleware("http")
async def collect_metrics(request: Request, call_next):
    start_time = time.perf_counter()

    response = await call_next(request)

    duration = time.perf_counter() - start_time

    route = request.scope.get("route")
    route_name = route.path if route else "unmatched"

    REQUEST_COUNT.labels(
        method=request.method,
        route=route_name,
        code=str(response.status_code)
    ).inc()

    REQUEST_DURATION.labels(
        method=request.method,
        route=route_name
    ).observe(duration)

    return response


@app.get("/metrics")
def metrics():
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

# Read configuration from environment variables
EXCHANGE_RATE = float(os.environ.get("EXCHANGE_RATE", "500.0"))
API_KEY = os.environ.get("API_KEY", "")


@app.get("/")
def read_root():
    return {"message": "Welcome to Currency Converter API. Use /convert?amount=10"}


@app.get("/healthz")
def health_check():
    return Response(content="ok", media_type="text/plain")


@app.get("/convert")
def convert_currency(amount: float = 1.0):
    result = amount * EXCHANGE_RATE
    return {
        "source": "USD",
        "target": "KZT",
        "amount": amount,
        "result": result
    }


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
