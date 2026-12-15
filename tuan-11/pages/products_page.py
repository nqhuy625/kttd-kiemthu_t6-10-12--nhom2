from pages.locators import ProductsLocators
from selenium.common.exceptions import NoSuchElementException, StaleElementReferenceException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from pages.login_page import LoginPage

PACKAGE = 'com.swaglabsmobileapp'
TARGETS = ('Sauce Labs Backpack', 'Sauce Labs Bike Light')


class ProductsPage(BasePage, ProductsLocators):

    def wait_long(self):
        """Chờ 60 giây cho lúc mở app và tải WebView."""
        return WebDriverWait(self.driver, 60, ignored_exceptions=(
            NoSuchElementException, StaleElementReferenceException))

    def visible(self, locator):
        return any(e.is_displayed() for e in self.driver.find_elements(*locator))

    def ensure_products(self):
        """Đăng nhập nếu cần, đóng Menu nếu đang mở, chờ PRODUCTS."""
        self.wait_long().until(lambda d: self.visible(self.USERNAME) or self.visible(self.PRODUCTS))
        if self.visible(self.USERNAME):
            LoginPage(self.driver).login('standard_user', 'secret_sauce')
        if self.visible(self.CLOSE):
            self.click(self.CLOSE)
            self.wait.until(lambda d: not self.visible(self.CLOSE))
        self.wait.until(EC.visibility_of_element_located(self.PRODUCTS))

    def toggle(self):
        self.click(self.TOGGLE)

    def read_card(self, card):
        names = card.find_elements(*self.ITEM_TITLE)
        prices = card.find_elements(*self.PRICE)
        if names and prices and names[0].is_displayed() and prices[0].is_displayed():
            return names[0].text.strip(), prices[0].text.strip()
        return None

    def snapshot(self):
        """Đọc bố cục hiện tại: GRID, LIST hoặc UNKNOWN."""
        area_width = self.driver.find_element(*self.PRODUCTS).size['width']
        cards = []
        for card in self.driver.find_element(*self.PRODUCTS).find_elements(*self.ITEM):
            if not card.is_displayed():
                continue
            row = self.read_card(card)
            if row:
                cards.append({'name': row[0], 'price': row[1],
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
        return {'mode': mode, 'area_width': area_width, 'cards': cards,
                'data': {k: data[k] for k in TARGETS if k in data}}

    def wait_snapshot(self, mode=None):
        def ready(d):
            state = self.snapshot()
            ok = state['mode'] in ('GRID', 'LIST') and mode in (None, state['mode'])
            return state if ok else False
        return self.wait.until(ready)

    def scroll(self, area, direction):
        return self.driver.execute_script('mobile: scrollGesture', {
            'left': area['x'] + 40, 'top': area['y'] + int(area['height'] * .15),
            'width': area['width'] - 80, 'height': int(area['height'] * .65),
            'direction': direction, 'percent': .7})

    def scroll_to_top(self):
        area = self.driver.find_element(*self.PRODUCTS).rect
        for _ in range(12):
            if not self.scroll(area, 'up'):
                return
        raise AssertionError('Không đưa được danh sách về đầu sau 12 lần cuộn')

    def collect_catalog(self):
        """Đọc đủ 6 sản phẩm (tên, giá) rồi cuộn về đầu."""
        self.scroll_to_top()
        area = self.driver.find_element(*self.PRODUCTS).rect
        catalog = {}

        def read_visible(d):
            cards = d.find_element(*self.PRODUCTS).find_elements(*self.ITEM)
            rows = [self.read_card(c) for c in cards]
            return dict(r for r in rows if r and all(r)) or False

        for _ in range(12):
            catalog.update(self.wait.until(read_visible))
            if not self.scroll(area, 'down'):
                catalog.update(self.wait.until(read_visible))
                break
        assert len(catalog) == 6, f'Chỉ đọc được {len(catalog)}/6 sản phẩm: {catalog}'
        self.scroll_to_top()
        return catalog

    def prepare(self, mode='GRID'):
        """Đưa PRODUCTS về đầu danh sách và đúng bố cục yêu cầu."""
        self.ensure_products()
        self.scroll_to_top()
        if self.wait_snapshot()['mode'] != mode:
            self.toggle()
        return self.wait_snapshot(mode)

    def tap_title_by_coordinates(self):
        """Nhấn NHẦM vào tiêu đề PRODUCTS, không phải nút Toggle."""
        title = self.wait_visible(self.TITLE)
        assert title.is_displayed() and title.get_attribute('clickable') == 'false'
        r = title.rect
        x, y = r['x'] + r['width'] // 2, r['y'] + r['height'] // 2
        t = self.driver.find_element(*self.TOGGLE).rect
        assert not (t['x'] <= x <= t['x'] + t['width'] and t['y'] <= y <= t['y'] + t['height'])
        self.driver.execute_script('mobile: clickGesture', {'x': x, 'y': y})
