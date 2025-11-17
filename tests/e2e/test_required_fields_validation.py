"""
Required Fields Validation Tests
CT005, CT015, CT016, CT017
"""
import pytest
from playwright.sync_api import expect

from Support.test_data import BASE_URL, POSTAL_CODE, ADDRESS_NUMBER
from tests.e2e.flows import go_to_personal_data_with_essential_plan


@pytest.mark.e2e
def test_ct005_required_fields_validation(page):
    """
    CT005: Required Fields Validation
    Validate that the system prevents advancing without filling required fields.
    """
    go_to_personal_data_with_essential_plan(page)
    
    page.get_by_role("button", name="Avançar").click()
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    expect(page.get_by_text("Nome Completo", exact=True).first).to_be_visible()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Teste")
    page.get_by_role("textbox", name="E-mail").fill("teste@teste.com")
    page.get_by_role("button", name="Avançar").click()
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    expect(page.get_by_text("Nome do Bebê", exact=True).first).to_be_visible()


@pytest.mark.e2e
def test_ct015_required_address_number_validation(page):
    """
    CT015: Required Address Number Validation
    Validate that the system prevents advancing without filling the address number.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Felipe Almeida")
    page.get_by_role("textbox", name="E-mail").fill("felipe@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11999999999")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Camila Almeida")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="12-18 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número")).to_have_value("")


@pytest.mark.e2e
def test_ct016_required_baby_age_validation(page):
    """
    CT016: Required Baby Age Validation
    Validate that the system prevents advancing without selecting the baby's age.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Gustavo Pereira")
    page.get_by_role("textbox", name="E-mail").fill("gustavo@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11988888888")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Larissa Pereira")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    expect(page.get_by_role("combobox", name="Idade do Bebê")).to_be_visible()


@pytest.mark.e2e
def test_ct017_empty_card_fields_validation(page):
    """
    CT017: Empty Card Fields Validation
    Validate that the system prevents submitting payment with empty card fields.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Helena Costa")
    page.get_by_role("textbox", name="E-mail").fill("helena@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11977777777")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Thiago Costa")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="18-24 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    page.get_by_role("button", name="Finalizar Assinatura").click()
    
    expect(page).to_have_url(f"{BASE_URL}/subscribe")
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()

