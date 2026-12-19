from screens.base_screen import BaseScreen


class LoginScreen(BaseScreen):
    USERNAME = BaseScreen.a11y("test-Username")
    PASSWORD = BaseScreen.a11y("test-Password")
    LOGIN = BaseScreen.a11y("test-LOGIN")
    ERROR = BaseScreen.a11y("test-Error message")

    def wait_until_shown(self):
        self.find(self.USERNAME)
        return self

    def login(self, username: str, password: str):
        self.log.info("Logging in as %s", username or "<empty>")
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.tap(self.LOGIN)

    def error_text(self) -> str:
        """Waits until the error banner has text, then returns it."""
        container = self.find(self.ERROR)

        def _text(_driver):
            texts = [t.text for t in container.find_elements("xpath", ".//*") if t.text]
            return " ".join(texts) or container.text or False

        return self.wait.until(_text)
