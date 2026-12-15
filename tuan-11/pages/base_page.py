
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException
)


class BasePage:
    def __init__(self, driver):
        # Nhận driver từ fixture, không tự tạo Appium session
        self.driver = driver

        # Chờ tối đa 30 giây, bỏ qua một số lỗi phần tử tạm thời
        self.wait = WebDriverWait(
            driver,
            30,
            ignored_exceptions=(
                NoSuchElementException,
                StaleElementReferenceException
            )
        )

    def wait_visible(self, locator):
        """Chờ phần tử hiển thị."""
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def click(self, locator):
        """Chờ phần tử có thể click rồi thực hiện click."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.click()
        return element

    def type_text(self, locator, value):
        """Nhập dữ liệu vào ô nhập."""
        element = self.wait.until(
            EC.element_to_be_clickable(locator)
        )
        element.clear()
        element.send_keys(value)
        return element

    def get_text(self, locator):
        """Lấy nội dung văn bản của phần tử."""
        element = self.wait_visible(locator)
        return element.text
