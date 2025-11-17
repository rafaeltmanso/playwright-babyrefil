"""
Format Validation Tests
CT006, CT008, CT010, CT011, CT012, CT013, CT014
"""
import pytest
from playwright.sync_api import expect

from Support.test_data import BASE_URL, POSTAL_CODE, ADDRESS_NUMBER, VALID_CARD, EXPIRY_DATE, CVV, CPF
from tests.e2e.flows import go_to_personal_data_with_essential_plan


@pytest.mark.e2e
def test_ct006_invalid_postal_code_validation(page):
    """
    CT006: Invalid Postal Code Validation
    Validate system handling when an invalid postal code is provided.
    """
    go_to_personal_data_with_essential_plan(page)
    
    page.get_by_role("textbox", name="Nome Completo").fill("Carlos Oliveira")
    page.get_by_role("textbox", name="E-mail").fill("carlos@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11966666666")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Sophia Oliveira")
    page.get_by_role("textbox", name="CEP").fill("00000-000")
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("")
    
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="9-12 meses").click()
    page.get_by_role("button", name="Avançar").click()
    expect(page.get_by_text("Seus Dados")).to_be_visible()


@pytest.mark.e2e
def test_ct008_invalid_email_validation(page):
    """
    CT008: Invalid Email Validation
    Validate that the system prevents advancing with an invalid email format.
    """
    go_to_personal_data_with_essential_plan(page)
    
    page.get_by_role("textbox", name="Nome Completo").fill("Fernanda Alves")
    page.get_by_role("textbox", name="E-mail").fill("email-invalido")
    page.get_by_role("textbox", name="Telefone").fill("11955555555")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Gabriel Alves")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="12-18 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    expect(page.get_by_role("textbox", name="E-mail")).to_have_value("email-invalido")


@pytest.mark.e2e
def test_ct010_invalid_card_number_validation(page):
    """
    CT010: Invalid Card Number Validation
    Validate that the system prevents advancing with an invalid card number format.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Ricardo Souza")
    page.get_by_role("textbox", name="E-mail").fill("ricardo@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11933333333")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Laura Souza")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="18-24 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    
    page.get_by_role("textbox", name="Número do Cartão").fill("1234")
    page.get_by_role("textbox", name="Nome no Cartão").fill("Ricardo Souza")
    page.get_by_role("textbox", name="Validade").fill(EXPIRY_DATE)
    page.get_by_role("textbox", name="CVV").fill(CVV)
    page.get_by_role("textbox", name="CPF do Titular").fill(CPF)
    page.get_by_role("button", name="Finalizar Assinatura").click()
    
    expect(page).to_have_url(f"{BASE_URL}/subscribe")
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()


@pytest.mark.e2e
def test_ct011_invalid_cvv_validation(page):
    """
    CT011: Invalid CVV Validation
    Validate that the system prevents advancing with an invalid CVV format.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Patricia Rocha")
    page.get_by_role("textbox", name="E-mail").fill("patricia@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11922222222")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Enzo Rocha")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="0-3 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    
    page.get_by_role("textbox", name="Número do Cartão").fill(VALID_CARD)
    page.get_by_role("textbox", name="Nome no Cartão").fill("Patricia Rocha")
    page.get_by_role("textbox", name="Validade").fill(EXPIRY_DATE)
    cvv_field = page.get_by_role("textbox", name="CVV")
    cvv_field.fill("12")
    page.get_by_role("textbox", name="CPF do Titular").fill(CPF)
    page.get_by_role("button", name="Finalizar Assinatura").click()
    
    expect(page).to_have_url(f"{BASE_URL}/subscribe")
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()


@pytest.mark.e2e
def test_ct012_invalid_card_expiry_validation(page):
    """
    CT012: Invalid Card Expiry Validation
    Validate that the system prevents advancing with an invalid card expiry format or past date.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Marcos Ferreira")
    page.get_by_role("textbox", name="E-mail").fill("marcos@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11911111111")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Julia Ferreira")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="3-6 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    
    page.get_by_role("textbox", name="Número do Cartão").fill(VALID_CARD)
    page.get_by_role("textbox", name="Nome no Cartão").fill("Marcos Ferreira")
    page.get_by_role("textbox", name="Validade").fill("13/25")
    page.get_by_role("textbox", name="CVV").fill(CVV)
    page.get_by_role("textbox", name="CPF do Titular").fill(CPF)
    page.get_by_role("button", name="Finalizar Assinatura").click()
    
    expect(page).to_have_url(f"{BASE_URL}/subscribe")
    expect(page.get_by_text("Número do Cartão")).to_be_visible()


@pytest.mark.e2e
def test_ct013_invalid_phone_validation(page):
    """
    CT013: Invalid Phone Validation
    Validate that the system prevents advancing with an invalid phone format.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Juliana Martins")
    page.get_by_role("textbox", name="E-mail").fill("juliana@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("123")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Rafael Martins")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="6-9 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Seus Dados")).to_be_visible()
    expect(page.get_by_role("textbox", name="Telefone")).to_have_value("123")


@pytest.mark.e2e
def test_ct014_invalid_cpf_validation(page):
    """
    CT014: Invalid CPF Validation
    Validate that the system prevents advancing with an invalid CPF format.
    """
    page.goto(BASE_URL)
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    page.get_by_role("button", name="Selecionar Plano").first.click()
    page.get_by_role("button", name="Avançar").click()
    
    page.get_by_role("textbox", name="Nome Completo").fill("Andreia Lima")
    page.get_by_role("textbox", name="E-mail").fill("andreia@teste.com")
    page.get_by_role("textbox", name="Telefone").fill("11900000000")
    page.get_by_role("textbox", name="Nome do Bebê").fill("Beatriz Lima")
    page.get_by_role("textbox", name="CEP").fill(POSTAL_CODE)
    page.get_by_role("button", name="Buscar").click()
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name="9-12 meses").click()
    page.get_by_role("button", name="Avançar").click()
    
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_role("textbox", name="Número do Cartão")).to_be_visible()
    
    page.get_by_role("textbox", name="Número do Cartão").fill(VALID_CARD)
    page.get_by_role("textbox", name="Nome no Cartão").fill("Andreia Lima")
    page.get_by_role("textbox", name="Validade").fill(EXPIRY_DATE)
    page.get_by_role("textbox", name="CVV").fill(CVV)
    cpf_field = page.get_by_role("textbox", name="CPF do Titular")
    cpf_field.fill("123")
    page.get_by_role("button", name="Finalizar Assinatura").click()
    
    expect(page).to_have_url(f"{BASE_URL}/subscribe")
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()

