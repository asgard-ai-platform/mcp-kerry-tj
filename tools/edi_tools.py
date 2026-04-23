"""MCP tools for Kerry TJ EDI entrance (shipment submission)."""

from __future__ import annotations

from typing import Any

from pydantic import Field

from app import mcp
from config.settings import get_edi_url, get_headers
from connectors.rest_client import json_request_with_result


@mcp.tool()
def create_shipment_v2(
    shipments: list[dict[str, Any]] = Field(
        description=(
            "JSON array of shipment objects for V2/Shipment (ShipDate, Shipper, CustomerNo, BLN, "
            "Consignee, etc.). Structure must match Kerry's contract for your account."
        ),
    ),
) -> dict:
    """Submit shipment(s) to Kerry EDI `V2/Shipment` using a JSON array body and Basic Auth.

    This is a thin wrapper: you supply the exact objects Kerry expects. On failure, the response
    status and body are returned for debugging.
    """
    if not shipments:
        return {
            "ok": False,
            "error": "validation_error",
            "message": "At least one shipment object is required.",
        }

    url = get_edi_url("shipment_v2")
    return json_request_with_result(
        "POST",
        url,
        headers=get_headers(),
        json_body=shipments,
        timeout=120,
    )
