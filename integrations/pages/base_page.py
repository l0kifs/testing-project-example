"""
Base Page Object class for Playwright page objects.

This module provides a base class for all page objects in the test suite,
implementing common functionality like navigation, waiting, and element interactions.
"""

from typing import Optional

from playwright.sync_api import Locator, Page, expect


class BasePage:
    """
    Base class for all page objects.

    Provides common methods for page interactions, navigation, and element handling.
    All page objects should inherit from this class.
    """

    def __init__(self, page: Page, base_url: Optional[str] = None):
        """
        Initialize the base page.

        Args:
            page: Playwright Page instance
            base_url: Base URL for the application (optional)
        """
        self.page = page
        self.base_url = base_url

    def navigate_to(self, url: str) -> None:
        """
        Navigate to a specific URL.

        Args:
            url: Full URL to navigate to
        """
        self.page.goto(url)

    def navigate_to_path(self, path: str) -> None:
        """
        Navigate to a path relative to the base URL.

        Args:
            path: Path to navigate to (e.g., '/login')
        """
        if self.base_url:
            full_url = f"{self.base_url.rstrip('/')}/{path.lstrip('/')}"
        else:
            full_url = path
        self.page.goto(full_url)

    def wait_for_load_state(self, state: str = "networkidle") -> None:
        """
        Wait for the page to reach a specific load state.

        Args:
            state: Load state to wait for ('load', 'domcontentloaded', 'networkidle')
        """
        self.page.wait_for_load_state(state)

    def get_locator(self, selector: str) -> Locator:
        """
        Get a locator for a given selector.

        Args:
            selector: CSS or XPath selector

        Returns:
            Playwright Locator object
        """
        return self.page.locator(selector)

    def click_element(self, selector: str) -> None:
        """
        Click an element by selector.

        Args:
            selector: CSS or XPath selector
        """
        self.page.click(selector)

    def fill_input(self, selector: str, value: str) -> None:
        """
        Fill an input field with a value.

        Args:
            selector: CSS or XPath selector
            value: Value to fill
        """
        self.page.fill(selector, value)

    def get_text(self, selector: str) -> str:
        """
        Get text content of an element.

        Args:
            selector: CSS or XPath selector

        Returns:
            Text content of the element
        """
        return self.page.locator(selector).inner_text()

    def is_element_visible(self, selector: str) -> bool:
        """
        Check if an element is visible.

        Args:
            selector: CSS or XPath selector

        Returns:
            True if element is visible, False otherwise
        """
        return self.page.locator(selector).is_visible()

    def wait_for_element(self, selector: str, timeout: Optional[int] = None) -> None:
        """
        Wait for an element to be visible.

        Args:
            selector: CSS or XPath selector
            timeout: Timeout in milliseconds (optional)
        """
        locator = self.page.locator(selector)
        if timeout:
            expect(locator).to_be_visible(timeout=timeout)
        else:
            expect(locator).to_be_visible()

    def get_page_title(self) -> str:
        """
        Get the current page title.

        Returns:
            Page title
        """
        return self.page.title()

    def get_current_url(self) -> str:
        """
        Get the current page URL.

        Returns:
            Current URL
        """
        return self.page.url

    def take_screenshot(self, path: str) -> None:
        """
        Take a screenshot of the current page.

        Args:
            path: Path to save the screenshot
        """
        self.page.screenshot(path=path)