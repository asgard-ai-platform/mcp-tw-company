#!/usr/bin/env python3
"""Test API connection for the public company registry endpoint.

Usage:
    python scripts/auth/test_connection.py
"""

import sys
import os

sys.path.insert(
    0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
)

from config.settings import BASE_URL
from connectors.rest_client import api_get


def check_connection():
    """Test API connectivity with a simple company lookup."""
    print(f"\nTesting connection to {BASE_URL}...")

    try:
        data = api_get(
            "company_registration_master",
            params={
                "$format": "json",
                "$filter": "Business_Accounting_NO eq 00208407",
                "$skip": 0,
                "$top": 1,
            },
        )

        if isinstance(data, list):
            print("  OK: Connection successful.")
            return True

        print("  FAIL: API returned an unexpected payload.")
        print(f"  Response preview: {str(data)[:300]}")
        return False

    except Exception as e:
        print(f"  FAIL: {e}")
        return False


def main():
    print("=" * 50)
    print("MCP Server — Connection Test")
    print("=" * 50)

    conn_ok = check_connection()
    if not conn_ok:
        print("\nConnection test failed.")
        sys.exit(1)

    print("\nAll checks passed. Ready to use.")


if __name__ == "__main__":
    main()
