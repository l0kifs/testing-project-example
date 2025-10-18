"""
Page Object Manager for managing page object instances.

This module provides a central manager for creating and accessing page objects,
ensuring consistent instantiation and avoiding multiple object creation.
"""

from typing import TYPE_CHECKING, Optional

from playwright.sync_api import Page

from integrations.pages.base_page import BasePage

if TYPE_CHECKING:
    # Import page classes here to avoid circular imports
    pass


class POManager:
    """
    Page Object Manager for managing page object instances.

    Provides a single point of access for all page objects in the test suite.
    """

    def __init__(self, page: Page, base_url: Optional[str] = None):
        """
        Initialize the page object manager.

        Args:
            page: Playwright Page instance
            base_url: Base URL for the application
        """
        self.page = page
        self.base_url = base_url

        # Initialize page objects as None - they will be created on first access
        self._base_page: Optional[BasePage] = None

        # Add other page objects here as needed
        # self._login_page: Optional[LoginPage] = None
        # self._dashboard_page: Optional[DashboardPage] = None

    @property
    def base_page(self) -> BasePage:
        """Get the base page object."""
        if self._base_page is None:
            self._base_page = BasePage(self.page, self.base_url)
        return self._base_page

    # Add properties for other page objects
    # @property
    # def login_page(self) -> LoginPage:
    #     if self._login_page is None:
    #         from .login_page import LoginPage
    #         self._login_page = LoginPage(self.page, self.base_url)
    #     return self._login_page

    # @property
    # def dashboard_page(self) -> DashboardPage:
    #     if self._dashboard_page is None:
    #         from .dashboard_page import DashboardPage
    #         self._dashboard_page = DashboardPage(self.page, self.base_url)
    #     return self._dashboard_page