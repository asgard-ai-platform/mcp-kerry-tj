"""Kerry TJ API base URLs, paths, and request headers."""

import os

from auth.basic import get_auth_headers

# -----------------------------------------------------------------------------
# Base URLs (override via environment for staging / future endpoints)
# -----------------------------------------------------------------------------
TRACING_BASE_URL = os.environ.get(
    "KERRY_TJ_TRACING_BASE_URL",
    "https://KerryTracingEDI.kerrytj.com",
)

EDI_BASE_URL = os.environ.get(
    "KERRY_TJ_EDI_BASE_URL",
    "https://api.kerrytj.com/EDIEntrance",
)

# -----------------------------------------------------------------------------
# Endpoint paths (relative to each base)
# -----------------------------------------------------------------------------
TRACING_ENDPOINTS = {
    "bln_list_tracing": "/api/Tracing/BLNListTracing",
}

EDI_ENDPOINTS = {
    "shipment_v2": "/V2/Shipment",
}


def get_tracing_url(endpoint_key: str) -> str:
    """Build full tracing API URL."""
    path = TRACING_ENDPOINTS[endpoint_key]
    return f"{TRACING_BASE_URL.rstrip('/')}{path}"


def get_edi_url(endpoint_key: str) -> str:
    """Build full EDI entrance API URL."""
    path = EDI_ENDPOINTS[endpoint_key]
    return f"{EDI_BASE_URL.rstrip('/')}{path}"


def get_headers() -> dict:
    """Headers for Kerry JSON APIs including Basic Auth when configured."""
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    headers.update(get_auth_headers())
    return headers
