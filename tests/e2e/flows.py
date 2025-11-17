from playwright.sync_api import Page, expect
from Support.test_data import (
    BASE_URL,
    POSTAL_CODE,
    ADDRESS_NUMBER,
    ADDRESS_COMPLEMENT,
    VALID_CARD,
    INVALID_CARD,
    EXPIRY_DATE,
    CVV,
    CPF,
)


def go_to_plan_selection(page: Page) -> None:
    """
    Navigate from home to the subscription plan selection step.
    """
    page.goto(BASE_URL)
    expect(page).to_have_title("BabyRefil - Clube de Assinatura de Fraldas")
    page.get_by_role("banner").get_by_role("link", name="Assinar Agora").click()
    expect(page).to_have_url(f"{BASE_URL}/subscribe")
    expect(page.get_by_role("heading", name="Escolha o seu plano")).to_be_visible()


def select_essential_plan(page: Page) -> None:
    """
    Select the Essencial plan.
    """
    page.get_by_role("button", name="Selecionar Plano").first.click()


def select_conforto_plan(page: Page) -> None:
    """
    Select the Conforto plan (popular).
    """
    page.get_by_role("button", name="Selecionar Plano").nth(1).click()


def select_completo_plan(page: Page) -> None:
    """
    Select the Completo plan using the card that contains its label.
    """
    page.get_by_text("Plano Completo").locator(
        "xpath=ancestor::*[contains(@class, 'card') or contains(@class, 'plan')]"
        "//button[contains(text(), 'Selecionar')]"
    ).first.click()


def assert_on_recurrence_step(page: Page) -> None:
    """
    Ensure the recurrence step is visible.
    """
    expect(page.get_by_text("Frequência da Entrega")).to_be_visible()


def advance_to_personal_data(page: Page) -> None:
    """
    Advance from recurrence step to personal data step, assuming default monthly recurrence.
    """
    expect(page.get_by_role("radio", name="Mensal A cada 30 dias")).to_be_checked()
    page.get_by_role("button", name="Avançar").click()
    expect(page.get_by_text("Seus Dados")).to_be_visible()


def go_to_personal_data_with_essential_plan(page: Page) -> None:
    """
    Full flow from home to personal data step with the Essencial plan and default recurrence.
    """
    go_to_plan_selection(page)
    select_essential_plan(page)
    assert_on_recurrence_step(page)
    advance_to_personal_data(page)


def fill_personal_data(
    page: Page,
    *,
    full_name: str,
    email: str,
    phone: str,
    baby_name: str,
) -> None:
    """
    Fill personal data fields.
    """
    page.get_by_role("textbox", name="Nome Completo").fill(full_name)
    page.get_by_role("textbox", name="E-mail").fill(email)
    page.get_by_role("textbox", name="Telefone").fill(phone)
    page.get_by_role("textbox", name="Nome do Bebê").fill(baby_name)


def fill_address_with_postal_code(page: Page, *, postal_code: str = POSTAL_CODE) -> None:
    """
    Fill address using postal code lookup and number/complement.
    """
    page.get_by_role("textbox", name="CEP").fill(postal_code)
    page.get_by_role("button", name="Buscar").click()


def assert_valid_address_autofill(page: Page) -> None:
    """
    Validate that the known valid address was auto-filled.
    """
    expect(page.get_by_role("textbox", name="Rua")).to_have_value("Rua Joaquim Floriano")
    expect(page.get_by_role("textbox", name="Bairro")).to_have_value("Itaim Bibi")
    expect(page.get_by_role("textbox", name="Cidade")).to_have_value("São Paulo")
    expect(page.get_by_role("textbox", name="Estado")).to_have_value("SP")


def fill_address_number_and_complement(page: Page) -> None:
    """
    Fill address number and complement fields.
    """
    page.get_by_role("textbox", name="Número").fill(ADDRESS_NUMBER)
    page.get_by_role("textbox", name="Complemento (Opcional)").fill(ADDRESS_COMPLEMENT)


def select_baby_age(page: Page, *, age_label: str) -> None:
    """
    Select baby age option in the combobox.
    """
    page.get_by_role("combobox", name="Idade do Bebê").click()
    page.get_by_role("option", name=age_label).click()


def advance_to_payment(page: Page) -> None:
    """
    Advance from personal data step to payment step.
    """
    page.get_by_role("button", name="Avançar").click()
    expect(page.get_by_text("Resumo do Pedido")).to_be_visible()
    expect(page.get_by_text("Número do Cartão")).to_be_visible()


def fill_card_data(
    page: Page,
    *,
    card_number: str,
    holder_name: str,
    expiry: str = EXPIRY_DATE,
    cvv: str = CVV,
    cpf: str = CPF,
) -> None:
    """
    Fill credit card fields.
    """
    page.get_by_role("textbox", name="Número do Cartão").fill(card_number)
    page.get_by_role("textbox", name="Nome no Cartão").fill(holder_name)
    page.get_by_role("textbox", name="Validade").fill(expiry)
    page.get_by_role("textbox", name="CVV").fill(cvv)
    page.get_by_role("textbox", name="CPF do Titular").fill(cpf)


def fill_valid_card(page: Page, *, holder_name: str) -> None:
    """
    Convenience helper to fill a valid card using shared test data.
    """
    fill_card_data(
        page,
        card_number=VALID_CARD,
        holder_name=holder_name,
        expiry=EXPIRY_DATE,
        cvv=CVV,
        cpf=CPF,
    )


def fill_invalid_card_insufficient_funds(page: Page, *, holder_name: str) -> None:
    """
    Convenience helper to fill a card that will be declined due to insufficient funds.
    """
    fill_card_data(
        page,
        card_number=INVALID_CARD,
        holder_name=holder_name,
        expiry=EXPIRY_DATE,
        cvv=CVV,
        cpf=CPF,
    )


def submit_payment(page: Page) -> None:
    """
    Click the submit button on the payment step.
    """
    page.get_by_role("button", name="Finalizar Assinatura").click()


