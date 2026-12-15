"""Page Object cho màn hình CHECKOUT: INFORMATION."""

from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.locators import CheckoutLocators

FIRST_NAME = CheckoutLocators.FIRST_NAME
CHECKOUT_TITLE = CheckoutLocators.TITLE


class CheckoutPage(BasePage):
    def __init__(self, driver, wait):
        super().__init__(driver)
        self.wait = wait

    def wait_until_open(self):
        return self.wait.until(EC.visibility_of_element_located(CHECKOUT_TITLE))

    def first_name_field(self):
        return self.wait.until(EC.element_to_be_clickable(FIRST_NAME))

    def enter_first_name(self, value):
        field = self.first_name_field()
        field.click()
        field.clear()
        field.send_keys(value)
        self.wait.until(
            lambda driver: driver.find_element(*FIRST_NAME).text == value,
            message=f"First Name chưa nhận giá trị {value!r}",
        )
        return self

    def get_first_name(self):
        return self.wait.until(EC.visibility_of_element_located(FIRST_NAME)).text

    def is_open(self):
        return self.wait.until(EC.visibility_of_element_located(CHECKOUT_TITLE)).is_displayed()
