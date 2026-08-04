# Capacity Planning & Sizing Guide

## Resource Sizing Matrix

| Daily Telemetry Volume | CPU Request / Limit | Memory Request / Limit | Replicas | Redis Buffer Instance |
| ---------------------- | ------------------- | ---------------------- | -------- | --------------------- |
| 1M spans/day           | 250m / 500m         | 512Mi / 1024Mi         | 2        | cache.t4g.micro       |
| 10M spans/day          | 500m / 1000m        | 1024Mi / 2048Mi        | 5        | cache.m6g.large        |
| 100M spans/day         | 1000m / 2000m       | 2048Mi / 4096Mi        | 15       | cache.m6g.xlarge      |
