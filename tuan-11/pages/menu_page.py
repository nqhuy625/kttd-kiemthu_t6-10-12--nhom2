from pages.locators import MenuLocators
from pages.products_page import ProductsPage


class MenuPage(ProductsPage, MenuLocators):

    def markers(self):
        return self.CLOSE, self.ALL_ITEMS, self.LOGOUT

    def open(self):
        self.click(self.OPEN)

    def wait_open(self):
        return self.wait.until(lambda d: all(self.visible(m) for m in self.markers()))

    def wait_closed_on_products(self):
        return self.wait.until(lambda d: self.visible(self.PRODUCTS)
                                 and not any(self.visible(m) for m in self.markers()))

    def go_all_items(self):
        self.open()
        self.click(self.ALL_ITEMS)

    def go_webview(self):
        self.open()
        self.click(self.WEBVIEW)
