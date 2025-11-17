"""
Home Page Navigation Tests
"""
import pytest
from playwright.sync_api import expect

from Support.test_data import BASE_URL


@pytest.mark.e2e
def test_home_loads_successfully(page):
    """
    Verify that the home page loads successfully.
    """
    page.goto(BASE_URL)
    expect(page).to_have_title("BabyRefil - Clube de Assinatura de Fraldas")
    

