#!/usr/bin/env python3
"""E2E test runner for all MCP tools.

Runs each tool with test parameters against the live API.
Requires valid credentials in environment variables.

Usage:
    python tests/test_all_tools.py
"""

import sys
import os
import asyncio
import traceback

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

# Import tool modules to trigger @mcp.tool() registration
import tools.company_registry_tools  # noqa: F401

from app import mcp


results = []


def run_test(name: str, fn, **kwargs):
    """Run a single tool test and record the result.

    Args:
        name: Display name for the test.
        fn: Tool function to call.
        **kwargs: Arguments to pass to the tool function.
    """
    print(f"\n{'='*60}")
    print(f"TEST: {name}")
    print(f"{'='*60}")
    try:
        result = fn(**kwargs)
        print(f"  PASS")
        if isinstance(result, dict):
            for key, value in result.items():
                preview = str(value)
                if len(preview) > 100:
                    preview = preview[:100] + "..."
                print(f"    {key}: {preview}")
        results.append(("PASS", name))
    except Exception as e:
        print(f"  FAIL: {e}")
        traceback.print_exc()
        results.append(("FAIL", name))


def main():
    # Verify tool count
    tools_list = asyncio.run(mcp.list_tools())
    print(f"Registered tools: {len(tools_list)}")
    for tool in tools_list:
        print(f"  - {tool.name}: {tool.description[:80] if tool.description else 'no description'}")

    print(f"\n{'#'*60}")
    print(f"RUNNING E2E TESTS")
    print(f"{'#'*60}")

    # =========================================================================
    # Tool tests
    # =========================================================================

    run_test(
        "get_company_registration_master_by_number",
        tools.company_registry_tools.get_company_registration_master_by_number,
        business_accounting_no="00208407",
        top=1,
    )
    run_test(
        "get_company_registrations_by_name_keyword",
        tools.company_registry_tools.get_company_registrations_by_name_keyword,
        company_name_keyword="宏碁",
        company_status="01",
        top=1,
    )
    # Upstream endpoint currently returns "$format參數有誤", so skip first.
    # run_test(
    #     "get_business_registrations_by_name_keyword",
    #     tools.company_registry_tools.get_business_registrations_by_name_keyword,
    #     business_name_keyword="太陽光電",
    #     business_current_status="01",
    #     top=1,
    # )
    run_test(
        "get_company_name_by_number",
        tools.company_registry_tools.get_company_name_by_number,
        business_accounting_no="20828393",
        top=1,
    )
    run_test(
        "get_branch_offices_by_company_number",
        tools.company_registry_tools.get_branch_offices_by_company_number,
        business_accounting_no="20828393",
        top=1,
    )
    # Upstream endpoint currently returns "$format參數有誤", so skip first.
    # run_test(
    #     "get_branch_offices_by_branch_number",
    #     tools.company_registry_tools.get_branch_offices_by_branch_number,
    #     branch_office_business_accounting_no="22956458",
    #     top=1,
    # )
    run_test(
        "get_registry_entity_type_by_number",
        tools.company_registry_tools.get_registry_entity_type_by_number,
        no="00208407",
        top=1,
    )
    run_test(
        "get_company_registration_with_business_items_by_number",
        tools.company_registry_tools.get_company_registration_with_business_items_by_number,
        business_accounting_no="20828393",
        top=1,
    )
    run_test(
        "get_business_registration_profile_by_agency",
        tools.company_registry_tools.get_business_registration_profile_by_agency,
        president_no="15725713",
        agency="376610000A",
        top=1,
    )
    # Upstream endpoint currently returns "$format參數有誤", so skip first.
    # run_test(
    #     "get_business_registration_profile_application2_by_agency",
    #     tools.company_registry_tools.get_business_registration_profile_application2_by_agency,
    #     president_no="15725713",
    #     agency="376610000A",
    #     top=1,
    # )
    run_test(
        "get_business_registration_items_by_number",
        tools.company_registry_tools.get_business_registration_items_by_number,
        president_no="15725713",
        top=1,
    )
    run_test(
        "get_company_directors_by_number",
        tools.company_registry_tools.get_company_directors_by_number,
        business_accounting_no="00208407",
        top=1,
    )
    # Blocked by IP, skip first
    # run_test(
    #     "get_branch_office_changes_by_approval_date",
    #     tools.company_registry_tools.get_branch_office_changes_by_approval_date,
    #     chg_app_date="1000315",
    #     top=1,
    # )

    # =========================================================================
    # Summary
    # =========================================================================
    print(f"\n{'#'*60}")
    print(f"TEST SUMMARY")
    print(f"{'#'*60}")

    passed = sum(1 for status, _ in results if status == "PASS")
    failed = sum(1 for status, _ in results if status == "FAIL")

    for status, name in results:
        icon = "+" if status == "PASS" else "X"
        print(f"  [{icon}] {name}")

    print(f"\nTotal: {len(results)} | Passed: {passed} | Failed: {failed}")

    if failed > 0:
        sys.exit(1)


if __name__ == "__main__":
    main()
