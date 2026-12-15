
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage
from pages.locators import LoginLocators


class LoginPage(BasePage):

    # 1. Thao tac dang nhap
    def enter_username(self, username):
        self.type_text(LoginLocators.USERNAME, username)

    def enter_password(self, password):
        self.type_text(LoginLocators.PASSWORD, password)

    def click_login(self):
        self.click(LoginLocators.LOGIN_BUTTON)

    def login(self, username, password):
        self.enter_username(username)
        self.enter_password(password)
        self.click_login()

    # 2. Thao tac ban phim
    def press_tab(self):
        self.driver.press_keycode(AndroidKey.TAB)

        print("\n===== SAU KHI NHAN TAB =====")
        print("Username:", self.is_username_focused())
        print("Password:", self.is_password_focused())

    def press_enter(self):
        self.driver.press_keycode(AndroidKey.ENTER)

    # 3. Kiem tra focus
    def is_username_focused(self):
        element = self.wait_visible(LoginLocators.USERNAME)
        return element.get_attribute("focused") == "true"

    def is_password_focused(self):
        element = self.wait_visible(LoginLocators.PASSWORD)
        return element.get_attribute("focused") == "true"

    # 4. Kiem tra ban phim
    def is_keyboard_shown(self):
        return self.driver.is_keyboard_shown()

    def wait_keyboard_hidden(self):
        return self.wait.until(
            lambda driver: not driver.is_keyboard_shown()
        )

    # 5. Kiem tra man hinh
    def get_username(self):
        element = self.wait_visible(LoginLocators.USERNAME)
        return element.text

    def is_login_displayed(self):
        return self.wait_visible(
            LoginLocators.LOGIN_BUTTON
        ).is_displayed()

    def is_products_displayed(self):
        elements = self.driver.find_elements(
            *LoginLocators.PRODUCTS
        )
        return any(element.is_displayed() for element in elements)

    # 6. Chuan bi man hinh LOGIN
    def prepare_login_screen(self):
        self.wait.until(
            EC.any_of(
                EC.visibility_of_element_located(
                    LoginLocators.USERNAME
                ),
                EC.visibility_of_element_located(
                    LoginLocators.PRODUCTS
                )
            )
        )

        if self.is_products_displayed():
            self.click(LoginLocators.MENU)
            self.click(LoginLocators.LOGOUT)

        self.wait_visible(LoginLocators.USERNAME)

    # 7. Nhap du lieu vao o dang nhap
    def enter_focused(self, locator, value):
        element = self.wait.until(
            lambda driver: (
                driver.find_element(*locator)
                if driver.find_element(*locator).is_displayed()
                else False
            )
        )

        element.click()
        element.clear()
        element.send_keys(value)

        self.wait.until(
            lambda driver:
                driver.find_element(*locator)
                .get_attribute("focused") == "true"
        )

        self.wait.until(
            lambda driver: driver.is_keyboard_shown()
        )
