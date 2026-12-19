from appium import webdriver
from appium.options.common import AppiumOptions

from config.settings import appium_url, capabilities
from utils.logger import get_logger

log = get_logger(__name__)


def create_driver():
    options = AppiumOptions().load_capabilities(capabilities())
    log.info("Starting %s session on %s", options.platform_name, appium_url())
    driver = webdriver.Remote(appium_url(), options=options)
    driver.implicitly_wait(0)  # explicit waits only
    return driver
