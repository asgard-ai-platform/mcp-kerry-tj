# Changelog

## [0.1.0] - 2026-04-23

### Added

- Kerry TJ **tracing** tool `trace_bln_list` calling `POST /api/Tracing/BLNListTracing` with JSON array payload
- Optional **EDI** tool `create_shipment_v2` for `POST /V2/Shipment`
- HTTP **Basic Auth** module (`auth/basic.py`) and configurable base URLs
- `json_request_with_result` helper for structured responses (including 401 / `WWW-Authenticate`)
- `scripts/auth/test_connection.py` live check against the tracing endpoint
- Unit tests (`pytest`) and tool smoke script `tests/test_all_tools.py`

### Removed

- Generic template sample tools and unused non-REST connectors from the initial scaffold
