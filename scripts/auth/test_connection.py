#!/usr/bin/env python3
"""Verify Kerry TJ tracing API reachability and credential behavior.

POSTs the documented JSON array payload to BLNListTracing. Without valid Basic Auth this
typically returns 401 with WWW-Authenticate — that still proves TLS + endpoint behavior.

Usage:
    uv run python scripts/auth/test_connection.py
    uv run --env-file .env python scripts/auth/test_connection.py
"""

from __future__ import annotations

import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from config.settings import get_headers, get_tracing_url  # noqa: E402
from auth import basic as basic_auth  # noqa: E402
from connectors.rest_client import json_request_with_result  # noqa: E402


def main() -> None:
    print("=" * 60)
    print("Kerry TJ — Tracing API connection check")
    print("=" * 60)

    user_set = bool(os.environ.get(basic_auth.ENV_USERNAME))
    pass_set = bool(os.environ.get(basic_auth.ENV_PASSWORD))
    print("\nEnvironment:")
    print(f"  {basic_auth.ENV_USERNAME}: {'set' if user_set else '(not set — request will be unauthenticated)'}")
    print(f"  {basic_auth.ENV_PASSWORD}: {'set' if pass_set else '(not set — request will be unauthenticated)'}")

    url = get_tracing_url("bln_list_tracing")
    payload = [{"BLN": os.environ.get("KERRY_TJ_TEST_BLN", "0000000000")}]

    print(f"\nPOST {url}")
    print(f"Payload: {json.dumps(payload)}")

    result = json_request_with_result(
        "POST",
        url,
        headers=get_headers(),
        json_body=payload,
        timeout=30,
    )

    print("\n--- Response (structured) ---")
    print(json.dumps(result, indent=2, ensure_ascii=False))

    status = int(result.get("status_code") or 0)
    if status == 0:
        print("\nFAIL: No HTTP response (network error).")
        sys.exit(1)

    if status == 200 and result.get("ok"):
        print("\nOK: Authenticated request succeeded.")
        sys.exit(0)

    if status == 401:
        print("\nOK: Endpoint reachable; 401 Unauthorized (expected without valid credentials).")
        sys.exit(0)

    print(f"\nWARN: Unexpected HTTP status {status}; inspect body above.")
    sys.exit(0)


if __name__ == "__main__":
    main()
