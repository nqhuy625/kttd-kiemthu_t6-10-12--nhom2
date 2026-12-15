from pages.locators import WebViewLocators
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.menu_page import MenuPage
from pages.products_page import PACKAGE

HOME_INPUT = 'https://www.selenium.dev'
HOME_URL = HOME_INPUT + '/'
HOME_TITLE = 'Selenium'
DOWNLOADS_URL = 'https://www.selenium.dev/downloads/'
DOWNLOADS_TITLE = 'Downloads | Selenium'
NATIVE = 'NATIVE_APP'
WEB_CONTEXT = 'WEBVIEW_' + PACKAGE


class WebViewPage(MenuPage, WebViewLocators):

    def switch_to_native(self):
        self.driver.switch_to.context(NATIVE)
        assert self.driver.current_context == NATIVE, 'Chưa chuyển được về native'

    def on_selection(self):
        return all(self.visible(x) for x in (self.SELECTION, self.URL_INPUT, self.GO))

    def open_selenium_home(self):
        self.switch_to_native()
        self.ensure_products()
        self.go_webview()
        entry = self.wait.until(EC.visibility_of_element_located(self.URL_INPUT))
        assert self.visible(self.SELECTION)
        entry.clear()
        entry.send_keys(HOME_INPUT)
        self.click(self.GO)

        def web_context(d):
            found = [c for c in d.contexts if c.startswith('WEBVIEW_') and PACKAGE in c]
            assert len(found) <= 1, f'Nhiều WebView cùng app: {found}'
            return found[0] if found else False

        target = self.wait_long().until(web_context, 'Không thấy WebView của Swag Labs')
        self.driver.switch_to.context(target)
        assert self.driver.current_context == target
        self.wait_long().until(lambda d: d.title == HOME_TITLE and d.current_url == HOME_URL,
                            'Trang chủ Selenium chưa tải đúng title/URL')

    def open_downloads(self):
        link = (By.LINK_TEXT, 'Downloads')
        links = self.driver.find_elements(*link)
        if not any(e.is_displayed() and e.is_enabled() for e in links):
            # Màn hình hẹp: navbar thu gọn sau nút hamburger.
            self.click((By.CSS_SELECTOR, 'button.navbar-toggler'))
        self.click(link)
        self.wait.until(EC.url_to_be(DOWNLOADS_URL), 'Chưa tới URL Downloads')
        self.wait.until(EC.title_is(DOWNLOADS_TITLE), 'Title Downloads chưa đúng')
