#!/usr/bin/env python3
"""Exercise registered MCP tools (live API for tracing when network is available)."""

from __future__ import annotations

import asyncio
import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import tools.edi_tools  # noqa: F401
import tools.tracing_tools  # noqa: F401

from app import mcp

results: list[tuple[str, str]] = []


def record(status: str, name: str) -> None:
    results.append((status, name))


def main() -> None:
    tools_list = asyncio.run(mcp.list_tools())
    print(f"Registered tools: {len(tools_list)}")
    for tool in tools_list:
        desc = (tool.description or "")[:80]
        print(f"  - {tool.name}: {desc}")

    print(f"\n{'#' * 60}")
    print("RUNNING TOOL CALLS")
    print(f"{'#' * 60}")

    # --- trace_bln_list (live) ---
    print(f"\n{'=' * 60}")
    print("TEST: trace_bln_list (live Kerry tracing endpoint)")
    print(f"{'=' * 60}")
    try:
        result = tools.tracing_tools.trace_bln_list(blns=["0000000000"])
        sc = int(result.get("status_code") or 0)
        for key in ("ok", "status_code", "data", "body_text", "response_headers"):
            if key in result:
                preview = str(result[key])
                if len(preview) > 120:
                    preview = preview[:120] + "..."
                print(f"    {key}: {preview}")
        if sc in (200, 401):
            print("  PASS (reachable API; 401 acceptable without credentials)")
            record("PASS", "trace_bln_list")
        elif sc == 0:
            print("  FAIL (no HTTP response)")
            record("FAIL", "trace_bln_list")
        else:
            print(f"  PASS (HTTP {sc}; inspect output above)")
            record("PASS", "trace_bln_list")
    except Exception as e:
        print(f"  FAIL: {e}")
        traceback.print_exc()
        record("FAIL", "trace_bln_list")

    # --- create_shipment_v2 validation (local) ---
    print(f"\n{'=' * 60}")
    print("TEST: create_shipment_v2 empty list validation")
    print(f"{'=' * 60}")
    try:
        result = tools.edi_tools.create_shipment_v2(shipments=[])
        if result.get("ok") is False and result.get("error") == "validation_error":
            print("  PASS")
            record("PASS", "create_shipment_v2 validation")
        else:
            print(f"  FAIL: unexpected result {result}")
            record("FAIL", "create_shipment_v2 validation")
    except Exception as e:
        print(f"  FAIL: {e}")
        traceback.print_exc()
        record("FAIL", "create_shipment_v2 validation")

    print(f"\n{'#' * 60}")
    print("TEST SUMMARY")
    print(f"{'#' * 60}")

    passed = sum(1 for status, _ in results if status == "PASS")
    failed = sum(1 for status, _ in results if status == "FAIL")

    for status, name in results:
        icon = "+" if status == "PASS" else "X"
        print(f"  [{icon}] {name}")

    print(f"\nTotal: {len(results)} | Passed: {passed} | Failed: {failed}")

    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
