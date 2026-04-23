"""Unit tests with mocked HTTP (no credentials required)."""

from __future__ import annotations

import unittest
from unittest.mock import MagicMock, patch

import requests
import tools.tracing_tools as tracing_tools
from connectors import rest_client


class TestTracingTool(unittest.TestCase):
    @patch("connectors.rest_client.requests.request", autospec=True)
    def test_trace_bln_list_success_json(self, mock_request: MagicMock) -> None:
        mock_resp = MagicMock()
        mock_resp.ok = True
        mock_resp.status_code = 200
        mock_resp.text = "[]"
        mock_resp.headers = {"Content-Type": "application/json"}
        mock_resp.json.return_value = []
        mock_request.return_value = mock_resp

        out = tracing_tools.trace_bln_list(blns=["12345"])
        self.assertTrue(out["ok"])
        self.assertEqual(out["status_code"], 200)
        self.assertEqual(out["data"], [])

        args, kwargs = mock_request.call_args
        self.assertEqual(kwargs["method"], "POST")
        self.assertEqual(kwargs["json"], [{"BLN": "12345"}])

    @patch("connectors.rest_client.requests.request", autospec=True)
    def test_trace_bln_list_unauthorized(self, mock_request: MagicMock) -> None:
        mock_resp = MagicMock()
        mock_resp.ok = False
        mock_resp.status_code = 401
        mock_resp.text = ""
        mock_resp.reason = "Unauthorized"
        mock_resp.headers = {"WWW-Authenticate": 'Basic realm="localhost"'}
        mock_request.return_value = mock_resp

        out = tracing_tools.trace_bln_list(blns=["1"])
        self.assertFalse(out["ok"])
        self.assertEqual(out["status_code"], 401)
        self.assertIn("WWW-Authenticate", out.get("response_headers", {}))

    def test_trace_bln_list_empty_blns(self) -> None:
        out = tracing_tools.trace_bln_list(blns=[])
        self.assertFalse(out["ok"])
        self.assertEqual(out.get("error"), "validation_error")


class TestJsonRequestRetries(unittest.TestCase):
    @patch("connectors.rest_client.requests.request", autospec=True)
    def test_connection_error_then_success(self, mock_request: MagicMock) -> None:
        ok_resp = MagicMock()
        ok_resp.ok = True
        ok_resp.status_code = 200
        ok_resp.text = "{}"
        ok_resp.headers = {"Content-Type": "application/json"}
        ok_resp.json.return_value = {"a": 1}
        mock_request.side_effect = [
            requests.exceptions.ConnectionError("boom"),
            ok_resp,
        ]

        out = rest_client.json_request_with_result(
            "POST",
            "https://example.test/x",
            headers={},
            json_body=[{"x": 1}],
            retries=2,
        )
        self.assertTrue(out["ok"])
        self.assertEqual(mock_request.call_count, 2)


if __name__ == "__main__":
    unittest.main()
