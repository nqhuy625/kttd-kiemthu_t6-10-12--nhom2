# Ghi chú kỹ thuật tuần 8 – Nhóm A4

## Kiến thức và câu hỏi phần đọc

- Native và WebView là hai phạm vi điều khiển trong cùng ứng dụng. driver.contexts liệt kê context; driver.current_context cho biết context hiện tại. Dùng driver.switch_to.context(tên_context) để chuyển sang WebView của Swag Labs.
- Trong native dùng AppiumBy.ACCESSIBILITY_ID với test-Menu, test-WEBVIEW, test-GO TO SITE. Sau khi vào WebView, dùng locator HTML như By.LINK_TEXT để tìm Downloads, đọc driver.title và driver.current_url.
- switch_to.context('NATIVE_APP') đổi phạm vi điều khiển. Android Back là thao tác điều hướng. Trên APK được kiểm tra, Back từ màn hình WebView về WEBVIEW SELECTION, sau đó Menu → ALL ITEMS mới về PRODUCTS.
- Chờ có WebView context, chờ URL/title đúng và chờ phần tử có thể nhấn bằng Explicit Wait. Có phần tử trong DOM chưa đảm bảo phần tử hiển thị khi navbar đang thu gọn.
- ChromeDriver phải khớp Android WebView của máy chạy. Máy Huy dùng 109, ghi chú máy Vân Anh là 113. Đường dẫn binary đặt qua W8_CHROMEDRIVER.

## Lỗi đã rà soát và sửa

Helper Ánh Nguyệt thiếu click mục WEBVIEW và nhập/GO TO SITE hai lần. Đã thay bằng luồng chuẩn bị chung, giữ kiểm tra context + URL + title trong TC01. Bài Thanh Hiền thiếu fixture driver và chưa gọi setup trang chủ; đã bổ sung fixture android cùng setup độc lập. Hàm URL/title Downloads của Khôi Nguyên được ghép trong open_downloads.

HTML Ánh Nguyệt gửi có 3 Failed do TimeoutException. HTML Thanh Hiền gửi có Error do thiếu fixture driver. Đây là kết quả lịch sử của bài nhận; nghiệm thu mới chạy trên bộ đã tích hợp.

## Báo cáo HTML và kết quả mới

Chạy một lệnh pytest với --html=tuan-08/report.html --self-contained-html để xuất báo cáo gói trong một file. Khi có lỗi, mở dòng Failed/Error và đọc traceback để xác định lỗi setup, locator, context hoặc assertion. Bản nhận của Thanh Hiền minh họa lỗi setup không tạo được fixture; bản nhận Ánh Nguyệt minh họa timeout trong thao tác UI.

Ngày 27/11/2026, cả ba test chính thức PASS trong 54,34 giây, exit code 0 và cả ba session được đóng. Context, URL, title và trạng thái native được xác nhận bằng assertion. Xem report.html và results để đối chiếu bằng chứng.

## Hỗ trợ AI và phạm vi ghi chú

Codex hỗ trợ tích hợp theo yêu cầu Huy, sửa các bước chuẩn bị, cấu hình fixture, xuất báo cáo và chạy kiểm chứng thực tế trên máy Huy. Thanh Hiền có khai báo dùng Gemini trong tài liệu gốc. Bản nộp này dùng ghi chú kỹ thuật chung theo cách Huy đã yêu cầu; timeline gốc yêu cầu có phần ghi chú của từng thành viên. Tài liệu gốc được giữ tại build/week08-integration/incoming trên máy.
