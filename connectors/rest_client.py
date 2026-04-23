"""HTTP helpers for Kerry TJ JSON APIs (POST arrays, structured responses)."""

from __future__ import annotations

import json
import time
from typing import Any

import requests


class ServiceAPIError(Exception):
    """Raised when raise_on_http_error is True and the response is not successful."""

    def __init__(self, status_code: int, message: str, endpoint: str = ""):
        self.status_code = status_code
        self.message = message
        self.endpoint = endpoint
        super().__init__(f"[{status_code}] {endpoint}: {message}")


def _pick_response_headers(response: requests.Response) -> dict[str, str]:
    """Subset of response headers useful for auth debugging."""
    keys = ("WWW-Authenticate", "Content-Type", "Content-Length")
    return {k: response.headers[k] for k in keys if k in response.headers}


def json_request_with_result(
    method: str,
    url: str,
    *,
    headers: dict[str, str] | None = None,
    params: dict[str, Any] | None = None,
    json_body: dict[str, Any] | list[Any] | None = None,
    timeout: int = 60,
    retries: int = 3,
    raise_on_http_error: bool = False,
) -> dict[str, Any]:
    """Perform an HTTP request and return a structured dict (never raises on HTTP status).

    Args:
        method: HTTP verb (e.g. POST).
        url: Full URL.
        headers: Request headers.
        params: Query parameters.
        json_body: JSON serializable object (Kerry tracing uses a JSON array).
        timeout: Per-request timeout in seconds.
        retries: Retries for connection errors / timeouts only.
        raise_on_http_error: If True, raises ServiceAPIError on HTTP >= 400.

    Returns:
        Dict with status_code, ok, parsed json or body_text, and selected headers.
    """
    last_error: str | None = None
    for attempt in range(retries):
        try:
            response = requests.request(
                method=method.upper(),
                url=url,
                headers=headers,
                params=params,
                json=json_body,
                timeout=timeout,
            )
            break
        except (requests.exceptions.Timeout, requests.exceptions.ConnectionError) as e:
            last_error = str(e)
            if attempt < retries - 1:
                time.sleep(2**attempt)
            else:
                err: dict[str, Any] = {
                    "ok": False,
                    "status_code": 0,
                    "error": "request_failed",
                    "message": last_error or str(e),
                    "url": url,
                }
                if raise_on_http_error:
                    raise ServiceAPIError(0, last_error or str(e), endpoint=url) from e
                return err
    result: dict[str, Any] = {
        "ok": response.ok,
        "status_code": response.status_code,
        "url": url,
        "response_headers": _pick_response_headers(response),
    }

    text = response.text
    content_type = response.headers.get("Content-Type", "").lower()
    parsed: Any = None
    if "application/json" in content_type or text.strip().startswith(("{", "[")):
        try:
            parsed = response.json()
        except json.JSONDecodeError:
            parsed = None
    if parsed is not None:
        result["data"] = parsed
    else:
        result["body_text"] = text[:8000] if text else ""

    if raise_on_http_error and response.status_code >= 400:
        msg = result.get("body_text") or str(result.get("data")) or response.reason
        raise ServiceAPIError(
            status_code=response.status_code,
            message=msg[:500],
            endpoint=url,
        )

    return result
