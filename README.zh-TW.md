# MCP 嘉里大榮

[![PyPI version](https://img.shields.io/pypi/v/mcp-kerry-tj)](https://pypi.org/project/mcp-kerry-tj/)
[![Python](https://img.shields.io/pypi/pyversions/mcp-kerry-tj)](https://pypi.org/project/mcp-kerry-tj/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![MCP](https://img.shields.io/badge/MCP-compatible-blue)](https://modelcontextprotocol.io/)
[![GitHub stars](https://img.shields.io/github/stars/asgard-ai-platform/mcp-kerry-tj)](https://github.com/asgard-ai-platform/mcp-kerry-tj/stargazers)
[![GitHub issues](https://img.shields.io/github/issues/asgard-ai-platform/mcp-kerry-tj)](https://github.com/asgard-ai-platform/mcp-kerry-tj/issues)
[![GitHub last commit](https://img.shields.io/github/last-commit/asgard-ai-platform/mcp-kerry-tj)](https://github.com/asgard-ai-platform/mcp-kerry-tj/commits/main)

嘉里大榮（Kerry TJ）物流的 MCP 伺服器，透過 [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) 將 BLN 追蹤與 EDI 託運建立能力暴露為 AI 可呼叫的工具。

[English](README.md)

## 狀態

- **測試密鑰申請中** — 此 MCP 仍在向廠家申請測試密鑰，尚未完成端到端完整測試。

## 功能特色

- **兩個 MCP 工具** — BLN 追蹤與 `V2/Shipment` 託運建立
- **stdio JSON-RPC 2.0** — 標準 MCP 傳輸協定
- **`@mcp.tool()` 裝飾器** — Pydantic 型別化工具註冊
- **HTTP Basic Auth** — 相容於嘉里大榮需認證的 HTTPS 端點
- **即時追蹤可達性檢查** — 在尚未接好帳密時，`401 Unauthorized` 仍可視為有價值的成功訊號
- **薄包裝設計** — tool payload 盡量貼近 Kerry 官方 JSON 契約

## 快速開始

### 安裝

本套件尚未發布到 PyPI，以下指令皆直接由 GitHub 安裝。

**環境需求**

- Python `3.10+`
- [`uv`](https://github.com/astral-sh/uv)（建議）或 `pip` 擇一
- 用於驗證貨態追蹤 / EDI 的嘉里大榮憑證（`KERRY_TJ_USERNAME`、`KERRY_TJ_PASSWORD`）

#### 方式 1 — `uvx`（不安裝，按需執行）

```bash
uvx --from git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git mcp-kerry-tj
```

#### 方式 2 — `pip` / `uv pip`

```bash
pip install git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git
# or
uv pip install git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git
```

安裝後即可使用 `mcp-kerry-tj` 指令。

#### 方式 3 — 由原始碼安裝

```bash
git clone https://github.com/asgard-ai-platform/mcp-kerry-tj.git
cd mcp-kerry-tj
uv sync
cp .env.example .env
uv run --env-file .env mcp-kerry-tj
```

伺服器透過 stdio 走 MCP 協定，請依你使用的 client 加入設定：

### 搭配 Claude Code 使用

加入專案的 `.mcp.json`：

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uv",
      "args": ["run", "mcp-kerry-tj"],
      "cwd": "${PWD}",
      "env": {
        "PYTHONPATH": "${PWD}",
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password",
        "KERRY_TJ_TRACING_BASE_URL": "https://KerryTracingEDI.kerrytj.com",
        "KERRY_TJ_EDI_BASE_URL": "https://api.kerrytj.com/EDIEntrance"
      }
    }
  }
}
```

### 搭配 Claude Desktop 使用

`~/Library/Application Support/Claude/claude_desktop_config.json`（macOS）
或 `%APPDATA%\Claude\claude_desktop_config.json`（Windows）：

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git", "mcp-kerry-tj"],
      "env": {
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password",
        "KERRY_TJ_TRACING_BASE_URL": "https://KerryTracingEDI.kerrytj.com",
        "KERRY_TJ_EDI_BASE_URL": "https://api.kerrytj.com/EDIEntrance"
      }
    }
  }
}
```

### 搭配 Cursor 使用

`~/.cursor/mcp.json`：

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git", "mcp-kerry-tj"],
      "env": {
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password"
      }
    }
  }
}
```

### 環境變數

| 變數 | 效果 |
|---|---|
| `KERRY_TJ_USERNAME` | 貨態追蹤與 EDI 呼叫使用的 HTTP Basic Auth 帳號。 |
| `KERRY_TJ_PASSWORD` | 貨態追蹤與 EDI 呼叫使用的 HTTP Basic Auth 密碼。 |
| `KERRY_TJ_TRACING_BASE_URL` | 覆寫貨態追蹤 API 主機，預設為 `https://KerryTracingEDI.kerrytj.com`。 |
| `KERRY_TJ_EDI_BASE_URL` | 覆寫 EDI base URL，預設為 `https://api.kerrytj.com/EDIEntrance`。 |
| `KERRY_TJ_TEST_BLN` | 想以特定測試單號探測時，`scripts/auth/test_connection.py` 所使用的 BLN。 |

MCP 伺服器是由 MCP client（Claude Desktop、Claude Code、Cursor）啟動，而不是由你的 shell 啟動；在 `~/.zshrc` 或 `~/.bashrc` 中 export 的變數**不會**傳給伺服器。請把變數放進 client 設定的 `env` 區塊：

```json
{
  "mcpServers": {
    "kerry-tj": {
      "command": "uvx",
      "args": ["--from", "git+https://github.com/asgard-ai-platform/mcp-kerry-tj.git", "mcp-kerry-tj"],
      "env": {
        "KERRY_TJ_USERNAME": "your_username",
        "KERRY_TJ_PASSWORD": "your_password"
      }
    }
  }
}
```

請套用到你使用的 client 設定檔（`claude_desktop_config.json`、`.mcp.json` 或 `~/.cursor/mcp.json`），修改後重新啟動 client。

## 工具（2）

| 工具 | 說明 |
|---|---|
| `trace_bln_list` | 將 `[{"BLN": "..."}, ...]` POST 到嘉里大榮的 `BLNListTracing` 端點。成功時回傳解析後的 JSON；驗證失敗或其他錯誤時，回傳結構化的 HTTP 錯誤資訊（`status_code`、`body_text`、`response_headers`）。 |
| `create_shipment_v2` | 將託運單物件組成的 JSON 陣列 POST 到嘉里大榮 EDI 的 `V2/Shipment` 端點。呼叫端必須提供符合與嘉里大榮約定欄位的資料結構。 |

## 工具使用範例

> **You：** 幫我確認 Kerry tracing endpoint 從這裡打不打得到。

**AI call：** `kerry-tj - trace_bln_list (MCP)(blns: ["0000000000"])`

```json
{
  "ok": false,
  "status_code": 401,
  "body_text": "Unauthorized",
  "response_headers": {
    "WWW-Authenticate": "Basic realm=..."
  }
}
```

**Result：** Endpoint 可達。若尚未配置帳密，`401 Unauthorized` 是預期結果，也代表 TLS、hostname 與 route 沒問題。

> **You：** 用有效帳密查兩筆 BLN。

**AI call：** `kerry-tj - trace_bln_list (MCP)(blns: ["1234567890", "0987654321"])`

```json
{
  "ok": true,
  "status_code": 200,
  "data": [
    {
      "BLN": "1234567890",
      "Status": "DELIVERED"
    }
  ]
}
```

**Result：** 帳密正確時，tool 會回傳 Kerry 解析後的 JSON。`data` 內的實際欄位名稱仍以 Kerry live response 為準。

> **You：** 幫我送一筆 shipment 到 Kerry EDI。

**AI call：** `kerry-tj - create_shipment_v2 (MCP)(shipments: [{"ShipDate": "2026-05-04", "CustomerNo": "CUST001", "BLN": "1234567890", "Consignee": {"Name": "Alice"}}])`

```json
{
  "ok": true,
  "status_code": 200,
  "data": {
    "message": "accepted"
  }
}
```

**Result：** Shipment 已送到 `V2/Shipment`。實務上物件欄位必須完全符合 Kerry 分配給你們帳號的 schema。

> **You：** 如果 `create_shipment_v2` 沒帶任何 shipment 會怎樣？

**AI call：** `kerry-tj - create_shipment_v2 (MCP)(shipments: [])`

```json
{
  "ok": false,
  "error": "validation_error",
  "message": "At least one shipment object is required."
}
```

**Result：** Tool 會先在本地攔下最基本的錯誤，不會真的發網路請求。

## 專案結構

```text
mcp-kerry-tj/
├── app.py                      # FastMCP 單例
├── mcp_server.py               # 入口（stdio 傳輸）
├── config/settings.py          # Kerry base URL 與 route helper
├── auth/basic.py               # Basic Auth header builder
├── connectors/rest_client.py   # 回傳結構化結果的 JSON HTTP helper
├── tools/tracing_tools.py      # trace_bln_list
├── tools/edi_tools.py          # create_shipment_v2
├── scripts/auth/test_connection.py
└── tests/
    ├── test_unit_tracing.py
    └── test_all_tools.py
```

## 開發

```bash
# 安裝依賴
uv sync
cp .env.example .env

# 連線檢查（沒有帳密時出現 401 也可接受）
uv run --env-file .env python scripts/auth/test_connection.py

# 本地啟動伺服器
uv run --env-file .env mcp-kerry-tj

# Tool smoke test + live tracing probe
uv run python tests/test_all_tools.py

# 單元測試
uv sync --extra dev
uv run pytest
```

新增工具請見 [CONTRIBUTING.md](CONTRIBUTING.md)。

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。

## Kerry 整合注意事項與聲明

本專案對接的是 **嘉里大榮需認證的物流 API**。這些 API 與租戶帳號、實際營運契約有關——**不是公開匿名 API**。

> **請注意：** `trace_bln_list` 的 payload 相對穩定，因為只需送 `[{"BLN": "..."}]`；但 `create_shipment_v2` 完全依賴 Kerry 分配給你們帳號的 shipment schema。README 中的範例主要是整合示意，不應視為通用欄位定義。

在 bring-up 初期，tracing endpoint 若回 `401 Unauthorized` 往往仍是好訊號：代表 host、TLS 與 route 已可達，只差有效帳密尚未接好。