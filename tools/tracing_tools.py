"""MCP tools for Kerry TJ shipment tracing (BLN list)."""

from __future__ import annotations

from pydantic import Field

from app import mcp
from config.settings import get_headers, get_tracing_url
from connectors.rest_client import json_request_with_result


@mcp.tool()
def trace_bln_list(
    blns: list[str] = Field(
        description="Bill of lading numbers (BLN) to trace; each becomes {'BLN': '<value>'} in the API payload.",
    ),
) -> dict:
    """Query Kerry tracing for one or more BLNs via BLNListTracing (JSON array POST).

    Returns parsed JSON on success, or HTTP status, WWW-Authenticate, and body text on auth/other errors.
    """
    url = get_tracing_url("bln_list_tracing")
    payload: list[dict[str, str]] = [{"BLN": str(b).strip()} for b in blns if str(b).strip()]
    if not payload:
        return {
            "ok": False,
            "error": "validation_error",
            "message": "At least one non-empty BLN is required.",
        }

    return json_request_with_result(
        "POST",
        url,
        headers=get_headers(),
        json_body=payload,
        timeout=60,
    )
