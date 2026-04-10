# MCP Taiwan Company Registry

An MCP server for Taiwan company registry open data, exposing AI-callable tools over [Model Context Protocol (MCP)](https://modelcontextprotocol.io/).

[繁體中文](README.zh-TW.md)

## Features

- **stdio JSON-RPC 2.0** — Standard MCP transport protocol
- **`@mcp.tool()` decorator** — Pydantic-typed tool registration
- **REST connector** — Retry support for public API requests
- **No-auth public API access** — Uses the GCIS open data endpoint directly
- **E2E testing** — Live API test runner

## Available Tools

- `get_business_registrations_by_name_keyword` - Search business registrations by business name keyword and status
- `get_company_registrations_by_name_keyword` - Search company registrations by company name keyword and status
- `get_branch_offices_by_branch_number` - Query branch office records by branch office unified business number
- `get_branch_offices_by_company_number` - Query branch office records by company unified business number
- `get_branch_office_changes_by_approval_date` - Query branch office changes by approval date (ROC 7-digit date)
- `get_company_registration_master_by_number` - Query company registration master profile by unified business number
- `get_company_name_by_number` - Query company name by unified business number
- `get_registry_entity_type_by_number` - Check whether a unified number is company, branch, or business
- `get_company_registration_with_business_items_by_number` - Query company registration profile with business items by unified business number
- `get_business_registration_profile_by_agency` - Query business registration profile by business number and agency code
- `get_business_registration_items_by_number` - Query business registration items by business number
- `get_company_directors_by_number` - Query company directors/supervisors by unified business number

## TODO

- Integrate `company registration basic data (application 2)` from `F05D1060-7D57-4763-BDCE-0DAF5975AFE0`
- Integrate `business name by number` from `855A3C87-003A-4930-AA4B-2F4130D713DC`
- Investigate the upstream response issue for `business registrations by name keyword` (`A1B4CBFF-2D3A-409B-8A78-2AD94F63AE4A`): the endpoint currently returns `$format parameter is invalid` instead of JSON/XML data in this environment
- Investigate the upstream response issue for `branch offices by branch number` (`23632BB3-5DB7-4423-9643-1D4AC140D479`): the endpoint currently returns `$format parameter is invalid` instead of JSON/XML data in this environment
- Investigate the upstream response issue: the endpoint currently returns `$format parameter is invalid` instead of JSON/XML data in this environment

## Quick Start

```bash
# Setup
uv sync

# Test connection
uv run python scripts/auth/test_connection.py

# Run server
uv run python mcp_server.py
```

## Project Structure

```
mcp-tw-company/
├── app.py                  # MCPServer singleton
├── mcp_server.py           # Entry point (stdio transport)
├── config/settings.py      # API endpoints, URL builder, request headers
├── connectors/
│   └── rest_client.py      #   HTTP REST with retry + pagination
├── auth/
│   └── none.py             #   No auth (public API)
├── tools/                  # Your MCP tools
│   └── company_registry_tools.py
├── tests/test_all_tools.py # E2E test runner
└── scripts/auth/test_connection.py
```

## Testing

```bash
uv run python scripts/auth/test_connection.py   # Validate API connectivity
uv run python tests/test_all_tools.py           # Run all tool E2E tests
```

## License

MIT License — see [LICENSE](LICENSE) for details.

## Data Source

This project currently uses Ministry of Economic Affairs GCIS open data endpoints for company and business registration data.
