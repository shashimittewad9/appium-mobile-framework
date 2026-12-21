import json
from pathlib import Path

import allure
import pytest

from screens.login_screen import LoginScreen
from screens.products_screen import ProductsScreen
from utils.driver_factory import create_driver

DATA = json.loads((Path(__file__).parent / "test_data.json").read_text(encoding="utf-8"))


@pytest.fixture(scope="session")
def users():
    return DATA["users"]


@pytest.fixture(scope="session")
def checkout_data():
    return DATA["checkout"]


@pytest.fixture
def driver():
    drv = create_driver()
    yield drv
    drv.quit()


@pytest.fixture
def login_screen(driver) -> LoginScreen:
    return LoginScreen(driver).wait_until_shown()


@pytest.fixture
def products_screen(driver) -> ProductsScreen:
    return ProductsScreen(driver)


@pytest.fixture
def logged_in(login_screen, products_screen, users) -> ProductsScreen:
    login_screen.login(users["standard"]["username"], users["standard"]["password"])
    assert products_screen.is_loaded()
    return products_screen


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    if report.when == "call" and report.failed and "driver" in item.funcargs:
        drv = item.funcargs["driver"]
        try:
            allure.attach(
                drv.get_screenshot_as_png(),
                name="screenshot-on-failure",
                attachment_type=allure.attachment_type.PNG,
            )
            allure.attach(
                drv.page_source, name="page-source", attachment_type=allure.attachment_type.XML
            )
        except Exception:
            pass
