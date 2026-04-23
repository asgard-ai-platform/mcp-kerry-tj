# mcp-kerry-tj

[MCP](https://modelcontextprotocol.io/) server for **Kerry TJ** logistics: **BLN tracing** (`BLNListTracing`) and optional **EDI** `V2/Shipment` submission over **HTTPS** with **HTTP Basic Auth** and **JSON** bodies.

[繁體中文說明](README.zh-TW.md)

## Features

- **`trace_bln_list`** — POST `[{"BLN": "..."}]` to `https://KerryTracingEDI.kerrytj.com/api/Tracing/BLNListTracing` and return parsed JSON or structured error details (status, `WWW-Authenticate`, body).
- **`create_shipment_v2`** — POST a JSON array of shipment objects to `https://api.kerrytj.com/EDIEntrance/V2/Shipment` (caller supplies Kerry-contracted fields).
- **stdio JSON-RPC** — standard MCP transport (`FastMCP`).
- **No secrets in git** — use `.env` locally (see `.env.example`).

## Quick start

```bash
uv sync
cp .env.example .env
# Set KERRY_TJ_USERNAME and KERRY_TJ_PASSWORD when you have them

# Live tracing check (401 without credentials is OK — proves reachability)
uv run python scripts/auth/test_connection.py

uv run --env-file .env python mcp_server.py
# or:
uv run mcp-kerry-tj
```

## Configuration

| Variable | Purpose |
|----------|---------|
| `KERRY_TJ_USERNAME` | Basic Auth username |
| `KERRY_TJ_PASSWORD` | Basic Auth password |
| `KERRY_TJ_TRACING_BASE_URL` | Override tracing host (default `https://KerryTracingEDI.kerrytj.com`) |
| `KERRY_TJ_EDI_BASE_URL` | Override EDI base (default `https://api.kerrytj.com/EDIEntrance`) |
| `KERRY_TJ_TEST_BLN` | BLN used by `scripts/auth/test_connection.py` (optional) |

## Project layout

```
mcp-kerry-tj/
├── app.py                      # FastMCP instance
├── mcp_server.py               # stdio entry + tool imports
├── config/settings.py          # Kerry base URLs and paths
├── auth/basic.py               # Basic Auth headers
├── connectors/rest_client.py   # json_request_with_result
├── tools/tracing_tools.py      # trace_bln_list
├── tools/edi_tools.py          # create_shipment_v2
├── scripts/auth/test_connection.py
└── tests/
```

## Testing

```bash
uv run python tests/test_all_tools.py
uv sync --extra dev && uv run pytest
```

## Claude / Cursor

See `.mcp.json` for a sample `mcpServers` entry using `uv run mcp-kerry-tj`.

## License

MIT — see [LICENSE](LICENSE).

## Asgard ecosystem

Part of the [Asgard AI Platform](https://github.com/asgard-ai-platform).
