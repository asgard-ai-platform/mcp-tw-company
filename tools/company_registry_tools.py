"""MCP tools for Taiwan company registry open data."""

from typing import Annotated

from pydantic import Field

from app import mcp
from connectors.rest_client import api_get


def get_branch_offices_by_branch_number(
    branch_office_business_accounting_no: Annotated[
        str,
        Field(
            description="Unified business number for the branch office",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get branch office records by branch office unified business number."""
    records = api_get(
        "branch_offices_by_branch_number",
        params={
            "$format": "json",
            "$filter": f"Branch_Office_Business_Accounting_NO eq {branch_office_business_accounting_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError(
            "Unexpected API response: expected a list of branch office records"
        )

    return {
        "query": {
            "branch_office_business_accounting_no": branch_office_business_accounting_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_company_registrations_by_name_keyword(
    company_name_keyword: Annotated[
        str,
        Field(
            description="Company name keyword for company registration search",
            min_length=1,
        ),
    ],
    company_status: Annotated[
        str,
        Field(
            description="Company status code",
            min_length=2,
            max_length=2,
            pattern=r"^\d{2}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Search company registrations by company name keyword and status."""
    records = api_get(
        "company_registrations_by_name_keyword",
        params={
            "$format": "json",
            "$filter": f"Company_Name like {company_name_keyword} and Company_Status eq {company_status}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of company records")

    return {
        "query": {
            "company_name_keyword": company_name_keyword,
            "company_status": company_status,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


def get_business_registrations_by_name_keyword(
    business_name_keyword: Annotated[
        str,
        Field(
            description="Business name keyword for business registration search",
            min_length=1,
        ),
    ],
    business_current_status: Annotated[
        str,
        Field(
            description="Business current status code",
            min_length=2,
            max_length=2,
            pattern=r"^\d{2}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Search business registrations by business name keyword and status."""
    records = api_get(
        "business_registrations_by_name_keyword",
        params={
            "$format": "json",
            "$filter": f"Business_Name like {business_name_keyword} and Business_Current_Status eq {business_current_status}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of business records")

    return {
        "query": {
            "business_name_keyword": business_name_keyword,
            "business_current_status": business_current_status,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_branch_offices_by_company_number(
    business_accounting_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered company",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get branch office records by company unified business number."""
    records = api_get(
        "branch_offices_by_company_number",
        params={
            "$format": "json",
            "$filter": f"Business_Accounting_NO eq {business_accounting_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError(
            "Unexpected API response: expected a list of branch office records"
        )

    return {
        "query": {
            "business_accounting_no": business_accounting_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


def get_branch_office_changes_by_approval_date(
    chg_app_date: Annotated[
        str,
        Field(
            description="Last approved change date in ROC format yyyMMdd (7 digits)",
            min_length=7,
            max_length=7,
            pattern=r"^\d{7}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Query branch office change records by approval date."""
    records = api_get(
        "branch_office_changes_by_approval_date",
        params={
            "$format": "json",
            "$filter": f"Chg_App_Date eq {chg_app_date}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError(
            "Unexpected API response: expected a list of branch office records"
        )

    return {
        "query": {
            "chg_app_date": chg_app_date,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_company_name_by_number(
    business_accounting_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered company",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get company name by unified business number."""
    records = api_get(
        "company_name_by_number",
        params={
            "$format": "json",
            "$filter": f"Business_Accounting_NO eq {business_accounting_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of company records")

    return {
        "query": {
            "business_accounting_no": business_accounting_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_registry_entity_type_by_number(
    no: Annotated[
        str,
        Field(
            description="Unified business number to determine company/branch/business type",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Check whether a unified number is company, branch, or business."""
    records = api_get(
        "registry_entity_type_by_number",
        params={
            "$format": "json",
            "$filter": f"No eq {no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError(
            "Unexpected API response: expected a list of classification records"
        )

    return {
        "query": {
            "no": no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_company_directors_by_number(
    business_accounting_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered company",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get company directors/supervisors by unified business number."""
    records = api_get(
        "company_directors_by_number",
        params={
            "$format": "json",
            "$filter": f"Business_Accounting_NO eq {business_accounting_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of director records")

    return {
        "query": {
            "business_accounting_no": business_accounting_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_company_registration_master_by_number(
    business_accounting_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered company",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get company registration master profile by unified business number."""
    records = api_get(
        "company_registration_master",
        params={
            "$format": "json",
            "$filter": f"Business_Accounting_NO eq {business_accounting_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of company records")

    return {
        "query": {
            "business_accounting_no": business_accounting_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_company_registration_with_business_items_by_number(
    business_accounting_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered company",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get company registration profile with business items by unified business number."""
    records = api_get(
        "company_registration_with_business_items",
        params={
            "$format": "json",
            "$filter": f"Business_Accounting_NO eq {business_accounting_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of company records")

    return {
        "query": {
            "business_accounting_no": business_accounting_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_business_registration_profile_by_agency(
    president_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered business",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    agency: Annotated[
        str,
        Field(
            description="Business registration agency code",
            min_length=10,
            max_length=10,
            pattern=r"^[0-9A-Z]{10}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get business registration profile by business number and agency."""
    records = api_get(
        "business_registration_profile",
        params={
            "$format": "json",
            "$filter": f"President_No eq {president_no} and Agency eq {agency}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of business records")

    return {
        "query": {
            "president_no": president_no,
            "agency": agency,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }


@mcp.tool()
def get_business_registration_items_by_number(
    president_no: Annotated[
        str,
        Field(
            description="Unified business number for the registered business",
            min_length=8,
            max_length=8,
            pattern=r"^\d{8}$",
        ),
    ],
    skip: Annotated[
        int,
        Field(
            description="Number of records to skip",
            ge=0,
            le=500000,
        ),
    ] = 0,
    top: Annotated[
        int,
        Field(
            description="Maximum number of records to return",
            ge=1,
            le=1000,
        ),
    ] = 50,
) -> dict:
    """Get business registration items by business number."""
    records = api_get(
        "business_registration_items",
        params={
            "$format": "json",
            "$filter": f"President_No eq {president_no}",
            "$skip": skip,
            "$top": top,
        },
        retries=5,
        empty_response=[],
    )

    if not isinstance(records, list):
        raise ValueError("Unexpected API response: expected a list of business records")

    return {
        "query": {
            "president_no": president_no,
            "skip": skip,
            "top": top,
        },
        "count": len(records),
        "items": records,
    }
