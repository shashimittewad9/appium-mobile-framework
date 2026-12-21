from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.gestures import scroll_down
from utils.logger import get_logger


class BaseScreen:
    """Shared waits and actions. Screens use accessibility ids, which work on both platforms."""

    def __init__(self, driver, timeout: int = 20):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)
        self.log = get_logger(self.__class__.__name__)

    @staticmethod
    def a11y(value: str):
        return (AppiumBy.ACCESSIBILITY_ID, value)

    def find(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def tap(self, locator):
        self.wait.until(EC.element_to_be_clickable(locator)).click()

    def type(self, locator, text: str):
        el = self.find(locator)
        el.clear()
        el.send_keys(text)

    def is_visible(self, locator, timeout: int = 5) -> bool:
        try:
            WebDriverWait(self.driver, timeout).until(EC.visibility_of_element_located(locator))
            return True
        except Exception:
            return False

    def text_in(self, locator) -> str:
        """Waits until the element or its children show text, then returns all of it."""
        container = self.find(locator)

        def _text(_driver):
            texts = [t.text for t in container.find_elements("xpath", ".//*") if t.text]
            return " ".join(texts) or container.text or False

        return self.wait.until(_text)

    def scroll_to(self, locator, max_swipes: int = 5):
        """Brings the element on screen. On Android, UiScrollable scrolls the list itself,
        which is steadier than swipes; on iOS, or if that fails, fall back to swipes."""
        if self.is_visible(locator, timeout=2):
            return self.find(locator)
        if locator[0] == AppiumBy.ACCESSIBILITY_ID and self._is_android():
            selector = (
                "new UiScrollable(new UiSelector().scrollable(true))"
                f'.scrollIntoView(new UiSelector().description("{locator[1]}"))'
            )
            try:
                self.driver.find_element(AppiumBy.ANDROID_UIAUTOMATOR, selector)
            except Exception:
                self.log.info("UiScrollable could not reach %s; swiping instead", locator[1])
        for _ in range(max_swipes):
            if self.is_visible(locator, timeout=2):
                return self.find(locator)
            scroll_down(self.driver)
        return self.find(locator)

    def _is_android(self) -> bool:
        caps = getattr(self.driver, "capabilities", {}) or {}
        return str(caps.get("platformName", "")).lower() == "android"
