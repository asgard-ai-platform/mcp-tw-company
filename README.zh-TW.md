# MCP 台灣公司登記查詢

一個針對台灣公司登記公開資料的 MCP 伺服器，透過 [Model Context Protocol (MCP)](https://modelcontextprotocol.io/) 對 AI 客戶端提供可呼叫工具。

[English](README.md)

## 功能特色

- **stdio JSON-RPC 2.0** — 標準 MCP 傳輸協定
- **`@mcp.tool()` 裝飾器** — Pydantic 型別化工具註冊
- **REST 連接器** — 內建公開 API 重試能力
- **無認證公開 API** — 直接使用 GCIS 開放資料端點
- **E2E 測試** — 即時 API 測試執行器

## 目前可用工具

- `get_company_registration_profile_by_number` — 依統一編號查詢公司登記主體資料

## 快速開始

```bash
# 初始化專案（替換 tw-company 佔位符）
uv run --no-project python scripts/init.py

# 環境設定
uv sync

# 測試連線
uv run python scripts/auth/test_connection.py

# 啟動伺服器
uv run python mcp_server.py
```

## 專案結構

```
mcp-tw-company/
├── app.py                  # MCPServer 單例
├── mcp_server.py           # 入口（stdio 傳輸）
├── config/settings.py      # API 端點、URL 建構、請求標頭
├── connectors/
│   └── rest_client.py      #   HTTP REST（含重試＋分頁）
├── auth/
│   └── none.py             #   無認證（公開 API）
├── tools/                  # 你的 MCP 工具
│   └── company_registry_tools.py
├── tests/test_all_tools.py # E2E 測試執行器
└── scripts/auth/test_connection.py
```

## 新增工具

```python
from app import mcp
from pydantic import Field
from connectors.rest_client import api_get

@mcp.tool()
def get_order(
    order_id: str = Field(description="要查詢的訂單 ID"),
) -> dict:
    """取得特定訂單的詳細資訊。"""
    return api_get("order_detail", path_params={"order_id": order_id})
```

## 測試

```bash
uv run python scripts/auth/test_connection.py   # 驗證 API 連通性
uv run python tests/test_all_tools.py           # 執行所有工具 E2E 測試
```

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。

## 資料來源

目前使用經濟部商業發展署 GCIS 公司登記基本資料開放資料端點。
