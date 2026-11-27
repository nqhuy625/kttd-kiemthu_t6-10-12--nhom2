"""Tuần 7 A4: TC01 Grid → List, TC02 List → Grid, TC03 nhấn nhầm PRODUCTS.

TC01 tích hợp bài Vân Anh và Ánh Nguyệt; TC02 tích hợp bài Thanh Hiền.
Phần hình học phân công Khôi Nguyên được bổ sung theo yêu cầu của Huy.
Huy dùng chung phần session, đo bố cục và chuẩn bị dữ liệu cho ba test.
"""
import json
import os
import sys
import time
from pathlib import Path

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

for stream in (sys.stdout, sys.stderr):
    if hasattr(stream, 'reconfigure'):
        stream.reconfigure(encoding='utf-8')

SERVER = 'http://127.0.0.1:4723'
PACKAGE = 'com.swaglabsmobileapp'
TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="PRODUCTS"]')
PRODUCTS = (AppiumBy.ACCESSIBILITY_ID, 'test-PRODUCTS')
TOGGLE = (AppiumBy.ACCESSIBILITY_ID, 'test-Toggle')
TARGETS = ('Sauce Labs Backpack', 'Sauce Labs Bike Light')


def visible(driver, locator):
    return any(e.is_displayed() for e in driver.find_elements(*locator))


def snapshot(driver):
    """Đọc các thẻ mới mỗi lần; thiếu dữ liệu trả UNKNOWN, không tự nhận PASS."""
    area = driver.find_element(*PRODUCTS)
    area_width = area.size['width']
    cards = []
    for card in area.find_elements(AppiumBy.ACCESSIBILITY_ID, 'test-Item'):
        if not card.is_displayed():
            continue
        names = card.find_elements(AppiumBy.ACCESSIBILITY_ID, 'test-Item title')
        prices = card.find_elements(AppiumBy.ACCESSIBILITY_ID, 'test-Price')
        if not names or not prices or not names[0].is_displayed() or not prices[0].is_displayed():
            continue
        cards.append({'name': names[0].text, 'price': prices[0].text,
                      'location': card.location, 'size': card.size})
    cards.sort(key=lambda c: (c['location']['y'], c['location']['x']))
    data = {c['name']: c['price'] for c in cards}
    mode = 'UNKNOWN'
    if len(cards) >= 2 and tuple(c['name'] for c in cards[:2]) == TARGETS:
        a, b = cards[:2]
        dx = abs(a['location']['x'] - b['location']['x'])
        dy = abs(a['location']['y'] - b['location']['y'])
        narrow = all(c['size']['width'] < area_width * .65 for c in (a, b))
        wide = all(c['size']['width'] > area_width * .8 for c in (a, b))
        if dy <= 10 and dx > area_width * .25 and narrow:
            mode = 'GRID'
        elif dx <= 10 and b['location']['y'] >= a['location']['y'] + a['size']['height'] - 10 and wide:
            mode = 'LIST'
    return {'mode': mode, 'area_width': area_width,
            'data': {k: data[k] for k in TARGETS if k in data}, 'cards': cards}


def wait_snapshot(driver, mode=None):
    def ready(d):
        state = snapshot(d)
        return state if state['mode'] in ('GRID', 'LIST') and (mode is None or state['mode'] == mode) else False
    return WebDriverWait(driver, 30, ignored_exceptions=(NoSuchElementException, StaleElementReferenceException)).until(ready)


@pytest.fixture
def android():
    options = UiAutomator2Options().load_capabilities({
        'platformName': 'Android', 'appium:automationName': 'UiAutomator2',
        'appium:deviceName': 'A4_API33', 'appium:udid': os.environ.get('ANDROID_UDID', 'emulator-5554'),
        'appium:appPackage': PACKAGE, 'appium:appActivity': '.SplashActivity',
        'appium:appWaitActivity': '.MainActivity', 'appium:noReset': True,
        'appium:forceAppLaunch': True,
        'appium:newCommandTimeout': 180, 'appium:adbExecTimeout': 120000,
        'appium:uiautomator2ServerLaunchTimeout': 120000,
    })
    driver = webdriver.Remote(os.environ.get('APPIUM_SERVER', SERVER), options=options)
    print(f'\nSESSION: {driver.session_id}', flush=True)
    try:
        yield driver
    finally:
        driver.quit()
        print('Session closed.', flush=True)


def scroll_to_top(driver):
    area = driver.find_element(*PRODUCTS).rect
    for _ in range(12):
        more = driver.execute_script('mobile: scrollGesture', {
            'left': area['x'] + 40, 'top': area['y'] + int(area['height'] * .15),
            'width': area['width'] - 80, 'height': int(area['height'] * .65),
            'direction': 'up', 'percent': .7})
        if not more:
            return
    raise AssertionError('Không đưa được danh sách về đầu sau 12 lần cuộn')


def prepare_grid(driver):
    wait = WebDriverWait(driver, 30, ignored_exceptions=(NoSuchElementException, StaleElementReferenceException))
    username = (AppiumBy.ACCESSIBILITY_ID, 'test-Username')
    wait.until(lambda d: visible(d, username) or visible(d, PRODUCTS))
    if visible(driver, username):
        for aid, text in [('test-Username', 'standard_user'), ('test-Password', 'secret_sauce')]:
            def enter(d, aid=aid, text=text):
                element = d.find_element(AppiumBy.ACCESSIBILITY_ID, aid)
                if not element.is_displayed():
                    return False
                element.clear()
                element.send_keys(text)
                return True
            wait.until(enter)
        wait.until(EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, 'test-LOGIN'))).click()
    close = (AppiumBy.ACCESSIBILITY_ID, 'test-Close')
    if visible(driver, close):
        driver.find_element(*close).click()
        wait.until(lambda d: not visible(d, close))
    wait.until(EC.visibility_of_element_located(PRODUCTS))
    # Trở về đầu danh sách bằng gesture, không reset hoặc xóa dữ liệu.
    scroll_to_top(driver)
    wait.until(EC.presence_of_all_elements_located((AppiumBy.ACCESSIBILITY_ID, 'test-Item')))
    current = wait_snapshot(driver)
    print('Setup layout:', current['mode'], flush=True)
    if current['mode'] == 'LIST':
        wait.until(EC.element_to_be_clickable(TOGGLE)).click()
    return wait_snapshot(driver, 'GRID')


def collect_catalog(driver):
    """Giữ kiểm tra đủ 6 sản phẩm trong bài Vân Anh, ghép theo tên và giá."""
    scroll_to_top(driver)
    catalog = {}
    area = driver.find_element(*PRODUCTS).rect
    wait = WebDriverWait(driver, 30, ignored_exceptions=(
        NoSuchElementException, StaleElementReferenceException))

    def read_visible(d):
        rows = {}
        for card in d.find_element(*PRODUCTS).find_elements(AppiumBy.ACCESSIBILITY_ID, 'test-Item'):
            names = card.find_elements(AppiumBy.ACCESSIBILITY_ID, 'test-Item title')
            prices = card.find_elements(AppiumBy.ACCESSIBILITY_ID, 'test-Price')
            if names and prices and names[0].is_displayed() and prices[0].is_displayed():
                name, price = names[0].text.strip(), prices[0].text.strip()
                if name and price:
                    rows[name] = price
        return rows or False

    for _ in range(12):
        catalog.update(wait.until(read_visible))
        more = driver.execute_script('mobile: scrollGesture', {
            'left': area['x'] + 40, 'top': area['y'] + int(area['height'] * .15),
            'width': area['width'] - 80, 'height': int(area['height'] * .65),
            'direction': 'down', 'percent': .7})
        if not more:
            catalog.update(wait.until(read_visible))
            break
    assert len(catalog) == 6, f'Chỉ đọc được {len(catalog)}/6 sản phẩm: {catalog}'
    scroll_to_top(driver)
    return catalog


def check_transition(driver, start_mode, target_mode, out):
    out.mkdir(parents=True, exist_ok=True)
    report = {'status': 'FAIL', 'session_id': driver.session_id}
    try:
        prepare_grid(driver)
        if start_mode == 'LIST':
            WebDriverWait(driver, 30).until(EC.element_to_be_clickable(TOGGLE)).click()
        before = wait_snapshot(driver, start_mode)
        baseline = collect_catalog(driver)
        assert baseline['Sauce Labs Backpack'] == '$29.99'
        assert baseline['Sauce Labs Bike Light'] == '$9.99'
        before = wait_snapshot(driver, start_mode)
        report.update(before=before, catalog_before=baseline)
        assert driver.save_screenshot(str(out / '01-before.png'))
        print(f'BEFORE: {start_mode}, {baseline}', flush=True)

        WebDriverWait(driver, 30).until(EC.element_to_be_clickable(TOGGLE)).click()
        after = wait_snapshot(driver, target_mode)
        assert after['data'] == before['data'], 'Dữ liệu hai thẻ đầu thay đổi'
        if start_mode == 'LIST':
            # Phần kiểm chứng hình học của TC02: đo lại thẻ mới sau Toggle.
            first, second = after['cards'][:2]
            assert abs(first['location']['y'] - second['location']['y']) <= 10
            assert abs(first['location']['x'] - second['location']['x']) > after['area_width'] * .25
            for old_card, new_card in zip(before['cards'][:2], after['cards'][:2]):
                assert old_card['name'] == new_card['name']
                assert new_card['size']['width'] < after['area_width'] * .65
                assert new_card['size']['width'] < old_card['size']['width']
            print('TC02 geometry: LIST -> GRID; thẻ cùng hàng, khác cột, chiều rộng giảm.', flush=True)
            print(f'Before cards: {before["cards"][:2]}\nAfter cards: {after["cards"][:2]}', flush=True)
        catalog_after = collect_catalog(driver)
        assert catalog_after == baseline, 'Tên/giá toàn bộ sản phẩm đã thay đổi'
        assert visible(driver, TITLE) and visible(driver, PRODUCTS)
        assert driver.current_package == PACKAGE
        assert wait_snapshot(driver, target_mode)['data'] == before['data']
        assert driver.save_screenshot(str(out / '02-after.png'))
        report.update(status='PASS', after=after, catalog_after=catalog_after)
        print(f'PASS: {start_mode} -> {target_mode}, đủ 6 sản phẩm, dữ liệu giữ nguyên.', flush=True)
    except Exception as error:
        report['error'] = repr(error)
        try:
            driver.save_screenshot(str(out / 'failure.png'))
        except Exception as capture_error:
            report['capture_error'] = repr(capture_error)
        raise
    finally:
        (out / 'result.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(f'Evidence: {out}', flush=True)


def test_tc01_grid_to_list(android):
    out = Path(__file__).resolve().parents[1] / 'build' / 'week07-integration' / time.strftime('%Y%m%d-%H%M%S') / 'tc01'
    check_transition(android, 'GRID', 'LIST', out)


def test_tc02_list_to_grid(android):
    out = Path(__file__).resolve().parents[1] / 'build' / 'week07-integration' / time.strftime('%Y%m%d-%H%M%S') / 'tc02'
    check_transition(android, 'LIST', 'GRID', out)


def test_tc03_wrong_tap_does_not_toggle(android):
    driver = android
    out = Path(os.environ.get('TC03_EVIDENCE_DIR', str(Path(__file__).resolve().parents[1] / 'build' / 'week07-tc03' / time.strftime('%Y%m%d-%H%M%S'))))
    out.mkdir(parents=True, exist_ok=True)
    report = {'status': 'FAIL', 'session_id': driver.session_id, 'samples': []}

    def save(name):
        (out / f'{name}.xml').write_text(driver.page_source, encoding='utf-8')
        driver.save_screenshot(str(out / f'{name}.png'))

    try:
        before = prepare_grid(driver)
        report['before'] = before
        assert len(before['data']) == 2, 'Chưa đủ hai sản phẩm đối chiếu'
        save('01-grid-before')
        title = WebDriverWait(driver, 30, ignored_exceptions=(StaleElementReferenceException,)).until(EC.visibility_of_element_located(TITLE))
        assert title.is_displayed() and title.get_attribute('clickable') == 'false'
        bounds = title.rect
        x, y = bounds['x'] + bounds['width'] // 2, bounds['y'] + bounds['height'] // 2
        toggle = driver.find_element(*TOGGLE).rect
        assert not (toggle['x'] <= x <= toggle['x'] + toggle['width'] and toggle['y'] <= y <= toggle['y'] + toggle['height'])
        print(f'TC03: tap PRODUCTS ({x}, {y}); baseline={before["data"]}', flush=True)
        driver.execute_script('mobile: clickGesture', {'x': x, 'y': y})
        start = time.monotonic()

        def unchanged(d):
            # Không bỏ qua lỗi đọc, stale, assertion hoặc timeout trong giai đoạn này.
            state = snapshot(d)
            assert state['mode'] == 'GRID', f'Bố cục sau tap nhầm: {state["mode"]}'
            assert state['data'] == before['data'], 'Tên/giá đã thay đổi hoặc thiếu'
            assert visible(d, TITLE) and visible(d, PRODUCTS), 'Không còn PRODUCTS'
            assert d.current_package == PACKAGE, 'Đã rời Swag Labs'
            elapsed = time.monotonic() - start
            report['samples'].append({'elapsed': elapsed, 'state': state})
            return elapsed >= 3 and len(report['samples']) >= 2

        WebDriverWait(driver, 20, poll_frequency=.25).until(unchanged)
        report['observation_seconds'] = time.monotonic() - start
        print(f'PASS: nhấn nhầm giữ GRID và dữ liệu; {len(report["samples"])} mẫu / {report["observation_seconds"]:.2f}s', flush=True)
        save('02-grid-after-wrong-tap')
        WebDriverWait(driver, 30).until(EC.element_to_be_clickable(TOGGLE)).click()
        after = wait_snapshot(driver, 'LIST')
        assert after['data'] == before['data']
        assert visible(driver, PRODUCTS) and driver.current_package == PACKAGE
        report['after_real_toggle'] = after
        save('03-list-after-real-toggle')
        report['status'] = 'PASS'
        print('PASS TC03: nhấn nhầm không Toggle; Toggle thật chuyển LIST.', flush=True)
    except Exception as error:
        report['error'] = repr(error)
        try:
            save('failure')
        except Exception as evidence_error:
            report['evidence_error'] = repr(evidence_error)
        raise
    finally:
        (out / 'result.json').write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding='utf-8')
        print(f'Evidence: {out}', flush=True)
