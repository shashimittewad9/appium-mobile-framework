import json
from pathlib import Path

import allure
import pytest

CASES = json.loads((Path(__file__).parent.parent / "test_data.json").read_text())["invalid_logins"]


@allure.feature("Login")
@pytest.mark.smoke
def test_standard_user_can_log_in(login_screen, products_screen, users):
    login_screen.login(users["standard"]["username"], users["standard"]["password"])
    assert products_screen.is_loaded()


@allure.feature("Login")
@pytest.mark.regression
def test_locked_out_user_sees_error(login_screen, users):
    login_screen.login(users["locked"]["username"], users["locked"]["password"])
    assert "locked out" in login_screen.error_text()


@allure.feature("Login")
@pytest.mark.regression
@pytest.mark.parametrize("case", CASES, ids=lambda c: c["case"])
def test_invalid_login_shows_error(login_screen, case):
    login_screen.login(case["username"], case["password"])
    assert case["error"] in login_screen.error_text()
