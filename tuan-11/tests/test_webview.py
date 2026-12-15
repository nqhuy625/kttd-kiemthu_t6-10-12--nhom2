"""Ba test WebView của tuần 8."""
import pytest

from pages import webview_page as w
from pages.products_page import PACKAGE


@pytest.fixture
def page(driver):
    view = w.WebViewPage(driver)
    yield view
    view.switch_to_native()


def test_w8_tc01_open_selenium_home(page):
    page.open_selenium_home()
    assert page.driver.current_context == w.WEB_CONTEXT
    assert page.driver.title == w.HOME_TITLE
    assert page.driver.current_url == w.HOME_URL


def test_w8_tc02_downloads_link(page):
    page.open_selenium_home()
    page.open_downloads()
    assert page.driver.current_url == w.DOWNLOADS_URL
    assert page.driver.title == w.DOWNLOADS_TITLE
    assert page.driver.current_context == w.WEB_CONTEXT


def test_w8_tc03_return_to_native_products(page):
    driver = page.driver
    page.open_selenium_home()
    session_id = driver.session_id
    page.switch_to_native()
    driver.back()
    assert page.wait.until(lambda d: page.on_selection()), 'Back không về màn chọn WebView'
    assert driver.current_context == w.NATIVE

    page.go_all_items()
    assert page.wait_closed_on_products(), 'PRODUCTS chưa hiện hoặc Menu còn mở'
    assert driver.current_context == w.NATIVE
    assert driver.current_package == PACKAGE
    assert driver.session_id == session_id
