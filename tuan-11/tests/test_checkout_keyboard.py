"""KB02 BACK và KB03 hide_keyboard trên CHECKOUT: INFORMATION.

Chạy riêng:
    python -m pytest tests/test_checkout_keyboard.py -k kb02 -v -s
    python -m pytest tests/test_checkout_keyboard.py -k kb03 -v -s
"""

import pytest
from appium.webdriver.extensions.android.nativekey import AndroidKey
from selenium.common.exceptions import StaleElementReferenceException
from selenium.webdriver.support.ui import WebDriverWait

from pages.cart_page import PACKAGE, CartPage


@pytest.fixture
def wait(driver):
    return WebDriverWait(
        driver, 30, ignored_exceptions=(StaleElementReferenceException,)
    )


@pytest.fixture
def checkout(driver, wait):
    # Mỗi test tự mở session và tự chuẩn bị sản phẩm/checkout, không dùng state test trước.
    return CartPage(driver, wait).open_checkout_information()


def capture(driver, evidence_dir, label):
    (evidence_dir / f"{label}.xml").write_text(
        driver.page_source, encoding="utf-8"
    )
    assert driver.save_screenshot(str(evidence_dir / f"{label}.png"))


def assert_keyboard_hidden_and_checkout_kept(driver, wait, checkout, expected_name):
    wait.until(lambda d: not d.is_keyboard_shown(),
               "Bàn phím vẫn đang hiển thị")
    assert checkout.is_open(), "Không còn ở CHECKOUT: INFORMATION"
    assert driver.current_package == PACKAGE, "Đã rời ứng dụng Swag Labs"
    assert checkout.get_first_name() == expected_name, "First Name bị thay đổi"
    assert not driver.is_keyboard_shown(), "Bàn phím xuất hiện lại"


def test_kb02_back_hides_checkout_keyboard(driver, wait, checkout, evidence_dir):
    """KB02: Android BACK đóng bàn phím, giữ nguyên First Name=Huy."""
    checkout.enter_first_name("Huy")
    wait.until(lambda d: d.is_keyboard_shown(),
               "Bàn phím chưa hiện trước khi gửi BACK")
    assert driver.is_keyboard_shown(), "KB02 yêu cầu bàn phím đang hiện"
    assert checkout.get_first_name() == "Huy"
    capture(driver, evidence_dir, "kb02-before-back")

    driver.press_keycode(AndroidKey.BACK)

    assert_keyboard_hidden_and_checkout_kept(driver, wait, checkout, "Huy")
    capture(driver, evidence_dir, "kb02-after-back")
    print("PASS KB02: BACK; keyboard hidden; CHECKOUT retained; First Name=Huy")


def test_kb03_hide_keyboard_preserves_checkout(driver, wait, checkout, evidence_dir):
    """KB03: driver.hide_keyboard() đóng bàn phím, giữ nguyên First Name=Hien."""
    checkout.enter_first_name("Hien")
    wait.until(lambda d: d.is_keyboard_shown(),
               "Bàn phím chưa hiện trước khi gọi hide_keyboard")
    assert driver.is_keyboard_shown(), "KB03 yêu cầu bàn phím đang hiện"
    assert checkout.get_first_name() == "Hien"
    capture(driver, evidence_dir, "kb03-before-hide")

    driver.hide_keyboard()

    assert_keyboard_hidden_and_checkout_kept(driver, wait, checkout, "Hien")
    capture(driver, evidence_dir, "kb03-after-hide")
    print("PASS KB03: hide_keyboard(); keyboard hidden; CHECKOUT retained; First Name=Hien")
