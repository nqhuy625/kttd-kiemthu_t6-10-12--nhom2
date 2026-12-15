

from selenium.webdriver.support.ui import WebDriverWait

from pages.login_page import LoginPage

from pages.locators import LoginLocators





def test_kb01a_tab_moves_focus_to_password(driver):

    """KB01A: TAB moves focus from Username to Password."""



    login_page = LoginPage(driver)

    login_page.prepare_login_screen()



    # Nhap Username

    login_page.enter_focused(

        LoginLocators.USERNAME,

        "standard_user"

    )



    print("\n===== TRUOC TAB =====")

    print("Username:", login_page.is_username_focused())

    print("Password:", login_page.is_password_focused())



    # Nhan TAB mot lan

    login_page.press_tab()



    print("\n===== SAU TAB =====")

    print("Username:", login_page.is_username_focused())

    print("Password:", login_page.is_password_focused())



    # Kiem tra TAB co chuyen focus sang Password khong

    assert login_page.is_password_focused(), (

        "TAB khong chuyen focus sang Password"

    )



    assert login_page.get_username() == "standard_user"

    assert login_page.is_login_displayed()



    print("PASS: TAB chuyen focus sang Password.")





def test_kb01b_enter_hides_login_keyboard(driver):

    """KB01B: ENTER hides keyboard while Login screen stays open."""



    login_page = LoginPage(driver)

    login_page.prepare_login_screen()



    # Nhap Username

    login_page.enter_focused(

        LoginLocators.USERNAME,

        "standard_user"

    )



    # Nhap Password

    login_page.enter_focused(

        LoginLocators.PASSWORD,

        "secret_sauce"

    )



    # Nhan ENTER mot lan

    login_page.press_enter()



    # Cho ban phim an

    login_page.wait_keyboard_hidden()



    # Kiem tra van o LOGIN

    assert login_page.is_login_displayed()



    # Kiem tra chua chuyen sang PRODUCTS

    assert not login_page.is_products_displayed(), (

        "Ung dung da chuyen sang PRODUCTS sau khi nhan ENTER"

    )



    # Kiem tra Username

    assert login_page.get_username() == "standard_user"



    # Kiem tra ban phim da an

    assert not login_page.is_keyboard_shown()



    print("PASS: ENTER an ban phim va van o man hinh LOGIN.")
