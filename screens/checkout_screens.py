"""The three checkout steps: your information, overview, and the order confirmation."""

from screens.base_screen import BaseScreen


class CheckoutInfoScreen(BaseScreen):
    FIRST_NAME = BaseScreen.a11y("test-First Name")
    LAST_NAME = BaseScreen.a11y("test-Last Name")
    POSTAL_CODE = BaseScreen.a11y("test-Zip/Postal Code")
    CONTINUE = BaseScreen.a11y("test-CONTINUE")
    ERROR = BaseScreen.a11y("test-Error message")

    def wait_until_shown(self):
        self.find(self.FIRST_NAME)
        return self

    def fill(self, first_name: str, last_name: str, postal_code: str):
        self.log.info("Filling checkout details")
        self.type(self.FIRST_NAME, first_name)
        self.type(self.LAST_NAME, last_name)
        self.type(self.POSTAL_CODE, postal_code)

    def continue_to_overview(self):
        self.tap(self.CONTINUE)

    def error_text(self) -> str:
        return self.text_in(self.ERROR)


class CheckoutOverviewScreen(BaseScreen):
    OVERVIEW = BaseScreen.a11y("test-CHECKOUT: OVERVIEW")
    FINISH = BaseScreen.a11y("test-FINISH")

    def wait_until_shown(self):
        self.find(self.OVERVIEW)
        return self

    def finish(self):
        self.scroll_to(self.FINISH).click()


class CheckoutCompleteScreen(BaseScreen):
    COMPLETE = BaseScreen.a11y("test-CHECKOUT: COMPLETE!")

    def confirmation_text(self) -> str:
        return self.text_in(self.COMPLETE)
