"""Unit tests for REST connector behavior."""

import unittest
from unittest.mock import patch

import requests

from connectors.rest_client import ServiceAPIError, api_get


class DummyResponse:
    """Minimal response stub for connector tests."""

    def __init__(self, status_code: int, text: str, json_value=None, json_error=None):
        self.status_code = status_code
        self.text = text
        self._json_value = json_value
        self._json_error = json_error

    def json(self):
        if self._json_error is not None:
            raise self._json_error
        return self._json_value


class RestClientTests(unittest.TestCase):
    def test_api_get_returns_parsed_json(self):
        response = DummyResponse(
            status_code=200, text='[{"id": 1}]', json_value=[{"id": 1}]
        )

        with patch(
            "connectors.rest_client._session.request", return_value=response
        ) as request_mock:
            data = api_get("company_registration_master", params={"$top": 1})

        self.assertEqual(data, [{"id": 1}])
        self.assertEqual(request_mock.call_count, 1)

    def test_api_get_uses_empty_response_fallback_for_empty_body(self):
        json_error = requests.exceptions.JSONDecodeError("Expecting value", "", 0)
        response = DummyResponse(status_code=200, text="", json_error=json_error)

        with patch(
            "connectors.rest_client._session.request", return_value=response
        ) as request_mock:
            data = api_get(
                "company_registrations_by_name_keyword",
                params={"$top": 1},
                retries=5,
                empty_response=[],
            )

        self.assertEqual(data, [])
        self.assertEqual(request_mock.call_count, 1)

    def test_api_get_raises_service_error_for_empty_body_without_fallback(self):
        json_error = requests.exceptions.JSONDecodeError("Expecting value", "", 0)
        response = DummyResponse(status_code=200, text="", json_error=json_error)

        with patch("connectors.rest_client._session.request", return_value=response):
            with self.assertRaises(ServiceAPIError) as context:
                api_get(
                    "company_registrations_by_name_keyword",
                    params={"$top": 1},
                    retries=1,
                )

        self.assertIn("Failed to decode JSON response", str(context.exception))


if __name__ == "__main__":
    unittest.main()
