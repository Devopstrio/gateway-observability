import os
from pydantic import BaseModel

class GatewayObservabilitySettings(BaseModel):
    app_name: str = "Enterprise API Gateway Observability & Telemetry Engine"
    environment: str = os.getenv("ENVIRONMENT", "production")
    port: int = int(os.getenv("PORT", "8080"))
    log_level: str = os.getenv("LOG_LEVEL", "INFO")
    prometheus_scrape_port: int = int(os.getenv("PROMETHEUS_PORT", "9090"))
    otel_endpoint: str = os.getenv("OTEL_EXPORTER_OTLP_ENDPOINT", "http://otel-collector:4318")
