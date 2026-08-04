# Getting Started Guide: gateway-observability

Welcome to **gateway-observability**. This guide provides step-by-step instructions for installation, Python setup, and running test suites.

## Prerequisites

- Python `>= 3.11.0`
- OpenTofu `>= 1.6.0` or Terraform `>= 1.6.0`
- Kubernetes `kubectl` CLI

## Local Installation

```bash
# Clone the repository
git clone https://github.com/Devopstrio/gateway-observability.git
cd gateway-observability

# Install package locally
pip install -e .[dev]

# Run automated test suite
pytest -v tests/
```
