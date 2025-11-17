"""Pytest configuration and fixtures for Playwright tests."""
import pytest
from playwright.sync_api import sync_playwright, Page


@pytest.fixture
def page() -> Page:
    """
    Provide a Playwright page instance for each test.
    
    Automatically manages browser and page lifecycle.
    """
    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        page = browser.new_page()
        yield page
        page.close()
        browser.close()

