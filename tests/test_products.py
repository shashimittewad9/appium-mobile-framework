import allure
import pytest

from screens.login_screen import LoginScreen


@allure.feature("Products")
@pytest.mark.smoke
def test_add_item_updates_cart_count(logged_in):
    logged_in.add_first_item_to_cart()
    assert logged_in.cart_count() == "1"


@allure.feature("Products")
@pytest.mark.regression
def test_logout_returns_to_login(logged_in, driver):
    logged_in.logout()
    assert LoginScreen(driver).is_visible(LoginScreen.USERNAME, timeout=10)
