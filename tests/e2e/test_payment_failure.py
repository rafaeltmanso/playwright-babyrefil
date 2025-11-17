"""
Payment Failure Tests
CT002
"""
import pytest
from playwright.sync_api import expect

from tests.e2e.flows import (
    go_to_personal_data_with_essential_plan,
    fill_personal_data,
    fill_address_with_postal_code,
    assert_valid_address_autofill,
    fill_address_number_and_complement,
    select_baby_age,
    advance_to_payment,
    fill_invalid_card_insufficient_funds,
    submit_payment,
)


@pytest.mark.e2e
def test_ct002_subscription_with_payment_failure(page):
    """
    CT002: Subscription with Payment Failure (Insufficient Funds)
    Validate system error handling when payment is declined due to insufficient funds.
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

    fill_invalid_card_insufficient_funds(page, holder_name="João Silva")
    submit_payment(page)

    expect(page).to_have_url("https://babyrefil.vercel.app/subscribe")
    expect(page.get_by_text("Número do Cartão")).to_be_visible()
    expect(page.get_by_text("Pagamento Recusado", exact=True).first).to_be_visible()
    expect(
        page.get_by_text("Transação não autorizada. Entre em contato com o emissor do cartão.", exact=True).first
    ).to_be_visible()
    expect(page.get_by_role("button", name="Finalizar Assinatura")).to_be_enabled()

