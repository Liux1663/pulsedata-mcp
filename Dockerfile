FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml README.md LICENSE ./
COPY pulsedata/ ./pulsedata/

RUN pip install --no-cache-dir . \
    && useradd --create-home --shell /bin/bash mcpuser

USER mcpuser

ENTRYPOINT ["pulsedata-mcp"]
