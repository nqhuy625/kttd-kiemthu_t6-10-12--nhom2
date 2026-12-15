"""Chuyển từ demo Menu tuần 6."""
from pages.menu_page import MenuPage
from pages.products_page import PACKAGE


def test_w6_menu_open_and_back(driver):
    page = MenuPage(driver)
    session_id = driver.session_id
    assert session_id
    assert driver.capabilities.get('platformName', '').lower() == 'android'
    page.ensure_products()

    page.open()
    assert page.wait_open(), 'Menu chưa mở đủ'
    driver.back()
    assert page.wait_closed_on_products(), 'Back chưa đóng Menu và trở về PRODUCTS'
    assert driver.current_package == PACKAGE
    assert driver.session_id == session_id
