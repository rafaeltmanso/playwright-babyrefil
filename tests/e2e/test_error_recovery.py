"""
Error Recovery Tests
CT018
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
    fill_valid_card,
    submit_payment,
)


@pytest.mark.e2e
def test_ct018_multiple_payment_attempts_after_error(page):
    """
    CT018: Multiple Payment Attempts After Error
    Validate that after a payment error, the user can try again with correct data.
    """
    go_to_personal_data_with_essential_plan(page)

    fill_personal_data(
        page,
        full_name="Igor Santos",
        email="igor@teste.com",
        phone="11966666666",
        baby_name="Valentina Santos",
    )
    fill_address_with_postal_code(page)
    assert_valid_address_autofill(page)
    fill_address_number_and_complement(page)
    select_baby_age(page, age_label="0-3 meses")
    advance_to_payment(page)

    # First attempt with invalid card
    fill_invalid_card_insufficient_funds(page, holder_name="Igor Santos")
    submit_payment(page)
    expect(page.get_by_text("Pagamento Recusado", exact=True).first).to_be_visible()

    # Second attempt with valid card
    card_field = page.get_by_role("textbox", name="Número do Cartão")
    card_field.clear()
    fill_valid_card(page, holder_name="Igor Santos")
    submit_payment(page)

    expect(page.get_by_text("Assinatura confirmada!")).to_be_visible()

