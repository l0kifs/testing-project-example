"""
REST API client implementation using httpx with comprehensive logging.

This module provides a flexible REST API client that supports synchronous operations, with full request and response logging using Loguru.
"""

import json
from typing import Any, Dict, Optional, Union

import httpx
from loguru import logger


class RestClient:
    """
    REST API client with httpx backend supporting synchronous operations.

    Features:
    - Synchronous HTTP methods
    - Comprehensive request/response logging
    - Configurable timeouts and headers
    - JSON response parsing
    - Error handling with detailed logging
    """

    def __init__(
        self,
        base_url: str,
        timeout: float = 30.0,
        headers: Optional[Dict[str, str]] = None,
        logger_name: str = "rest_client",
    ):
        """
        Initialize the REST client.

        Args:
            base_url: Base URL for all requests
            timeout: Request timeout in seconds
            headers: Default headers for all requests
            logger_name: Name for the logger instance
        """
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout
        self.default_headers = headers or {}
        self.logger = logger.bind(logger_name=logger_name)

        # Initialize clients
        self._sync_client: Optional[httpx.Client] = None

    def _get_sync_client(self) -> httpx.Client:
        """Get or create synchronous client."""
        if self._sync_client is None:
            self._sync_client = httpx.Client(
                base_url=self.base_url,
                timeout=self.timeout,
                headers=self.default_headers,
            )
        return self._sync_client

    def _log_request(
        self, method: str, url: str, headers: Dict[str, Any], content: Optional[bytes]
    ) -> None:
        """Log HTTP request details."""
        self.logger.info(f"HTTP Request: {method} {url}")
        self.logger.debug(f"Request Headers: {dict(headers)}")
        if content:
            try:
                # Try to parse as JSON for better logging
                json_data = json.loads(content.decode("utf-8"))
                self.logger.debug(
                    f"Request Body (JSON): {json.dumps(json_data, indent=2)}"
                )
            except (json.JSONDecodeError, UnicodeDecodeError):
                self.logger.debug(f"Request Body (raw): {content}")

    def _log_response(self, response: httpx.Response) -> None:
        """Log HTTP response details."""
        self.logger.info(
            f"HTTP Response: {response.status_code} {response.reason_phrase}"
        )
        self.logger.debug(f"Response Headers: {dict(response.headers)}")
        try:
            # Try to parse response as JSON
            json_data = response.json()
            self.logger.debug(
                f"Response Body (JSON): {json.dumps(json_data, indent=2)}"
            )
        except json.JSONDecodeError:
            self.logger.debug(f"Response Body (text): {response.text}")

    def request(
        self,
        method: str,
        endpoint: str,
        params: Optional[Dict[str, Any]] = None,
        data: Optional[Union[Dict[str, Any], str]] = None,
        json_data: Optional[Dict[str, Any]] = None,
        headers: Optional[Dict[str, str]] = None,
        **kwargs,
    ) -> httpx.Response:
        """
        Make a synchronous HTTP request.

        Args:
            method: HTTP method (GET, POST, etc.)
            endpoint: API endpoint (will be joined with base_url)
            params: Query parameters
            data: Form data
            json_data: JSON data to send
            headers: Request headers
            **kwargs: Additional httpx.Client.request arguments

        Returns:
            HTTP response object
        """
        client = self._get_sync_client()
        url = endpoint

        # Prepare request data
        request_kwargs = {
            "method": method,
            "url": url,
            "params": params,
            "headers": headers,
            **kwargs,
        }

        if json_data is not None:
            request_kwargs["json"] = json_data
        elif data is not None:
            request_kwargs["data"] = data

        # Log request
        self._log_request(
            method,
            client.build_request(**request_kwargs).url,
            {**client.headers, **(headers or {})},
            None,
        )

        # Make request
        response = client.request(**request_kwargs)

        # Log response
        self._log_response(response)

        return response

    # Convenience methods
    def get(self, endpoint: str, **kwargs) -> httpx.Response:
        """Make a GET request."""
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs) -> httpx.Response:
        """Make a POST request."""
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs) -> httpx.Response:
        """Make a PUT request."""
        return self.request("PUT", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs) -> httpx.Response:
        """Make a DELETE request."""
        return self.request("DELETE", endpoint, **kwargs)

    def close(self) -> None:
        """Close the synchronous client."""
        if self._sync_client:
            self._sync_client.close()

    def __enter__(self):
        """Context manager entry for sync client."""
        self._get_sync_client()  # Ensure client is created
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        """Context manager exit for sync client."""
        self.close()
