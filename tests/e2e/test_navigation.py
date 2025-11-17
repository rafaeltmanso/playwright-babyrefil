"""
Navigation Tests
CT007
"""
import pytest
from playwright.sync_api import expect

from tests.e2e.flows import go_to_plan_selection, select_essential_plan, assert_on_recurrence_step


@pytest.mark.e2e
def test_ct007_back_button_navigation(page):
    """
    CT007: Back Button Navigation
    Validate that the back button correctly returns to previous steps.
    """
    go_to_plan_selection(page)
    select_essential_plan(page)
    assert_on_recurrence_step(page)
    
    page.get_by_role("button", name="Voltar").click()
    expect(page.get_by_role("heading", name="Escolha o seu plano")).to_be_visible()
    expect(page.get_by_text("Plano Essencial")).to_be_visible()
    
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Roberto Lima")
    page.get_by_role("textbox", name="E-mail").fill("roberto@teste.com")
    page.get_by_role("button", name="Voltar").click()
    expect(page.get_by_text("Frequência da Entrega")).to_be_visible()
    
    page.get_by_role("button", name="Avançar").click()
    expect(page.get_by_role("textbox", name="Nome Completo")).to_have_value("")

