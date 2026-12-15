
from pages.login_page import LoginPage
from pages.locators import LoginLocators


def test_login_success(driver):
    login_page = LoginPage(driver)

    # Đảm bảo ứng dụng đang ở màn hình LOGIN
    login_page.prepare_login_screen()

    # Nhập tài khoản và đăng nhập
    login_page.login("standard_user", "secret_sauce")

    # Kiểm tra màn hình PRODUCTS xuất hiện
    products = login_page.wait_visible(
        LoginLocators.PRODUCTS
    )

    assert products.is_displayed(), (
        "Không tìm thấy màn hình PRODUCTS sau đăng nhập"
    )

    print(
        "PASS: Đăng nhập thành công và PRODUCTS đã xuất hiện."
    )
