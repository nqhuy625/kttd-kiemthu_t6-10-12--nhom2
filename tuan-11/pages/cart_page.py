"""Page Object cho giỏ hàng và luồng mở CHECKOUT: INFORMATION."""

from pages.base_page import BasePage
from pages.locators import aid
from pages.login_page import LoginPage
from selenium.webdriver.support import expected_conditions as EC

PACKAGE = "com.swaglabsmobileapp"


class CartPage(BasePage):
    def __init__(self, driver, wait):
        super().__init__(driver)
        self.wait = wait

    def _click(self, accessibility_id):
        self.wait.until(EC.element_to_be_clickable(aid(accessibility_id))).click()

    def _visible(self, accessibility_id):
        return self.wait.until(EC.visibility_of_element_located(aid(accessibility_id)))

    def ensure_logged_in(self):
        username = aid("test-Username")
        products = aid("test-PRODUCTS")
        self.wait.until(EC.any_of(
            EC.visibility_of_element_located(username),
            EC.visibility_of_element_located(products),
        ))

        if self.driver.find_elements(*username):
            LoginPage(self.driver).login("standard_user", "secret_sauce")

        self._visible("test-PRODUCTS")

    def open_cart_with_product(self):
        """Đảm bảo giỏ có ít nhất một sản phẩm và mở màn hình Cart."""
        self.ensure_logged_in()
        self._click("test-Cart")
        self._visible("test-Cart Content")

        if not self.driver.find_elements(*aid("test-Item")):
            self._click("test-CONTINUE SHOPPING")
            self._visible("test-PRODUCTS")
            self._click("test-ADD TO CART")
            self._click("test-Cart")
            self._visible("test-Cart Content")

        self._visible("test-Item")
        return self

    def open_checkout_information(self):
        self.open_cart_with_product()
        self._click("test-CHECKOUT")
        # Chờ tiêu đề CHECKOUT được xác nhận bởi CheckoutPage.
        from pages.checkout_page import CheckoutPage
        checkout = CheckoutPage(self.driver, self.wait)
        checkout.wait_until_open()
        return checkout
