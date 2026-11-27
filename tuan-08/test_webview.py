import json

from webview_helpers import (
    GO, HOME_TITLE, HOME_URL, NATIVE, PACKAGE, SELECTION, URL_INPUT, open_selenium_home, open_downloads,
    switch_to_native, click_native, visible, wait,
)


def test_w8_tc01_open_selenium_home(android, evidence_dir):
    """Vân Anh–Ánh Nguyệt: mở WebView và kiểm tra context, title, URL."""
    driver = android
    state = open_selenium_home(driver)
    assert driver.current_context == 'WEBVIEW_' + PACKAGE
    assert driver.title == HOME_TITLE
    assert driver.current_url == HOME_URL
    assert driver.save_screenshot(str(evidence_dir / 'home.png'))
    (evidence_dir / 'result.json').write_text(
        json.dumps({'status': 'PASS', 'session_id': driver.session_id, 'home': state}, ensure_ascii=False, indent=2),
        encoding='utf-8')
    print(f'PASS W8-TC01: {state}', flush=True)


def test_w8_tc02_downloads_link(android, evidence_dir):
    """Thanh Hiền–Khôi Nguyên: nhấn liên kết HTML và kiểm tra trang Downloads."""
    driver = android
    home = open_selenium_home(driver)
    after = open_downloads(driver)
    assert driver.save_screenshot(str(evidence_dir / 'downloads.png'))
    (evidence_dir / 'result.json').write_text(
        json.dumps({'status': 'PASS', 'session_id': driver.session_id, 'home': home, 'downloads': after},
                   ensure_ascii=False, indent=2), encoding='utf-8')
    print(f'PASS W8-TC02: {after}', flush=True)


def test_w8_tc03_return_to_native_products(android, evidence_dir):
    driver = android
    result = {'status': 'FAIL', 'session_id': driver.session_id}

    def save(name):
        suffix = 'html' if driver.current_context != NATIVE else 'xml'
        (evidence_dir / f'{name}.{suffix}').write_text(driver.page_source, encoding='utf-8')
        driver.save_screenshot(str(evidence_dir / f'{name}.png'))

    try:
        # Đây là setup độc lập của TC03, không gọi test TC01.
        result['before'] = open_selenium_home(driver)
        session_id = driver.session_id
        save('01-webview-home')
        print('1. Switch WebView -> NATIVE_APP', flush=True)
        switch_to_native(driver)
        assert driver.current_context == NATIVE
        result['native_after_switch'] = driver.current_context
        save('02-native-before-back')

        print('2. Android Back -> WEBVIEW SELECTION', flush=True)
        driver.back()
        assert wait(driver).until(lambda d: visible(d, SELECTION) and visible(d, URL_INPUT) and visible(d, GO)), 'Back không về màn hình chọn WebView'
        assert driver.current_context == NATIVE
        save('03-webview-selection')

        print('3. Menu -> ALL ITEMS -> PRODUCTS', flush=True)
        click_native(driver, 'test-Menu')
        assert wait(driver).until(lambda d: visible(d, 'test-ALL ITEMS'))
        click_native(driver, 'test-ALL ITEMS')
        markers = ('test-Close', 'test-ALL ITEMS', 'test-LOGOUT')
        assert wait(driver).until(lambda d: visible(d, 'test-PRODUCTS') and all(not visible(d, m) for m in markers)), 'PRODUCTS chưa hiện hoặc Menu còn mở'
        assert driver.current_context == NATIVE
        assert driver.current_package == PACKAGE, 'Đã rời Swag Labs'
        assert driver.session_id == session_id, 'Session thay đổi ngoài ý muốn'
        save('04-products')
        result.update(status='PASS', final_context=driver.current_context,
                      final_package=driver.current_package, session_unchanged=True)
        print('PASS W8-TC03: native, Back, PRODUCTS, same session.', flush=True)
    except Exception as error:
        result['error'] = repr(error)
        raise
    finally:
        (evidence_dir / 'result.json').write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding='utf-8')
