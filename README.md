# MCP Taiwan Company Registry

An MCP server for Taiwan company registry open data, exposing AI-callable tools over [Model Context Protocol (MCP)](https://modelcontextprotocol.io/).

[繁體中文](README.zh-TW.md)

## Features

- **stdio JSON-RPC 2.0** — Standard MCP transport protocol
- **`@mcp.tool()` decorator** — Pydantic-typed tool registration
- **REST connector** — Retry support for public API requests
- **No-auth public API access** — Uses the GCIS open data endpoint directly
- **E2E testing** — Live API test runner

## Available Tool

- `get_company_registration_profile_by_number` — Query company registration profile by unified business number

## Quick Start

```bash
# Initialize project (replaces tw-company placeholders)
uv run --no-project python scripts/init.py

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

## Adding a Tool

```python
from app import mcp
from pydantic import Field
from connectors.rest_client import api_get

@mcp.tool()
def get_order(
    order_id: str = Field(description="The order ID to look up"),
) -> dict:
    """Get details of a specific order."""
    return api_get("order_detail", path_params={"order_id": order_id})
```

## Testing

```bash
uv run python scripts/auth/test_connection.py   # Validate API connectivity
uv run python tests/test_all_tools.py           # Run all tool E2E tests
```

## License

MIT License — see [LICENSE](LICENSE) for details.

## Data Source

This project currently uses the Ministry of Economic Affairs GCIS open data endpoint for company registration basic information.
