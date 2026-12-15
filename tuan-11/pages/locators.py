
from appium.webdriver.common.appiumby import AppiumBy


class LoginLocators:
    # Login screen
    USERNAME = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")

    # Products screen
    PRODUCTS = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")

    # Menu and logout
    MENU = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    LOGOUT = (AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT")


def aid(value):
    return AppiumBy.ACCESSIBILITY_ID, value


class ProductsLocators:
    TITLE = (AppiumBy.XPATH, '//android.widget.TextView[@text="PRODUCTS"]')
    PRODUCTS = aid('test-PRODUCTS')
    TOGGLE = aid('test-Toggle')
    ITEM = aid('test-Item')
    ITEM_TITLE = aid('test-Item title')
    PRICE = aid('test-Price')
    USERNAME = aid('test-Username')
    CLOSE = aid('test-Close')


class MenuLocators:
    OPEN = aid('test-Menu')
    ALL_ITEMS = aid('test-ALL ITEMS')
    LOGOUT = aid('test-LOGOUT')
    WEBVIEW = aid('test-WEBVIEW')


class WebViewLocators:
    SELECTION = aid('test-WEBVIEW SELECTION')
    URL_INPUT = aid('test-enter a https url here...')
    GO = aid('test-GO TO SITE')


class CheckoutLocators:
    FIRST_NAME = aid("test-First Name")
    TITLE = (AppiumBy.XPATH, '//*[@text="CHECKOUT: INFORMATION"]')
