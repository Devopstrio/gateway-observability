from fastapi import FastAPI
from .api.routes import router

app = FastAPI(
    title="gateway-observability",
    description="Enterprise API Gateway Telemetry Collector, Tracing Aggregator & Metric Analytics Platform",
    version="1.0.0"
)

app.include_router(router)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("src.gateway_observability.main:app", host="0.0.0.0", port=8080, reload=True)
