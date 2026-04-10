#!/usr/bin/env python3
"""Test API connection for the public company registry endpoint.

Usage:
    python scripts/auth/test_connection.py
"""

import sys
import os

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from config.settings import get_headers, get_url, BASE_URL


def check_connection():
    """Test API connectivity with a simple company lookup."""
    import requests

    print(f"\nTesting connection to {BASE_URL}...")

    try:
        headers = get_headers()
        url = get_url("company_registration_basic_info")
        response = requests.get(
            url,
            headers=headers,
            params={
                "$format": "json",
                "$filter": "Business_Accounting_NO eq 00208407",
                "$skip": 0,
                "$top": 1,
            },
            timeout=15,
        )

        print(f"  Status: {response.status_code}")

        if response.status_code == 200:
            if response.text.lstrip().startswith("["):
                print(f"  OK: Connection successful.")
                return True

            print(f"  FAIL: API returned a non-JSON payload.")
            print(f"  Response: {response.text[:300]}")
            return False
        else:
            print(f"  WARN: Unexpected status code {response.status_code}")
            print(f"  Response: {response.text[:300]}")
            return False

    except requests.exceptions.ConnectionError:
        print(f"  FAIL: Cannot connect to {BASE_URL}")
        return False
    except requests.exceptions.Timeout:
        print(f"  FAIL: Connection timed out.")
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
