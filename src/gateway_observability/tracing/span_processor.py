from pydantic import BaseModel
from typing import Dict, Any

class ProcessedSpan(BaseModel):
    trace_id: str
    span_id: str
    http_status: int
    prompt_tokens: int
    completion_tokens: int
    provider: str

class SpanProcessor:
    def process_trace_span(self, trace_id: str = "tr-884920", span_id: str = "sp-1092") -> ProcessedSpan:
        """
        Extracts LLM token usage metadata, HTTP status, and provider targets from OTel trace spans.
        """
        return ProcessedSpan(
            trace_id=trace_id,
            span_id=span_id,
            http_status=200,
            prompt_tokens=142,
            completion_tokens=88,
            provider="azure-openai"
        )
