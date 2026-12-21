from screens.base_screen import BaseScreen


class ProductsScreen(BaseScreen):
    CART = BaseScreen.a11y("test-Cart")
    ADD_TO_CART = BaseScreen.a11y("test-ADD TO CART")
    MENU = BaseScreen.a11y("test-Menu")
    LOGOUT = BaseScreen.a11y("test-LOGOUT")

    def is_loaded(self) -> bool:
        return self.is_visible(self.CART, timeout=15)

    def add_first_item_to_cart(self):
        self.tap(self.ADD_TO_CART)

    def cart_count(self) -> str:
        badge = self.find(self.CART).find_elements("xpath", ".//android.widget.TextView")
        return badge[0].text if badge else "0"

    def open_cart(self):
        self.tap(self.CART)

    def logout(self):
        self.tap(self.MENU)
        self.tap(self.LOGOUT)
