import allure
import pytest

from screens.cart_screen import CartScreen
from screens.checkout_screens import (
    CheckoutCompleteScreen,
    CheckoutInfoScreen,
    CheckoutOverviewScreen,
)


@pytest.fixture
def cart_with_item(logged_in, driver) -> CartScreen:
    logged_in.add_first_item_to_cart()
    logged_in.open_cart()
    return CartScreen(driver).wait_until_shown()


@allure.feature("Checkout")
@pytest.mark.smoke
def test_complete_checkout_shows_confirmation(cart_with_item, driver, checkout_data):
    cart_with_item.checkout()
    info = CheckoutInfoScreen(driver).wait_until_shown()
    info.fill(checkout_data["first_name"], checkout_data["last_name"], checkout_data["postal_code"])
    info.continue_to_overview()
    CheckoutOverviewScreen(driver).wait_until_shown().finish()
    assert "THANK YOU" in CheckoutCompleteScreen(driver).confirmation_text().upper()


@allure.feature("Checkout")
@pytest.mark.regression
def test_checkout_needs_first_name(cart_with_item, driver, checkout_data):
    cart_with_item.checkout()
    info = CheckoutInfoScreen(driver).wait_until_shown()
    info.fill("", checkout_data["last_name"], checkout_data["postal_code"])
    info.continue_to_overview()
    assert "First Name is required" in info.error_text()


@allure.feature("Cart")
@pytest.mark.regression
def test_removing_the_item_empties_the_cart(cart_with_item):
    assert cart_with_item.item_count() == 1
    cart_with_item.remove_first_item()
    assert not cart_with_item.is_visible(CartScreen.ITEM, timeout=3)
