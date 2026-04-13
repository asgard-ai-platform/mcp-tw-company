# Contributing

Thank you for contributing to this MCP Server template.

## Setup

Prerequisites: Python `3.14.x` and `uv`.

```bash
git clone https://github.com/asgard-ai-platform/mcp-{service}.git
cd mcp-{service}

# Initialize template placeholders
uv run --no-project python scripts/init.py

# Install dependencies
uv sync

# Create local environment file
cp .env.example .env
```

## Development Workflow

```bash
# Run server
uv run python mcp_server.py

# Validate auth/connectivity
uv run --env-file .env python scripts/auth/test_connection.py

# Run tool tests
uv run --env-file .env python tests/test_all_tools.py
```

## Adding a New Tool

1. Choose a module in `tools/` (or create a new `tools/{domain}_tools.py`).
2. Import connector helpers (for example, `from connectors.rest_client import api_get`).
3. Add a tool with `@mcp.tool()` and clear typed parameters.
4. If you created a new tool module, import it in `mcp_server.py` to trigger registration.
5. Add or update tests in `tests/test_all_tools.py`.
6. Run the test commands above before opening a PR.

## Parameter Typing Convention

When a tool may be called directly in Python tests, avoid using `Field(...)` as the default value.
Prefer `Annotated[..., Field(...)]` with a real Python default when needed.

```python
from typing import Annotated
from pydantic import Field

def my_tool(
    keyword: Annotated[str, Field(description="Search keyword")],
    limit: Annotated[int, Field(description="Maximum number of results")] = 10,
) -> dict:
    ...
```

This keeps direct Python calls and MCP-invoked calls consistent.

## Code Conventions

- Use English for code, docstrings, and tool descriptions.
- Use connector helpers in `connectors/`; do not call `requests` directly in tool functions.
- All tools must return `dict`.
- Keep changes focused and dependency additions minimal.

## Release and Publishing

Publishing to PyPI is handled by GitHub Actions in `.github/workflows/publish.yml`.
The workflow runs when a GitHub Release is published and uses trusted publishing (`id-token: write`).

Typical release flow:

1. Update changelog/version metadata.
2. Merge to main.
3. Create and publish a GitHub Release.
4. Verify the workflow run and PyPI package.

## Pull Requests

1. Fork the repository.
2. Create a branch (example: `git checkout -b feat/add-new-tool`).
3. Make changes with tests.
4. Run connection and tool tests.
5. Submit a PR with a clear summary and impact.
