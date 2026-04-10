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

- `get_business_registrations_by_name_keyword` — 依商業名稱關鍵字與商業狀態代碼查詢商業登記資料
- `get_company_registrations_by_name_keyword` — 依公司名稱關鍵字與狀態代碼查詢公司登記資料
- `get_branch_offices_by_branch_number` — 依分公司統一編號查詢分公司資料
- `get_branch_offices_by_company_number` — 依公司統一編號查詢分公司資料
- `get_branch_office_changes_by_approval_date` — 依最後核准變更日期查詢分公司資料異動（民國年月日 7 碼）
- `get_company_registration_master_by_number` — 依統一編號查詢公司登記主檔資料
- `get_company_name_by_number` — 依統一編號查詢公司名稱
- `get_registry_entity_type_by_number` — 依統一編號判斷是否為公司、分公司或商業
- `get_company_registration_with_business_items_by_number` — 依統一編號查詢公司登記資料（含營業項目）
- `get_business_registration_profile_by_agency` — 依商業統編與申登機關代碼查詢商業登記主體資料
- `get_business_registration_items_by_number` — 依商業統編查詢商業登記營業項目資料
- `get_company_directors_by_number` — 依統一編號查詢公司董監事資料

## TODO

- 介接 `公司登記基本資料-應用二`：`F05D1060-7D57-4763-BDCE-0DAF5975AFE0`
- 介接 `統編查商號名稱`：`855A3C87-003A-4930-AA4B-2F4130D713DC`
- 追查 `商業登記關鍵字查詢` 上游端點異常：`A1B4CBFF-2D3A-409B-8A78-2AD94F63AE4A` 目前在此環境也會直接回 `$format參數有誤`
- 追查 `分公司統編查分公司資料` 上游端點異常：`23632BB3-5DB7-4423-9643-1D4AC140D479` 目前在此環境也會直接回 `$format參數有誤`
- 追查上游端點異常：目前在此環境會直接回 `$format參數有誤`，尚未取得正常 JSON/XML 回應

## 快速開始

```bash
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

## 測試

```bash
uv run python scripts/auth/test_connection.py   # 驗證 API 連通性
uv run python tests/test_all_tools.py           # 執行所有工具 E2E 測試
```

## 授權

MIT License — 詳見 [LICENSE](LICENSE)。

## 資料來源

目前使用經濟部商業發展署 GCIS 公司登記與商業登記開放資料端點。
