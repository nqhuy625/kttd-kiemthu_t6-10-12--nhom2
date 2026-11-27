"""Các bước dùng chung cho ba test WebView của A4."""
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By

PACKAGE = 'com.swaglabsmobileapp'
HOME_INPUT = 'https://www.selenium.dev'
HOME_URL = HOME_INPUT + '/'
HOME_TITLE = 'Selenium'
DOWNLOADS_URL = 'https://www.selenium.dev/downloads/'
DOWNLOADS_TITLE = 'Downloads | Selenium'
NATIVE = 'NATIVE_APP'
SELECTION = 'test-WEBVIEW SELECTION'
URL_INPUT = 'test-enter a https url here...'
GO = 'test-GO TO SITE'


def aid(value):
    return AppiumBy.ACCESSIBILITY_ID, value


def wait(driver, seconds=30):
    return WebDriverWait(driver, seconds, ignored_exceptions=(NoSuchElementException, StaleElementReferenceException))


def visible(driver, value):
    return any(e.is_displayed() for e in driver.find_elements(*aid(value)))


def click_native(driver, value):
    wait(driver).until(EC.element_to_be_clickable(aid(value))).click()


def switch_to_native(driver):
    driver.switch_to.context(NATIVE)
    assert driver.current_context == NATIVE, 'Chưa chuyển được về native'


def prepare_products(driver):
    # forceAppLaunch của fixture khởi động lại app, giữ dữ liệu đã đăng nhập.
    switch_to_native(driver)
    wait(driver, 60).until(lambda d: visible(d, 'test-Username') or visible(d, 'test-PRODUCTS'))
    if visible(driver, 'test-Username'):
        for locator, value in [('test-Username', 'standard_user'), ('test-Password', 'secret_sauce')]:
            def enter(d, locator=locator, value=value):
                e = d.find_element(*aid(locator))
                if not e.is_displayed():
                    return False
                e.clear()
                e.send_keys(value)
                return True
            wait(driver).until(enter)
        click_native(driver, 'test-LOGIN')
    if visible(driver, 'test-Close'):
        click_native(driver, 'test-Close')
        wait(driver).until(lambda d: not visible(d, 'test-Close'))
    assert wait(driver).until(lambda d: visible(d, 'test-PRODUCTS'))


def open_webview_selection(driver):
    prepare_products(driver)
    click_native(driver, 'test-Menu')
    click_native(driver, 'test-WEBVIEW')
    wait(driver).until(EC.visibility_of_element_located(aid(URL_INPUT)))
    assert visible(driver, SELECTION)


def open_selenium_home(driver):
    open_webview_selection(driver)
    entry = wait(driver).until(EC.visibility_of_element_located(aid(URL_INPUT)))
    entry.clear()
    entry.send_keys(HOME_INPUT)
    click_native(driver, GO)
    contexts_seen = []

    def web_context(d):
        contexts = d.contexts
        contexts_seen.append(contexts)
        candidates = [c for c in contexts if c.startswith('WEBVIEW_') and PACKAGE in c]
        if len(candidates) > 1:
            raise AssertionError(f'Nhiều WebView cùng app; cần khảo sát để chọn đúng: {candidates}')
        return candidates[0] if candidates else False

    target = wait(driver, 60).until(web_context, 'Không thấy WebView của Swag Labs')
    driver.switch_to.context(target)
    assert driver.current_context == target
    wait(driver, 60).until(lambda d: d.title == HOME_TITLE and d.current_url == HOME_URL,
                          'Trang chủ Selenium chưa tải đúng title/URL')
    print(f'Setup WebView: {target} | {driver.title} | {driver.current_url}', flush=True)
    return {'context': target, 'title': driver.title, 'url': driver.current_url,
            'contexts_seen': contexts_seen}


def open_downloads(driver):
    """TC02: thao tác của Thanh Hiền, assertion URL/title của Khôi Nguyên."""
    link = (By.LINK_TEXT, 'Downloads')
    links = driver.find_elements(*link)
    if not any(element.is_displayed() and element.is_enabled() for element in links):
        # Trên màn hình hẹp, navbar có thể thu gọn sau nút hamburger.
        wait(driver).until(EC.element_to_be_clickable((By.CSS_SELECTOR, 'button.navbar-toggler'))).click()
    wait(driver).until(EC.element_to_be_clickable(link)).click()
    wait(driver).until(EC.url_to_be(DOWNLOADS_URL), 'Chưa tới URL Downloads')
    wait(driver).until(EC.title_is(DOWNLOADS_TITLE), 'Title Downloads chưa đúng')
    assert driver.current_url == DOWNLOADS_URL
    assert driver.title == DOWNLOADS_TITLE
    assert driver.current_context == 'WEBVIEW_' + PACKAGE
    return {'context': driver.current_context, 'title': driver.title, 'url': driver.current_url}
