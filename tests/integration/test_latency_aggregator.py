from src.gateway_observability.metrics.latency_aggregator import LatencyAggregator

def test_calculate_gateway_latency():
    aggregator = LatencyAggregator()
    dist = aggregator.calculate_gateway_latency("llm-api-gateway")

    assert dist.service_name == "llm-api-gateway"
    assert dist.p50_latency_ms > 0
    assert dist.p99_latency_ms > dist.p50_latency_ms
