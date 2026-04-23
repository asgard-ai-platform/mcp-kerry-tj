# Contributing

Thanks for helping improve the Kerry TJ MCP server.

## Setup

```bash
git clone https://github.com/asgard-ai-platform/mcp-kerry-tj.git
cd mcp-kerry-tj
uv sync
uv sync --extra dev
cp .env.example .env
# Add KERRY_TJ_USERNAME / KERRY_TJ_PASSWORD when testing authenticated calls
```

## Adding a tool

1. Add a function in `tools/` with `@mcp.tool()` and Pydantic `Field()` descriptions.
2. Use `json_request_with_result` from `connectors/rest_client.py` and URLs from `config/settings.py`.
3. Register the module from `mcp_server.py` with `import tools.your_module  # noqa: F401`.
4. Extend `tests/test_unit_tracing.py` or add a new `tests/test_*.py` with mocks.
5. Optionally add a live smoke step in `tests/test_all_tools.py`.

## Conventions

- English for code, docstrings, and tool descriptions
- Do not commit secrets; use `.env` locally (see `.env.example`)
- All MCP tools return a `dict`

## Tests

```bash
uv run python scripts/auth/test_connection.py
uv run python tests/test_all_tools.py
uv run --extra dev pytest
```

## Pull requests

1. Fork and create a branch
2. Run tests locally
3. Open a PR with a clear description of behavior and any API assumptions
