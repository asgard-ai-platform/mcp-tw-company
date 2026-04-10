"""Configuration for the Taiwan company registry open data API."""

# =============================================================================
# Service configuration
# =============================================================================

# API base URL
BASE_URL = "https://data.gcis.nat.gov.tw"

# Default pagination size
DEFAULT_PER_PAGE = 50

from auth.none import get_auth_headers

# =============================================================================
# Endpoint map — define your API endpoints here
# =============================================================================
# Supports path parameter substitution: {param} will be replaced by kwargs
#
# Example:
#   ENDPOINTS = {
#       "orders": "/v1/orders",
#       "order_detail": "/v1/orders/{order_id}",
#       "products": "/v1/products",
#       "product_detail": "/v1/products/{product_id}",
#   }

ENDPOINTS = {
    "business_registrations_by_name_keyword": "/od/data/api/A1B4CBFF-2D3A-409B-8A78-2AD94F63AE4A",
    "business_registration_profile_application2": "/od/data/api/F570BC9A-DA4C-4813-8087-FB9CE95F9D38",
    "company_registrations_by_name_keyword": "/od/data/api/6BBA2268-1367-4B42-9CCA-BC17499EBE8C",
    "company_registration_master": "/od/data/api/5F64D864-61CB-4D0D-8AD9-492047CC1EA6",
    "company_registration_with_business_items": "/od/data/api/236EE382-4942-41A9-BD03-CA0709025E7C",
    "company_name_by_number": "/od/data/api/9D17AE0D-09B5-4732-A8F4-81ADED04B679",
    "branch_offices_by_branch_number": "/od/data/api/23632BB3-5DB7-4423-9643-1D4AC140D479",
    "branch_offices_by_company_number": "/od/data/api/FDB8D2C8-573D-4276-BFA4-8D3925ABE1CB",
    "branch_office_changes_by_approval_date": "/od/data/api/F0CAB3B6-7A39-46DD-B490-0EED944783BD",
    "registry_entity_type_by_number": "/od/data/api/673F0FC0-B3A7-429F-9041-E9866836B66D",
    "business_registration_profile": "/od/data/api/7E6AFA72-AD6A-46D3-8681-ED77951D912D",
    "business_registration_items": "/od/data/api/426D5542-5F05-43EB-83F9-F1300F14E1F1",
    "company_directors_by_number": "/od/data/api/4E5F7653-1B91-4DDC-99D5-468530FAE396",
}


def get_headers() -> dict:
    """Get request headers for the public open data API."""
    headers = {
        "Content-Type": "application/json",
        "Accept": "application/json",
    }
    headers.update(get_auth_headers())
    return headers


def get_url(endpoint_key: str, **kwargs) -> str:
    """Build full URL for an endpoint with path parameter substitution.

    Args:
        endpoint_key: Key from ENDPOINTS dict.
        **kwargs: Path parameters to substitute (e.g., item_id="123").

    Returns:
        Full URL string.

    Raises:
        KeyError: If endpoint_key not found in ENDPOINTS.
    """
    path = ENDPOINTS[endpoint_key]
    if kwargs:
        path = path.format(**kwargs)
    return f"{BASE_URL}{path}"
