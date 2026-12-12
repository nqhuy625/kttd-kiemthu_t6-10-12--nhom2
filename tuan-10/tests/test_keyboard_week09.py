"""Week 9 keyboard scenarios reused for testing two AVDs."""

import json

from appium.webdriver.common.appiumby import AppiumBy
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.common.exceptions import StaleElementReferenceException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

PACKAGE = 'com.swaglabsmobileapp'
FIRST_NAME = 'test-First Name'
CHECKOUT_TITLE = (AppiumBy.XPATH, '//*[@text="CHECKOUT: INFORMATION"]')


def aid(value):
    return AppiumBy.ACCESSIBILITY_ID, value


def prepare_checkout(driver, wait):
    def click(value):
        wait.until(EC.element_to_be_clickable(aid(value))).click()

    def visible(value):
        return wait.until(EC.visibility_of_element_located(aid(value)))

    wait.until(EC.any_of(EC.visibility_of_element_located(aid('test-Username')),
                         EC.visibility_of_element_located(aid('test-PRODUCTS'))))
    if driver.find_elements(*aid('test-Username')):
        for field_id, value in [('test-Username', 'standard_user'), ('test-Password', 'secret_sauce')]:
            field = visible(field_id)
            field.clear()
            field.send_keys(value)
        click('test-LOGIN')
    visible('test-PRODUCTS')
    click('test-Cart')
    visible('test-Cart Content')
    if not driver.find_elements(*aid('test-Item')):
        click('test-CONTINUE SHOPPING')
        visible('test-PRODUCTS')
        click('test-ADD TO CART')
        click('test-Cart')
        visible('test-Cart Content')
        visible('test-Item')
    click('test-CHECKOUT')
    wait.until(EC.visibility_of_element_located(CHECKOUT_TITLE))


def test_w9_kb02_back_hides_checkout_keyboard(driver, evidence_dir):
    wait = WebDriverWait(driver, 30, ignored_exceptions=(StaleElementReferenceException,))
    result = {'status': 'FAIL', 'session_id': driver.session_id}

    def save(name):
        (evidence_dir / f'{name}.xml').write_text(driver.page_source, encoding='utf-8')
        assert driver.save_screenshot(str(evidence_dir / f'{name}.png'))

    try:
        prepare_checkout(driver, wait)
        first_name = wait.until(EC.element_to_be_clickable(aid(FIRST_NAME)))
        first_name.click()
        wait.until(lambda d: d.is_keyboard_shown(), 'Checkout keyboard did not open')
        first_name.clear()
        first_name.send_keys('Huy')
        before = wait.until(lambda d: d.find_element(*aid(FIRST_NAME)).text == 'Huy')
        assert before
        save('01-before-back')
        assert driver.is_keyboard_shown(), 'Keyboard must be visible when sending BACK'
        result.update(keyboard_before=True, first_name_before='Huy')
        print('BEFORE: keyboard=True, First Name=Huy', flush=True)

        # Gửi đúng một phím. Điều kiện chờ bên dưới chỉ đọc trạng thái.
        driver.press_keycode(AndroidKey.BACK)
        wait.until(lambda d: not d.is_keyboard_shown(), 'BACK did not hide the keyboard')
        wait.until(EC.visibility_of_element_located(CHECKOUT_TITLE))
        after = wait.until(EC.visibility_of_element_located(aid(FIRST_NAME))).text
        assert after == result['first_name_before'], f'First Name changed: {after!r}'
        assert driver.current_package == PACKAGE, 'BACK left Swag Labs'
        assert not driver.is_keyboard_shown(), 'Keyboard reappeared after BACK'
        save('02-after-back')
        result.update(status='PASS', keyboard_after=False, first_name_after=after,
                      screen='CHECKOUT: INFORMATION', package=driver.current_package)
        print('PASS W9-KB02: keyboard=False, CHECKOUT: INFORMATION, First Name=Huy', flush=True)
    except Exception as error:
        result['error'] = repr(error)
        try:
            save('failure')
        except Exception as capture_error:
            result['capture_error'] = repr(capture_error)
        raise
    finally:
        (evidence_dir / 'result.json').write_text(json.dumps(result, indent=2), encoding='utf-8')
        print(f'Evidence: {evidence_dir}', flush=True)


def prepare_login(driver, wait):
    username = aid('test-Username')
    products = aid('test-PRODUCTS')
    wait.until(EC.any_of(EC.visibility_of_element_located(username),
                         EC.visibility_of_element_located(products)))
    if driver.find_elements(*products):
        wait.until(EC.element_to_be_clickable(aid('test-Menu'))).click()
        wait.until(EC.element_to_be_clickable(aid('test-LOGOUT'))).click()
    wait.until(EC.visibility_of_element_located(username))


def enter_focused(driver, wait, field_id, value):
    locator = aid(field_id)
    field = wait.until(EC.element_to_be_clickable(locator))
    field.click()
    field.clear()
    field.send_keys(value)
    wait.until(lambda d: d.find_element(*locator).get_attribute('focused') == 'true')
    wait.until(lambda d: d.is_keyboard_shown())


def test_w9_kb01a_tab_moves_focus(driver, evidence_dir):
    """Van Anh: TAB moves focus from Username to Password."""
    wait = WebDriverWait(driver, 20)
    prepare_login(driver, wait)
    enter_focused(driver, wait, 'test-Username', 'standard_user')
    driver.press_keycode(AndroidKey.TAB)
    try:
        wait.until(lambda d: d.find_element(*aid('test-Password')).get_attribute('focused') == 'true',
                   'TAB did not move focus to Password')
    except TimeoutException:
        for field_id in ('test-Username', 'test-Password', 'test-LOGIN'):
            field = driver.find_element(*aid(field_id))
            print(f'After TAB: {field_id} focused={field.get_attribute("focused")}', flush=True)
        print(f'After TAB: keyboard={driver.is_keyboard_shown()}', flush=True)
        driver.save_screenshot(str(evidence_dir / 'tab-failure.png'))
        raise
    assert driver.find_element(*aid('test-Username')).text == 'standard_user'
    assert driver.find_element(*aid('test-LOGIN')).is_displayed()
    assert driver.save_screenshot(str(evidence_dir / 'after-tab.png'))


def test_w9_kb01b_enter_hides_login_keyboard(driver, evidence_dir):
    """Anh Nguyet: ENTER closes the keyboard while Login stays open."""
    wait = WebDriverWait(driver, 20)
    prepare_login(driver, wait)
    enter_focused(driver, wait, 'test-Username', 'standard_user')
    enter_focused(driver, wait, 'test-Password', 'secret_sauce')
    driver.press_keycode(AndroidKey.ENTER)
    wait.until(lambda d: not d.is_keyboard_shown(), 'ENTER did not hide the keyboard')
    wait.until(EC.visibility_of_element_located(aid('test-LOGIN')))
    assert not any(e.is_displayed() for e in driver.find_elements(*aid('test-PRODUCTS')))
    assert driver.find_element(*aid('test-Username')).text == 'standard_user'
    assert driver.save_screenshot(str(evidence_dir / 'after-enter.png'))


def test_w9_kb03_hide_checkout_keyboard(driver, evidence_dir):
    """Thanh Hien and Khoi Nguyen: hide_keyboard preserves the form."""
    wait = WebDriverWait(driver, 30)
    prepare_checkout(driver, wait)
    enter_focused(driver, wait, FIRST_NAME, 'Hien')
    assert driver.find_element(*aid(FIRST_NAME)).text == 'Hien'
    assert driver.save_screenshot(str(evidence_dir / 'before-hide.png'))
    driver.hide_keyboard()
    wait.until(lambda d: not d.is_keyboard_shown(), 'hide_keyboard did not hide the keyboard')
    wait.until(EC.visibility_of_element_located(CHECKOUT_TITLE))
    assert driver.current_package == PACKAGE
    assert driver.find_element(*aid(FIRST_NAME)).text == 'Hien'
    assert not driver.is_keyboard_shown()
    assert driver.save_screenshot(str(evidence_dir / 'after-hide.png'))
