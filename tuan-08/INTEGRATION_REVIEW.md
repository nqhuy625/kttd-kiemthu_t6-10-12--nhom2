# Rà soát và tích hợp tuần 8 – 27/11/2026

## Bài nhận và cách ghép

| Thành viên | Nội dung nhận | Tích hợp |
|---|---|---|
| Vân Anh | Fixture, helper, TC01, ghi chú, ảnh | Giữ luồng Native → Menu → WEBVIEW → URL → WebView và kiểm tra trang chủ. Ghép với fixture máy Huy và cách chọn đúng context của app. |
| Ánh Nguyệt | Ba test, helper, đặc tả, notes và HTML | Gộp kiểm tra context + URL + title thành TC01 theo đặc tả chung. Helper gốc thiếu click WEBVIEW và nhập/GO TO SITE hai lần, được thay bằng bước dùng chung đã kiểm chứng. Báo cáo gửi kèm có 3 Failed do TimeoutException, được ghi nhận là bằng chứng lịch sử. |
| Bùi Thanh Hiền | TC02 nhấn Downloads và ghi chú | Bổ sung setup trang chủ độc lập và fixture android. Giữ By.LINK_TEXT, chờ URL/title; xử lý hamburger khi liên kết chưa hiển thị. Report gốc có Error do thiếu fixture driver. |
| Khôi Nguyên | Hàm assert_downloads_page và pytest.ini xuất HTML | Tích hợp đủ URL https://www.selenium.dev/downloads/, title `Downloads &#124; Selenium` và context WebView trong open_downloads. Cấu hình xuất report nằm trong lệnh chạy README, dùng đường dẫn tuan-08/report.html và --self-contained-html. |
| Huy | TC03, conftest, helper và tài liệu | Dùng chung session, chuẩn bị và lưu bằng chứng. Giữ chuyển context → Android Back → WEBVIEW SELECTION → Menu → ALL ITEMS → PRODUCTS cùng session. |

Bản gốc giải nén nằm ở build/week08-integration/incoming, bản tuần 8 của Huy trước ghép ở build/week08-integration/huy-original. Các bản này được Git bỏ qua. Kiểm chứng mới chạy trên bộ tích hợp.

## Môi trường

Máy Huy dùng Android System WebView 109.0.5414.123 và ChromeDriver 109.0.5414.74 có sẵn. Bài Vân Anh ghi nhận WebView 113 trên máy cá nhân, vì vậy bản tích hợp dùng cấu hình W8_CHROMEDRIVER của máy chạy. Đã bổ sung pytest-html 4.2.0 và các dependency cần thiết vào .venv-app để xuất báo cáo. Appium, Android SDK, APK và ChromeDriver được tận dụng từ môi trường hiện có.

## Phạm vi báo cáo

report.html nghiệm thu 3 testcase WebView tuần 8. Bộ Toggle được nộp riêng ở nhánh week-07. Ghi chú kỹ thuật chung trong notes.md nêu kiến thức context, lỗi tích hợp và kết quả kiểm thử. Timeline gốc yêu cầu ghi chú từng thành viên; bản nộp sử dụng ghi chú chung theo cách đã thống nhất với Huy.
