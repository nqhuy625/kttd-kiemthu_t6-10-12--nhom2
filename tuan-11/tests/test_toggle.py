"""Ba test Toggle của tuần 7."""
import time

import pytest
from selenium.webdriver.support.ui import WebDriverWait

from pages.products_page import PACKAGE, ProductsPage


@pytest.mark.parametrize('start, target', [('GRID', 'LIST'), ('LIST', 'GRID')],
                         ids=['tc01_grid_to_list', 'tc02_list_to_grid'])
def test_toggle(driver, start, target):
    page = ProductsPage(driver)
    page.prepare(start)
    baseline = page.collect_catalog()
    assert baseline['Sauce Labs Backpack'] == '$29.99'
    assert baseline['Sauce Labs Bike Light'] == '$9.99'
    before = page.wait_snapshot(start)

    page.toggle()
    after = page.wait_snapshot(target)
    assert after['data'] == before['data'], 'Dữ liệu hai thẻ đầu thay đổi'
    if start == 'LIST':
        first, second = after['cards'][:2]
        assert abs(first['location']['y'] - second['location']['y']) <= 10
        assert abs(first['location']['x'] - second['location']['x']) > after['area_width'] * .25
        for old, new in zip(before['cards'][:2], after['cards'][:2]):
            assert old['name'] == new['name']
            assert new['size']['width'] < after['area_width'] * .65
            assert new['size']['width'] < old['size']['width']

    assert page.collect_catalog() == baseline, 'Tên/giá sản phẩm đã thay đổi'
    assert page.visible(page.TITLE) and page.visible(page.PRODUCTS)
    assert driver.current_package == PACKAGE
    assert page.wait_snapshot(target)['data'] == before['data']


def test_tc03_wrong_tap_does_not_toggle(driver):
    page = ProductsPage(driver)
    before = page.prepare('GRID')
    assert len(before['data']) == 2

    page.tap_title_by_coordinates()
    start = time.monotonic()
    samples = []

    def unchanged(d):
        state = page.snapshot()
        assert state['mode'] == 'GRID', f'Bố cục sau tap nhầm: {state["mode"]}'
        assert state['data'] == before['data']
        assert page.visible(page.TITLE) and page.visible(page.PRODUCTS)
        assert d.current_package == PACKAGE
        samples.append(state)
        return time.monotonic() - start >= 3 and len(samples) >= 2

    WebDriverWait(driver, 20, poll_frequency=.25).until(unchanged)

    page.toggle()
    after = page.wait_snapshot('LIST')
    assert after['data'] == before['data']
    assert page.visible(page.PRODUCTS) and driver.current_package == PACKAGE
