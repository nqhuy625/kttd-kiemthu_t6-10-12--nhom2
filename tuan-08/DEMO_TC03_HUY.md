# Demo tuần 8 — Huy: WebView → Native → PRODUCTS

## Phạm vi đã triển khai

`test_webview.py` đã tích hợp ba test độc lập. Hướng dẫn này dành riêng cho W8-TC03 của Huy. `conftest.py` quản lý session, cấu hình và bằng chứng; `webview_helpers.py` dùng chung cho cả ba test. Chạy toàn bộ tuần 8 và xuất report.html theo README.md.

## Chuẩn bị VS Code

Mở folder `C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2`. Chọn Terminal → New Terminal → PowerShell, tạo ba terminal. Đóng session Inspector. Kiểm tra không có hộp thoại hệ thống che app. Swag Labs 2.7.1 phải cài sẵn; dùng lại môi trường `.venv-app`.

Nhánh nộp `week-08` chứa thư mục bài `tuan-08`. Hướng dẫn môi trường và code cần thiết nằm trong thư mục tuần này.

### Terminal 1 — Emulator

Nếu A4_API33 đã chạy thì dùng lại. Nếu chưa:

```powershell
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$env:ANDROID_HOME = $sdk
$env:ANDROID_SDK_ROOT = $sdk
$env:ANDROID_AVD_HOME = 'C:\Users\admin\.android\avd'
& "$sdk\emulator\emulator.exe" -avd A4_API33 -sysdir "$sdk\system-images\android-33\google_apis\x86_64" -no-snapshot -gpu auto
```

Chờ Android hoạt động hoàn toàn. ADB báo `device` chưa đủ; cần `sys.boot_completed` trả `1` trước khi tạo session.

### Terminal 2 — Appium

Nếu `Invoke-RestMethod http://127.0.0.1:4723/status` trả `ready=True` thì dùng server đang chạy. Nếu chưa:

```powershell
$env:ANDROID_HOME = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$env:ANDROID_SDK_ROOT = $env:ANDROID_HOME
$env:JAVA_HOME = 'C:\Program Files\Eclipse Adoptium\jdk-17.0.20.101-hotspot'
$env:APPIUM_HOME = 'C:\Users\admin\.appium'
$env:Path = "C:\Program Files\nodejs;$env:ANDROID_HOME\platform-tools;$env:Path"
$entry = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Roaming\npm\node_modules\appium\index.js'
& 'C:\Program Files\nodejs\node.exe' $entry --address 127.0.0.1 --port 4723
```

Giữ terminal mở; không mở thêm server trên cùng cổng.

### Terminal 3 — Kiểm tra môi trường và chạy TC03

```powershell
Set-Location 'C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2'
git branch --show-current
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
& "$sdk\platform-tools\adb.exe" devices
& "$sdk\platform-tools\adb.exe" -s emulator-5554 shell getprop sys.boot_completed
Invoke-RestMethod http://127.0.0.1:4723/status
$env:W8_CHROMEDRIVER = "$PWD\build\week08-inspection\chromedriver109\chromedriver.exe"
Test-Path -LiteralPath $env:W8_CHROMEDRIVER
& $env:W8_CHROMEDRIVER --version
```

Cần thấy nhánh week-08, thiết bị emulator-5554 device, boot 1, server ready, ChromeDriver tồn tại.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
& '.\.venv-app\Scripts\python.exe' -m pytest '.\tuan-08\test_webview.py' -k tc03 -v -s
$LASTEXITCODE
```

Kỳ vọng: `PASS W8-TC03`, `Session closed.`, `1 passed`, mã `0`. Không dùng Run Python vì pytest thực thi fixture và hàm test.

## ChromeDriver và Internet

Máy Huy dùng WebView 109.0.5414.123 và ChromeDriver portable 109.0.5414.74 đã tải trong lượt khảo sát. File nằm trong build, không được Git quản lý. Không cần cài lại nếu file còn tồn tại. Máy khác cần tự kiểm tra WebView và chuẩn bị ChromeDriver tương thích; đặt biến `W8_CHROMEDRIVER` tới file trên máy đó. Không bỏ kiểm tra tương thích hoặc tắt SSL để tạo PASS.

Các biến cấu hình hỗ trợ: `APPIUM_SERVER` (mặc định 127.0.0.1:4723), `ANDROID_UDID` (emulator-5554), `W8_CHROMEDRIVER`, `W8_EVIDENCE_DIR` (thư mục cha bằng chứng).

## Điện thoại sẽ làm gì?

1. Fixture tạo session và khởi động lại app với `noReset=True`, `forceAppLaunch=True`: giữ dữ liệu nhưng khởi động lại tiến trình app để có điểm bắt đầu thống nhất.
2. Đăng nhập nếu cần, vào PRODUCTS.
3. Menu → WEBVIEW; nhập `https://www.selenium.dev` không có dấu slash cuối/path; nhấn GO TO SITE.
4. Chờ context của Swag Labs, chuyển sang WebView; chờ title `Selenium` và URL `https://www.selenium.dev/`.
5. Bắt đầu phần kiểm tra TC03: chuyển NATIVE_APP, assert context.
6. Android Back → assert WEBVIEW SELECTION, ô URL và GO TO SITE hiển thị.
7. Menu → ALL ITEMS → assert PRODUCTS, các marker Menu biến mất, context native, package Swag Labs và session không đổi.
8. Lưu kết quả; fixture đóng session. Trạng thái cuối PRODUCTS là đúng.

Setup vào trang chủ không phải chạy test TC01. Bài của Huy chỉ có một test, không thực hiện test Downloads của cặp TC02.

## Hiểu các file code

- `conftest.py`: tự được pytest nạp; fixture `android` tạo driver, yield cho test, quit trong finally. ChromeDriver lấy từ cấu hình chung, không hard-code đường dẫn riêng trong test.
- Fixture `evidence_dir`: mỗi test có thư mục riêng theo thời gian. Hook nhận kết quả pytest để fixture ghi outcome và bằng chứng lỗi.
- `webview_helpers.py`: các bước native dùng Accessibility ID; chờ context bằng `WebDriverWait(lambda ...)`. Chọn WebView chứa package Swag Labs; không lấy mù contexts[1]. Nếu có nhiều ứng viên thì báo lỗi để khảo sát tiếp.
- `open_selenium_home`: setup độc lập; có assertion URL/title để không coi trang lỗi là setup thành công. Website cần Internet và có thể thay đổi.
- `test_webview.py`: có một hàm `test_w8_tc03_return_to_native_products`. Từng bước chuyển native, Back và PRODUCTS đều có assertion.
- `switch_to.context` chỉ đổi phạm vi điều khiển, không tự điều hướng. Vì vậy phải có Back và Menu → ALL ITEMS.
- `driver.back()` trong native gửi Android Back; đường đi đã xác minh cho APK này. Không nhầm với Back lịch sử web khi đang trong WebView.
- `driver.quit()` đóng session, không tắt Appium/Emulator. Nếu test FAIL hoặc quit lỗi, pytest báo thất bại/lỗi thật.

## Bằng chứng

Mặc định tại `build/week08-tc03/<thời-gian>-<tên-test>/`:

- `01-webview-home.html/png`: trang chủ trong context web.
- `02-native-before-back.xml/png`: đã chuyển native, trang web vẫn còn.
- `03-webview-selection.xml/png`: sau Android Back.
- `04-products.xml/png`: kết quả cuối.
- `result.json`: assertion của test; `session.json`: pytest outcome và trạng thái đóng session.
- Nếu lỗi: `failure-source.txt`, `failure.png` khi lấy được. Không chỉ đọc status PASS trong result.json; phải kiểm tra pytest exit code và session.json vì teardown cũng có thể lỗi.

## Lời trình bày khoảng một phút

“Em phụ trách TC03 chuyển từ WebView về native và trở lại PRODUCTS. Chương trình tự chuẩn bị trang chủ Selenium trong WebView và xác nhận đúng title, URL. Tiếp theo em chuyển context sang NATIVE_APP. Việc này chỉ đổi phạm vi điều khiển nên trang web chưa tự đóng. Chương trình gọi Android Back và xác nhận màn hình WEBVIEW SELECTION. Sau đó mở Menu, chọn ALL ITEMS và kiểm tra PRODUCTS hiển thị, Menu đóng, ứng dụng vẫn là Swag Labs và session không đổi. Cuối cùng pytest đóng session và báo một test đạt.”

## Xử lý lỗi

- Thiếu ChromeDriver: xem W8_CHROMEDRIVER và phiên bản Android WebView; không tự tải bản mới nhất thay cho bản tương thích.
- Không có context: kiểm tra URL đầu vào, GO TO SITE, mạng; chỉ có NATIVE_APP trên màn hình chọn là bình thường.
- `Please provide a correct https url`: nhập đúng domain có HTTPS và www, không nhập path/slash cuối trong ô app.
- Title/URL timeout: có thể trang ngoài chưa tải hoặc đã thay đổi; kiểm tra ảnh/log, không bỏ assertion.
- `Can't find service: settings` / Appium Settings timeout: Android chưa sẵn sàng; chờ boot 1 và thử lại.
- System UI không phản hồi: phục hồi Emulator rồi chạy lại, không reset dữ liệu hoặc ghi lần lỗi thành PASS.
- Khi xong, Ctrl+C tại terminal Appium do bạn khởi động; đóng Emulator khi không dùng.
