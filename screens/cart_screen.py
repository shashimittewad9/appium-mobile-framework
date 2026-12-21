from screens.base_screen import BaseScreen


class CartScreen(BaseScreen):
    CONTENT = BaseScreen.a11y("test-Cart Content")
    ITEM = BaseScreen.a11y("test-Item")
    REMOVE = BaseScreen.a11y("test-REMOVE")
    CHECKOUT = BaseScreen.a11y("test-CHECKOUT")
    CONTINUE_SHOPPING = BaseScreen.a11y("test-CONTINUE SHOPPING")

    def wait_until_shown(self):
        self.find(self.CONTENT)
        return self

    def item_count(self) -> int:
        return len(self.driver.find_elements(*self.ITEM))

    def remove_first_item(self):
        self.log.info("Removing the first cart item")
        self.tap(self.REMOVE)

    def checkout(self):
        self.scroll_to(self.CHECKOUT).click()
