# MCP Kerry TJ

[![PyPI version](https://img.shields.io/pypi/v/mcp-kerry-tj)](https://pypi.org/project/mcp-kerry-tj/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-kerry-tj)](https://pypi.org/project/mcp-kerry-tj/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-kerry-tj)](https://github.com/asgard-ai-platform/mcp-kerry-tj/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-kerry-tj)](https://github.com/asgard-ai-platform/mcp-kerry-tj/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-kerry-tj)](https://github.com/asgard-ai-platform/mcp-kerry-tj/commits/main)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)

[繁體中文](README.zh-TW.md)

An MCP server for **Kerry TJ** logistics, exposing BLN tracing and EDI shipment submission over [Model Context Protocol (MCP)](https://modelcontextprotocol.io/).

## What This Does

- **Two MCP tools** — BLN tracing and `V2/Shipment` submission
- **stdio JSON-RPC 2.0** — standard MCP transport protocol
- **`@mcp.tool()` decorator** — Pydantic-typed tool registration
- **HTTP Basic Auth** — compatible with Kerry TJ's authenticated HTTPS endpoints
- **Live tracing reachability check** — `401 Unauthorized` is treated as a useful success signal when credentials are absent
- **Thin wrapper design** — tool payloads stay close to Kerry's documented JSON contracts

## Status

- **Vendor test credentials pending** — this MCP is still waiting for vendor-issued test credentials and has not yet been fully tested end-to-end.

## Quick Start

### Install

This package is not yet published on PyPI, so the commands below install directly from GitHub.

**Requirements**

- Python `3.10+`
- One of: [`uv`](https://github.com/astral-sh/uv) (recommended) or `pip`
- Kerry TJ credentials for authenticated tracing / EDI (`KERRY_TJ_USERNAME`, `KERRY_TJ_PASSWORD`)

#### Option 1 — `uvx` (no install, runs on demand)

```bash
uvx --from git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git mcp-kerry-tj
```

#### Option 2 — `pip` / `uv pip`

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git
# or
uv pip install git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git
```

After install, the `mcp-kerry-tj` console script is available.

#### Option 3 — From source

```bash
git clone https://github.com/asgard-ai-platform/mcp-kerry-tj.git
cd mcp-kerry-tj
uv sync
cp .env.example .env
uv run --env-file .env mcp-kerry-tj
```

The server speaks MCP over stdio. Add it to your client of choice:

### Use with Claude Code

Add to your project's `.mcp.json`:

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uv",
      "args": ["run", "mcp-kerry-tj"],
      "cwd": "${PWD}",
      "env": {
        "PYTHONPATH": "${PWD}",
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password",
        "KERRY_TJ_TRACING_BASE_URL": "https://KerryTracingEDI.kerrytj.com",
        "KERRY_TJ_EDI_BASE_URL": "https://api.kerrytj.com/EDIEntrance"
      }
    }
  }
}
```

### Use with Claude Desktop

`~/Library/Application Support/Claude/claude_desktop_config.json` (macOS)
or `%APPDATA%\Claude\claude_desktop_config.json` (Windows):

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git", "mcp-kerry-tj"],
      "env": {
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password",
        "KERRY_TJ_TRACING_BASE_URL": "https://KerryTracingEDI.kerrytj.com",
        "KERRY_TJ_EDI_BASE_URL": "https://api.kerrytj.com/EDIEntrance"
      }
    }
  }
}
```

### Use with Cursor

`~/.cursor/mcp.json`:

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git", "mcp-kerry-tj"],
      "env": {
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password"
      }
    }
  }
}
```

### Environment Variables

| Variable | Effect |
|---|---|
| `KERRY_TJ_USERNAME` | HTTP Basic Auth username used for tracing and EDI calls. |
| `KERRY_TJ_PASSWORD` | HTTP Basic Auth password used for tracing and EDI calls. |
| `KERRY_TJ_TRACING_BASE_URL` | Override the tracing API host. Defaults to `https://KerryTracingEDI.kerrytj.com`. |
| `KERRY_TJ_EDI_BASE_URL` | Override the EDI base URL. Defaults to `https://api.kerrytj.com/EDIEntrance`. |
| `KERRY_TJ_TEST_BLN` | BLN used by `scripts/auth/test_connection.py` when you want to probe a specific test number. |

MCP servers are launched by the MCP client (Claude Desktop, Claude Code, Cursor), not by your shell — exporting a variable in `~/.zshrc` or `~/.bashrc` **will not** reach the server. Set variables in the client config's `env` block:

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git", "mcp-kerry-tj"],
      "env": {
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password"
      }
    }
  }
}
```

Apply this to whichever client config you use (`claude_desktop_config.json`, `.mcp.json`, or `~/.cursor/mcp.json`). Restart the client after editing.

## Tools (2)

| Tool | Description |
|---|---|
| `trace_bln_list` | POST `[{"BLN": "..."}, ...]` to Kerry's `BLNListTracing` endpoint. Returns parsed JSON on success or structured HTTP error details (`status_code`, `body_text`, `response_headers`) on auth and other failures. |
| `create_shipment_v2` | POST a JSON array of shipment objects to Kerry's EDI `V2/Shipment` endpoint. The caller must provide a schema that matches the fields contracted with Kerry. |

## Example Tool Usage

> **You:** Can the Kerry tracing endpoint be reached from here?

**AI call:** `kerry-tj - trace_bln_list (MCP)(blns: ["0000000000"])`

```json
{
  "ok": false,
  "status_code": 401,
  "body_text": "Unauthorized",
  "response_headers": {
    "WWW-Authenticate": "Basic realm=..."
  }
}
```

**Result:** The endpoint is reachable. `401 Unauthorized` is expected when credentials are not configured and still confirms TLS, hostname, and path behavior.

> **You:** Trace multiple BLNs with valid credentials.

**AI call:** `kerry-tj - trace_bln_list (MCP)(blns: ["1234567890", "0987654321"])`

```json
{
  "ok": true,
  "status_code": 200,
  "data": [
    {
      "BLN": "1234567890",
      "Status": "DELIVERED"
    }
  ]
}
```

**Result:** When Basic Auth is correct, the tool returns Kerry's parsed JSON payload. The exact field names in `data` come from Kerry's live response.

> **You:** Submit a shipment to Kerry EDI.

**AI call:** `kerry-tj - create_shipment_v2 (MCP)(shipments: [{"ShipDate": "2026-05-04", "CustomerNo": "CUST001", "BLN": "1234567890", "Consignee": {"Name": "Alice"}}])`

```json
{
  "ok": true,
  "status_code": 200,
  "data": {
    "message": "accepted"
  }
}
```

**Result:** The shipment was submitted to `V2/Shipment`. In practice, the object shape must match the exact field contract Kerry assigned to your account.

> **You:** What happens if I call `create_shipment_v2` with no shipment objects?

**AI call:** `kerry-tj - create_shipment_v2 (MCP)(shipments: [])`

```json
{
  "ok": false,
  "error": "validation_error",
  "message": "At least one shipment object is required."
}
```

**Result:** The tool validates the obvious local error before making a network call.

## Project Structure

```text
mcp-kerry-tj/
├── app.py                      # FastMCP singleton
├── mcp_server.py               # Entry point (stdio transport)
├── config/settings.py          # Kerry base URLs and route helpers
├── auth/basic.py               # Basic Auth header builder
├── connectors/rest_client.py   # JSON HTTP helper returning structured results
├── tools/tracing_tools.py      # trace_bln_list
├── tools/edi_tools.py          # create_shipment_v2
├── scripts/auth/test_connection.py
└── tests/
    ├── test_unit_tracing.py
    └── test_all_tools.py
```

## Development

```bash
# Setup
uv sync
cp .env.example .env

# Connection check (401 without credentials is acceptable)
uv run --env-file .env python scripts/auth/test_connection.py

# Run server locally
uv run --env-file .env mcp-kerry-tj

# Tool smoke test + live tracing probe
uv run python tests/test_all_tools.py

# Unit tests
uv sync --extra dev
uv run pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md) for adding new tools.

## License

MIT License — see [LICENSE](LICENSE) for details.

## Kerry Integration Notes & Disclaimer

This project targets **Kerry TJ's authenticated logistics endpoints**. These APIs are tenant-specific and operationally contract-specific — **they are not public anonymous APIs**.

> **Please note:** `trace_bln_list` is relatively stable because the payload is just `[{"BLN": "..."}]`, but `create_shipment_v2` depends on the exact shipment schema Kerry assigned to your account. Treat the examples in this README as integration illustrations, not universal field definitions.

A `401 Unauthorized` response from the tracing endpoint is often still a good sign during bring-up: it proves the host, TLS, and route are reachable even before valid credentials are wired in.
