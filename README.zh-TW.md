# mcp-kerry-tj

**Kerry TJ（台灣）物流**用的 [MCP](https://modelcontextprotocol.io/) 伺服器：提供 **BLN 追蹤**（`BLNListTracing`）與選用的 **EDI** `V2/Shipment` 建立流程。透過 **HTTPS**、**HTTP Basic 認證**與 **JSON**（含 JSON 陣列）與官方介面互動。

[English](README.md)

## 功能

- **`trace_bln_list`** — 對 `https://KerryTracingEDI.kerrytj.com/api/Tracing/BLNListTracing` 送出 `[{"BLN": "..."}]` 陣列，回傳解析後的 JSON，或結構化的錯誤資訊（HTTP 狀態、`WWW-Authenticate`、回應本文）。
- **`create_shipment_v2`** — 對 `https://api.kerrytj.com/EDIEntrance/V2/Shipment` 送出託運資料陣列（欄位需符合貴司與 Kerry 的約定）。
- **stdio JSON-RPC** — 標準 MCP 傳輸（`FastMCP`）。
- **機密不入庫** — 本機使用 `.env`（請參考 `.env.example`）。

## 快速開始

```bash
uv sync
cp .env.example .env
# 取得帳密後設定 KERRY_TJ_USERNAME、KERRY_TJ_PASSWORD

# 實際連線追蹤 API（無有效帳密時常見 HTTP 401，仍可驗證端點可達）
uv run python scripts/auth/test_connection.py

uv run --env-file .env python mcp_server.py
# 或：
uv run mcp-kerry-tj
```

## 設定

| 變數 | 說明 |
|------|------|
| `KERRY_TJ_USERNAME` | Basic 認證使用者名稱 |
| `KERRY_TJ_PASSWORD` | Basic 認證密碼 |
| `KERRY_TJ_TRACING_BASE_URL` | 追蹤 API 主機（預設 `https://KerryTracingEDI.kerrytj.com`） |
| `KERRY_TJ_EDI_BASE_URL` | EDI 基礎路徑（預設 `https://api.kerrytj.com/EDIEntrance`） |
| `KERRY_TJ_TEST_BLN` | `scripts/auth/test_connection.py` 使用的測試 BLN（選用） |

## 專案結構

```
mcp-kerry-tj/
├── app.py
├── mcp_server.py
├── config/settings.py
├── auth/basic.py
├── connectors/rest_client.py
├── tools/tracing_tools.py
├── tools/edi_tools.py
├── scripts/auth/test_connection.py
└── tests/
```

## 測試

```bash
uv run python tests/test_all_tools.py
uv sync --extra dev && uv run pytest
```

## Claude / Cursor

請參考 `.mcp.json` 中的 `mcpServers` 範例（`uv run mcp-kerry-tj`）。

## 授權

MIT — 見 [LICENSE](LICENSE)。

## Asgard 生態系

屬於 [Asgard AI Platform](https://github.com/asgard-ai-platform) 開源生態系的一部分。
