# Bảng đối chiếu bài tuần 11

| Nhóm chức năng | Nguồn | Test | Phụ trách |
|---|---|---|---|
| Đăng nhập | Tuần 6 Login | test_login.py | Ánh Nguyệt |
| Menu và điều hướng PRODUCTS | Tuần 6 Menu/session | test_products_menu.py | Thanh Hiền |
| Toggle Grid/List | Tuần 7 TC01–03 | test_toggle.py | Thanh Hiền |
| WebView Home | Tuần 8 TC01 | test_webview.py | Thanh Hiền |
| Downloads và quay về native | Tuần 8 TC02–03 | test_webview.py | Thanh Hiền |
| Bàn phím và phím thiết bị | Tuần 9 KB01A/B, KB02/03 | test_login_keys.py, test_checkout_keyboard.py | Ánh Nguyệt, Khôi Nguyên |

Đây là cách nhóm đối chiếu 12 lượt kiểm thử đã có. Cách tính hai nhóm WebView trong yêu cầu 5 chức năng vẫn cần giảng viên xác nhận. Tuần 10 cung cấp kết quả so sánh hai AVD và cách tổ chức fixture; tuần 11 nghiệm thu Page Object trên A4_API33.

Gói Ánh Nguyệt có log 2 PASS, 1 FAIL ở TAB. Bản tích hợp dùng lại thời gian chờ Password nhận focus tối đa 20 giây từ tuần 9. Fixture riêng của Ánh Nguyệt và Khôi Nguyên được thay bằng fixture chung. Thanh Hiền đóng góp 7 lượt Menu, Toggle và WebView; kết quả sau ghép được ghi trong reports.
