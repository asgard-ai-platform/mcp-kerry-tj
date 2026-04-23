# MCP Server — Kerry TJ Logistics

## Overview

Production-oriented MCP server for **Kerry TJ** (Taiwan) logistics APIs: **shipment tracing** via `BLNListTracing` and optional **EDI** `V2/Shipment` submission. Uses **HTTPS + HTTP Basic Auth** and **JSON** bodies (including JSON arrays).

## Setup

```bash
uv sync
cp .env.example .env
# Set KERRY_TJ_USERNAME / KERRY_TJ_PASSWORD when you have credentials
```

## Run

```bash
uv run --env-file .env python mcp_server.py
# or installed console script:
uv run mcp-kerry-tj
```

## Test

```bash
# Live tracing endpoint (401 without valid credentials is expected and treated as success)
uv run python scripts/auth/test_connection.py

# Tool runner + mocked unit tests
uv run python tests/test_all_tools.py
uv run --extra dev pytest
```

## Architecture

```
stdio (JSON-RPC 2.0)
  → mcp_server.py
    → app.py (FastMCP "mcp-kerry-tj")
      → tools/tracing_tools.py, tools/edi_tools.py
        → connectors/rest_client.py (json_request_with_result)
          → auth/basic.py (Basic Auth headers)
            → config/settings.py (tracing + EDI base URLs)
```

### Endpoints (defaults)

| Purpose   | Base URL |
|-----------|----------|
| Tracing   | `https://KerryTracingEDI.kerrytj.com` → `POST /api/Tracing/BLNListTracing` |
| EDI       | `https://api.kerrytj.com/EDIEntrance` → `POST /V2/Shipment` |

Override with `KERRY_TJ_TRACING_BASE_URL` and `KERRY_TJ_EDI_BASE_URL` if Kerry provides alternates.

### Tools

- `trace_bln_list(blns)` — POST `[{"BLN": "..."}, ...]`; returns structured result (`data` or `body_text`, `response_headers` on 401).
- `create_shipment_v2(shipments)` — POST JSON array of shipment objects; caller must match Kerry’s contracted schema.

### Conventions

- English for code, docstrings, and tool descriptions
- Tools return `dict` (never raise on HTTP status; include `status_code` and payload)
- Use `connectors/rest_client.json_request_with_result` from tools — avoid raw `requests` in tools
