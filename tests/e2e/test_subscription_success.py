"""
Successful Subscription Tests (Happy Path)
CT001, CT003, CT004, CT009
"""
import re

import pytest
from playwright.sync_api import expect

from Support.test_data import POSTAL_CODE, ADDRESS_NUMBER, ADDRESS_COMPLEMENT
from tests.e2e.flows import (
    go_to_plan_selection,
    go_to_personal_data_with_essential_plan,
    select_essential_plan,
    select_conforto_plan,
    select_completo_plan,
    assert_on_recurrence_step,
    advance_to_personal_data,
    fill_personal_data,
    fill_address_with_postal_code,
    assert_valid_address_autofill,
    fill_address_number_and_complement,
    select_baby_age,
    advance_to_payment,
    fill_valid_card,
    submit_payment,
)


@pytest.mark.e2e
def test_ct001_successful_subscription(page):
    """
    CT001: Successful Subscription (Complete Flow)
    Validate the successful subscription flow from plan selection to payment confirmation.
    """
    go_to_personal_data_with_essential_plan(page)

    fill_personal_data(
        page,
        full_name="João Silva",
        email="joao.silva@teste.com",
        phone="11999999999",
        baby_name="Maria Silva",
    )
    fill_address_with_postal_code(page)
    assert_valid_address_autofill(page)
    fill_address_number_and_complement(page)
    select_baby_age(page, age_label="0-3 meses")
    advance_to_payment(page)

    fill_valid_card(page, holder_name="João Silva")
    submit_payment(page)

    expect(page.get_by_text("Assinatura confirmada!")).to_be_visible()
    expect(page.get_by_text("Parabéns, João! Seu BabyRefil está a caminho.")).to_be_visible()
    expect(page.get_by_text("Resumo do seu pedido")).to_be_visible()
    expect(page.get_by_text("Plano Essencial")).to_be_visible()
    expect(page.get_by_text("mensal")).to_be_visible()
    expect(page.get_by_text("Rua Joaquim Floriano, 1000, 17o andar")).to_be_visible()
    expect(page.get_by_text("Itaim Bibi, São Paulo - SP, 04534-011")).to_be_visible()
    
    order_locator = page.locator("text=/Pedido nº BR\\d+/")
    expect(order_locator).to_be_visible()
    order_text = order_locator.text_content()
    assert re.match(r"Pedido nº BR\d+", order_text), "Order number is not in the expected format"
    
    expect(page.get_by_text("Próxima Entrega")).to_be_visible()


@pytest.mark.e2e
def test_ct003_successful_conforto_plan_subscription(page):
    """
    CT003: Successful Conforto Plan Subscription (Popular) - Complete Flow
    Validate the successful subscription flow with the Conforto plan (popular).
    """
    go_to_plan_selection(page)
    select_conforto_plan(page)
    assert_on_recurrence_step(page)
    advance_to_personal_data(page)

    fill_personal_data(
        page,
        full_name="Maria Santos",
        email="maria.santos@teste.com",
        phone="11988888888",
        baby_name="Pedro Santos",
    )
    fill_address_with_postal_code(page)
    assert_valid_address_autofill(page)
    fill_address_number_and_complement(page)
    select_baby_age(page, age_label="3-6 meses")
    advance_to_payment(page)

    fill_valid_card(page, holder_name="Maria Santos")
    submit_payment(page)

    expect(page.get_by_text("Assinatura confirmada!")).to_be_visible()
    expect(page.get_by_text("Resumo do seu pedido")).to_be_visible()


@pytest.mark.e2e
def test_ct004_successful_biweekly_subscription(page):
    """
    CT004: Successful Biweekly Subscription - Complete Flow
    Validate the successful subscription flow with biweekly recurrence.
    """
    go_to_plan_selection(page)
    select_essential_plan(page)
    assert_on_recurrence_step(page)

    page.get_by_text("Quinzenal").click()
    expect(page.get_by_role("radio", name="Quinzenal A cada 15 dias")).to_be_checked()
    page.get_by_role("button", name="Avançar").click()
    
    fill_personal_data(
        page,
        full_name="Ana Costa",
        email="ana.costa@teste.com",
        phone="11977777777",
        baby_name="Lucas Costa",
    )
    fill_address_with_postal_code(page)
    fill_address_number_and_complement(page)
    select_baby_age(page, age_label="6-9 meses")
    page.get_by_role("button", name="Avançar").click()
    
    if page.get_by_text("Seus Dados").is_visible():
        expect(page.get_by_text("Seus Dados")).to_be_visible()
    else:
        expect(page.get_by_text("Número do Cartão")).to_be_visible()
        fill_valid_card(page, holder_name="Ana Costa")
        submit_payment(page)
        expect(page.get_by_text("Assinatura confirmada!")).to_be_visible()


@pytest.mark.e2e
def test_ct009_successful_completo_plan_subscription(page):
    """
    CT009: Successful Completo Plan Subscription - Complete Flow
    Validate the successful subscription flow with the Completo plan (most complete).
    """
    go_to_plan_selection(page)
    select_completo_plan(page)
    assert_on_recurrence_step(page)
    advance_to_personal_data(page)

    fill_personal_data(
        page,
        full_name="Paulo Mendes",
        email="paulo.mendes@teste.com",
        phone="11944444444",
        baby_name="Isabella Mendes",
    )
    fill_address_with_postal_code(page)
    assert_valid_address_autofill(page)
    fill_address_number_and_complement(page)
    select_baby_age(page, age_label="18-24 meses")
    advance_to_payment(page)

    fill_valid_card(page, holder_name="Paulo Mendes")
    submit_payment(page)

    expect(page.get_by_text("Assinatura confirmada!")).to_be_visible()
    expect(page.get_by_text("Resumo do seu pedido")).to_be_visible()

