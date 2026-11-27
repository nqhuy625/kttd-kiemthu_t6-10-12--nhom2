# Tuần 8 — A4: WebView trong Swag Labs Android

Ngày 27/11/2026 đã tích hợp đủ ba test độc lập trong `test_webview.py`. TC01 của Vân Anh–Ánh Nguyệt, TC02 của Thanh Hiền–Khôi Nguyên và TC03 của Huy. Fixture chung ở `conftest.py`, các bước chuẩn bị và điều hướng ở `webview_helpers.py`. Kết quả mới ở README.md và report.html.

## Khảo sát ngày 03/11/2026

- APK hiện có: Swag Labs 2.7.1, `com.swaglabsmobileapp`; Emulator A4_API33, Android 13/API 33.
- Appium 3.8.0, UiAutomator2 8.7.0; Android System WebView `109.0.5414.123`.
- Ban đầu mở WEBVIEW SELECTION chỉ có `NATIVE_APP`. Sau khi GO TO SITE mở trang thành công, có thêm `WEBVIEW_com.swaglabsmobileapp`.
- Môi trường ban đầu thiếu ChromeDriver tương thích: chuyển context báo `No Chromedriver found that can automate Chrome '109.0.5414'`.
- Đã tải ChromeDriver portable `109.0.5414.74` từ Google vào `build/week08-inspection/chromedriver109/chromedriver.exe`, chỉ định bằng capability `appium:chromedriverExecutable` trong session khảo sát. Không cài lại Appium, SDK, APK, không sửa tuần 6/7.
- Đường dẫn ChromeDriver là file cục bộ bị Git bỏ qua; khi triển khai chính thức cần ghi rõ cách chuẩn bị và đường dẫn trên từng máy, không giả định clone repo là có file này.
- Có một lỗi tạo session ngay sau boot: Appium Settings chưa chạy trong 30 giây; thử lại sau khi Android sẵn sàng đã tạo được session.

## Locator và dữ liệu thực tế

| Phần tử | Strategy | Giá trị |
|---|---|---|
| Menu | Accessibility ID | `test-Menu` |
| Mục WEBVIEW | Accessibility ID | `test-WEBVIEW` |
| Vùng chọn WebView | Accessibility ID | `test-WEBVIEW SELECTION` |
| Ô URL | Accessibility ID | `test-enter a https url here...` |
| Nút mở trang | Accessibility ID | `test-GO TO SITE` |
| Khung thông báo lỗi | Accessibility ID | `test-Error message` |
| ALL ITEMS | Accessibility ID | `test-ALL ITEMS` |
| PRODUCTS | Accessibility ID | `test-PRODUCTS` |
| Close Menu | Accessibility ID | `test-Close` |
| Liên kết trong trang web | `By.LINK_TEXT` | `Downloads` |

Không dùng Accessibility ID để tìm liên kết HTML. Chỉ dùng By.LINK_TEXT sau khi chuyển sang context web.

### Quy tắc URL quan sát được

- Nhập `https://www.selenium.dev` (không có slash cuối hoặc path) vào ô URL của app: được mở.
- Trang thực tế tải ở `https://www.selenium.dev/`, title `Selenium`.
- Liên kết Downloads tải `https://www.selenium.dev/downloads/`, title `Downloads | Selenium`.
- App đã từ chối `https://the-internet.herokuapp.com`, bản có slash cuối, và `https://www.selenium.dev/selenium/web/xhtmlTest.html`, hiển thị `Please provide a correct https url`.
- Source chính thức WebviewSelection.js có validator yêu cầu dạng HTTPS + www và domain, không nhận path. Đây là ràng buộc của app, không có nghĩa các URL bị từ chối là URL sai theo chuẩn Internet.
- `https://www.example.com` cũng đã mở được trong khảo sát, nhưng không chọn làm trang kiểm thử chính thức.

## Tiền điều kiện chung và nguyên tắc code

1. Internet trên Emulator hoạt động, không có hộp thoại hệ thống che app; đóng Inspector session.
2. Appium/UiAutomator2 và ChromeDriver tương thích đã sẵn sàng. Không bật bỏ kiểm tra tương thích hoặc bỏ kiểm tra SSL để tạo PASS.
3. Đăng nhập `standard_user` / `secret_sauce` nếu cần; chuẩn bị PRODUCTS trong native. Khởi động lại app nếu cần nhưng giữ dữ liệu (`noReset=True`), không xóa AVD.
4. Mỗi test có setup riêng và tạo/đóng session đúng cách; không phụ thuộc test trước. TC02/TC03 phải tự mở trang chủ và chuyển WebView.
5. Explicit Wait chờ phần tử, context và trang đích. Dùng `WebDriverWait(lambda ...)` để chờ context có tên phù hợp, không chọn mù `contexts[1]`. Tên cụ thể trên máy hiện tại là bằng chứng, phải xác nhận đúng ứng dụng nếu có nhiều context.
6. Kiểm tra `current_context`, title và URL. Không dùng “URL khác trước” làm assertion duy nhất, không coi trang lỗi là trang tải thành công.
7. Không dùng `time.sleep()` trong bài kiểm thử. `switch_to.context` không tự điều hướng hoặc đóng màn hình web.

## W8-TC01 — Mở WebView và xác nhận trang chủ

**Phụ trách:** Vân Anh (thao tác/setup/wait), Ánh Nguyệt (assertion/review).

| Bước | Thực hiện | Kết quả mong đợi |
|---|---|---|
| 0 | Tạo session, chuẩn bị đăng nhập và PRODUCTS | Native và app sẵn sàng |
| 1 | Menu → WEBVIEW | WEBVIEW SELECTION và ô URL hiển thị |
| 2 | Clear, nhập `https://www.selenium.dev`, nhấn GO TO SITE | Mở nội dung web trong ứng dụng |
| 3 | Chờ `contexts` có context web của Swag Labs, chuyển context | `current_context` đúng WebView |
| 4 | Chờ title/URL ổn định và kiểm tra | Title `Selenium`, URL `https://www.selenium.dev/` |

**PASS:** Context web đúng và cả title/URL đạt trong timeout. Chỉ mở màn hình chọn URL chưa đủ.

## W8-TC02 — Nhấn liên kết Downloads trong WebView

**Phụ trách:** Thanh Hiền (thao tác/wait), Khôi Nguyên (assertion).

| Bước | Thực hiện | Kết quả mong đợi |
|---|---|---|
| 0 | Setup độc lập tới trang chủ Selenium trong context WebView | Title và URL trang chủ đúng |
| 1 | Chờ liên kết `Downloads` có thể nhấn bằng `By.LINK_TEXT` | Tìm đúng liên kết hiển thị |
| 2 | Nhấn Downloads | Điều hướng trong nội dung web |
| 3 | Chờ và kiểm tra title/URL | `Downloads | Selenium`, `https://www.selenium.dev/downloads/` |
| 4 | Kiểm tra context | Vẫn điều khiển đúng WebView |

**PASS:** Đúng title và URL đích; không cần nhấn tải phần mềm từ trang Downloads. Nếu responsive layout thay đổi, phải khảo sát thêm thao tác mở navigation, không tự thay LINK_TEXT bằng locator khác rồi bỏ yêu cầu sheet.

## W8-TC03 — Chuyển về native và trở về PRODUCTS

**Phụ trách:** Huy.

| Bước | Thực hiện | Kết quả mong đợi |
|---|---|---|
| 0 | Setup độc lập tới trang chủ Selenium trong WebView | Context web và trang tải đúng |
| 1 | `switch_to.context('NATIVE_APP')` | `current_context == 'NATIVE_APP'`; chuyển context chưa tự đóng WebView |
| 2 | Gọi Android `driver.back()` | Trở lại WEBVIEW SELECTION, ô URL và GO TO SITE hiển thị |
| 3 | Menu → ALL ITEMS | Đóng Menu và về danh sách sản phẩm |
| 4 | Assertion | PRODUCTS hiển thị, Close Menu không còn hiển thị, current_context native, current_package Swag Labs |

**PASS:** Đúng cả chuyển context và đường điều hướng thực tế. Không mặc định một lần Back đi thẳng PRODUCTS.

Đường Back đã khảo sát từ trang Downloads cũng về WEBVIEW SELECTION, không tự lùi về trang chủ web. Tránh nhầm Android Back ở native với lịch sử browser khi điều khiển web.

## Giới hạn và bằng chứng

Ba luồng đã khảo sát trực tiếp và hai lần xác minh nối tiếp cùng session đều hoàn tất exit code 0. Lần sau xác nhận TC03 từ trang chủ; lần trước xác nhận đường native Back từ Downloads. Session `a13fade9-1cd5-42fe-8f20-6c85b3bc57b8` dùng ChromeDriver portable. Script xác minh nằm ở `build/week08-inspection/verify.py`, kết quả PASS ba luồng ở `verified-results.json`; ảnh/XML home, downloads, products được lưu cùng thư mục. Đây là khảo sát hành vi, chưa phải ba hàm pytest độc lập, chưa tạo báo cáo HTML cả bộ và chưa kiểm chứng trên máy thành viên khác.

Trang Selenium là dịch vụ ngoài ứng dụng: Internet, nội dung và tiêu đề có thể thay đổi; phải rà soát lại trước demo và ghi nhận lỗi thật nếu có. Không bỏ assertion để tránh lỗi trang ngoài.

## Phân công ban đầu và thứ tự bàn giao (lịch sử)

| Thành viên | Công việc | Đầu ra |
|---|---|---|
| Huy | Chuẩn bị cấu hình ChromeDriver/Appium trên máy chính; viết TC03; tích hợp bài cũ và mới; chạy cả bộ, kiểm tra báo cáo và push week-08 khi được yêu cầu | TC03, bộ chạy chung, bản nộp |
| Ánh Nguyệt | Rà soát/chốt testcases trước code; assertion TC01; review helper vào WebView, kiểm tra chéo TC03 | Đặc tả, assertion TC01, review |
| Vân Anh | Viết chính helper mở WEBVIEW SELECTION, nhập URL, chờ/chuyển context; phần thao tác TC01; bàn giao helper trước cho TC02/TC03 | Helper chung, TC01 phối hợp Nguyệt |
| Bùi Thanh Hiền | Thao tác/wait TC02 cùng Nguyên; tổng hợp notes từ phần viết thật của năm người; danh sách lỗi chưa ổn định | TC02 phối hợp Nguyên, notes |
| Khôi Nguyên | Assertion TC02; pytest-html và báo cáo self-contained; thí nghiệm một lỗi có chủ đích lưu riêng rồi khôi phục; kiểm tra HTML và demo dự phòng | Assertion TC02, cấu hình/lệnh báo cáo |

1. Chốt đặc tả và helper/context configuration trước khi chia code.
2. Hai cặp bàn giao code đã chạy riêng kèm log trước hạn ít nhất hai ngày; Huy không nhận thay cả venv/SDK.
3. Thu đủ code tuần 7 và kiểm tra pytest thu thập đủ test chính thức; script main tuần 6 không tự trở thành test chỉ vì tên file bắt đầu bằng test_.
4. Một lệnh chạy toàn bộ bộ test chính thức của nhóm và sinh `tuan-08/report.html --self-contained-html`; không chỉ chạy ba test WebView hoặc ghép báo cáo bằng tay.
5. File bắt buộc: `test_webview.py` (tên đề xuất), `report.html`, `notes.md`; giữ testcases và README hướng dẫn. Timeline không bắt buộc test Negative tuần 8.
6. Mỗi người tự viết kiến thức, câu trả lời phần đọc, AI nếu có, lỗi/chỗ chưa ổn định; Hiền chỉ tổng hợp. Chưa tạo ghi chú thay người khác.

Nguồn đối chiếu: [Appium contexts](https://appium.io/docs/en/latest/guides/context/), [UiAutomator2 web context](https://github.com/appium/appium-uiautomator2-driver#web-context), [quy tắc chọn ChromeDriver](https://developer.chrome.com/docs/chromedriver/downloads/version-selection), [source Swag Labs WebviewSelection](https://github.com/saucelabs/sample-app-mobile/blob/main/src/js/screens/WebviewSelection.js).

## Bản tích hợp ngày 27/11/2026

TC02 xử lý responsive menu bằng cách kiểm tra liên kết Downloads đang hiển thị và enabled. Nếu liên kết chưa hiển thị, chờ nút button.navbar-toggler có thể nhấn rồi mở menu. Sau đó dùng By.LINK_TEXT để nhấn Downloads và chờ đồng thời đúng URL/title như bảng test case. Báo cáo HTML được xuất bởi pytest-html với --self-contained-html.
