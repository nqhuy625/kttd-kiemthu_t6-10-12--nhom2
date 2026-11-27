# Tuần 7 — Phần Huy: TC03 nhấn nhầm tiêu đề PRODUCTS

## Phạm vi

TC03 là tình huống thao tác sai vị trí: tap tiêu đề PRODUCTS thay vì Toggle. Kỳ vọng giữ Grid, giữ tên–giá sản phẩm, không điều hướng; sau đó Toggle thật vẫn chuyển List. Không kỳ vọng alert hoặc thông báo lỗi. Timeline cho phép trường hợp thao tác sai; nếu giảng viên yêu cầu định nghĩa Negative khác, cần xác nhận cách phân loại.

Nhánh làm việc `week-07` được tạo từ `week-06` để kế thừa toàn bộ bài đã nộp. Không chỉnh sửa file tuần 6. Ngày 27/11/2026 đã tích hợp thêm TC01/TC02. Hướng dẫn này dành riêng cho TC03; chạy cả bộ và xem phần còn thiếu trong README.md và INTEGRATION_REVIEW.md.

## Mở VS Code và ba terminal PowerShell

Mở folder `C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2`. Terminal → New Terminal, chọn PowerShell; tạo ba terminal. Dùng lại Emulator/Appium nếu đã hoạt động, không mở bản trùng. Đóng session Appium Inspector trước khi chạy Python.

### Terminal 1: Emulator

```powershell
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$env:ANDROID_HOME = $sdk
$env:ANDROID_SDK_ROOT = $sdk
$env:ANDROID_AVD_HOME = 'C:\Users\admin\.android\avd'
& "$sdk\emulator\emulator.exe" -avd A4_API33 -sysdir "$sdk\system-images\android-33\google_apis\x86_64" -no-snapshot -gpu auto
```

Đợi Android vào màn hình chính. Không xóa AVD hoặc dữ liệu.

### Terminal 2: Appium

Nếu `Invoke-RestMethod http://127.0.0.1:4723/status` trả `ready=True`, dùng server hiện có. Nếu chưa có server:

```powershell
$env:ANDROID_HOME = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$env:ANDROID_SDK_ROOT = $env:ANDROID_HOME
$env:JAVA_HOME = 'C:\Program Files\Eclipse Adoptium\jdk-17.0.20.101-hotspot'
$env:APPIUM_HOME = 'C:\Users\admin\.appium'
$env:Path = "C:\Program Files\nodejs;$env:ANDROID_HOME\platform-tools;$env:Path"
$entry = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Roaming\npm\node_modules\appium\index.js'
& 'C:\Program Files\nodejs\node.exe' $entry --address 127.0.0.1 --port 4723
```

Đợi server lắng nghe và UiAutomator2 tải được; giữ terminal mở.

### Terminal 3: TC03

```powershell
Set-Location 'C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2'
git branch --show-current
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
& "$sdk\platform-tools\adb.exe" devices
& "$sdk\platform-tools\adb.exe" -s emulator-5554 shell getprop sys.boot_completed
Invoke-RestMethod http://127.0.0.1:4723/status
```

Cần thấy nhánh `week-07`, `emulator-5554 device`, boot `1`, server `ready=True`.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
& '.\.venv-app\Scripts\python.exe' -m pytest '.\tuan-07\test_toggle_view.py' -k tc03 -v -s
$LASTEXITCODE
```

Kỳ vọng: `PASS TC03`, `Session closed.`, pytest `1 passed` và mã `0`. Dùng lệnh pytest, không nút Run Python: file định nghĩa hàm test/fixture để pytest thực thi.

Muốn đặt thư mục bằng chứng riêng trước khi chạy:

```powershell
$env:TC03_EVIDENCE_DIR = "$PWD\build\week07-tc03\demo-tren-lop"
```

Sau khi dùng, có thể xóa biến bằng `Remove-Item Env:TC03_EVIDENCE_DIR`. Mặc định mỗi lần chạy có thư mục theo thời gian trong `build/week07-tc03/`.

## Trên điện thoại sẽ diễn ra gì?

1. Tạo session không reset dữ liệu. Đăng nhập nếu đang Login; nếu đã ở PRODUCTS thì tiếp tục.
2. Đóng Menu nếu còn mở; cuộn về đầu danh sách.
3. Đọc trạng thái; nếu đang List thì setup chuyển về Grid. Xác nhận hai sản phẩm đầu và tên–giá.
4. Tap tâm chữ PRODUCTS, tọa độ tính từ phần tử thật, không hard-code `(194,390)`.
5. Kiểm tra lặp ít nhất 3 giây, tối thiểu hai mẫu: Grid, dữ liệu, PRODUCTS và package Swag Labs phải giữ đúng.
6. Nhấn Toggle thật một lần, chờ List và đối chiếu dữ liệu.
7. Lưu bằng chứng; pytest đóng session kể cả khi test FAIL.

Cuối test ứng dụng ở List là đúng. Lần chạy sau tự chuyển List → Grid trong setup, chứng minh khả năng chạy lại độc lập.

## Giải thích code chính

- `android` fixture: tạo session bằng `webdriver.Remote` với cấu hình tuần 7 riêng; phần `finally` gọi `quit()`. App phải được cài sẵn từ môi trường tuần 6.
- `prepare_grid()`: chuẩn bị Login/PRODUCTS, cuộn lên đầu, chờ danh sách bằng `EC.presence_of_all_elements_located`, chỉ chuyển nếu đang List.
- `snapshot()`: lấy lại thẻ bằng `find_elements`, đọc tên–giá trong từng thẻ và `.location`/`.size`; sắp xếp theo y rồi x. Grid: cùng hàng, thẻ hẹp; List: xếp dọc, thẻ rộng. Ngưỡng tọa độ dựa trên Emulator đã khảo sát, không cam kết đúng mọi thiết bị.
- Chỉ lấy hai sản phẩm đầu có tên và giá hiển thị: Backpack và Bike Light; so sánh dictionary tên–giá trước/sau, không so sánh tổng số thẻ đang thấy vì List hiển thị nhiều thẻ hơn.
- XPath tìm TextView PRODUCTS, khác ScrollView có Accessibility ID `test-PRODUCTS`.
- Kiểm tra `clickable=false` và tâm tiêu đề ngoài Toggle trước khi tap; `mobile: clickGesture` thực hiện thao tác sai thật.
- `time.monotonic()`: đo thời gian đã trôi qua; không phải lệnh ngủ. `WebDriverWait` kiểm tra theo điều kiện; không dùng `time.sleep()`.
- Giai đoạn quan sát không bắt rồi bỏ qua assertion, stale hoặc lỗi đọc. Không lấy được trạng thái thì FAIL, không coi timeout là PASS.
- Polling lấy mẫu không bảo đảm phát hiện mọi thay đổi tức thời giữa hai mẫu; ghi rõ số mẫu và thời gian thực tế trong JSON.
- `wait_snapshot()` được dùng cho giai đoạn chuyển bố cục, cho phép tìm lại phần tử khi giao diện đang dựng lại. Hành vi retry này không áp dụng để che lỗi trong giai đoạn quan sát trạng thái không đổi.

## Lời trình bày khoảng một phút

“Em phụ trách TC03, kiểm tra thao tác nhấn nhầm ngoài Toggle. Chương trình tự chuẩn bị Grid và lưu tên, giá hai sản phẩm đầu. Sau đó tìm tiêu đề PRODUCTS bằng XPath, tính tâm tiêu đề và tap vào đó. Trong ít nhất ba giây, chương trình kiểm tra lặp để xác nhận vẫn Grid, dữ liệu không đổi và vẫn trong Swag Labs. Tiếp theo em nhấn Toggle thật và xác nhận List xuất hiện. Như vậy nhấn nhầm không làm đổi chế độ, còn chức năng Toggle vẫn hoạt động. Kết quả pytest báo một test đạt, mã thoát bằng không và session được đóng.”

## Khi gặp lỗi và cách dừng

- Kết nối bị từ chối: kiểm tra Appium Terminal 2.
- Không có thiết bị/offline: đợi Android boot và kiểm tra ADB trước khi chạy.
- Nếu hiện “System UI isn't responding”: đây là hộp thoại hệ thống Android che app. Chọn Wait, chờ Emulator phản hồi rồi chạy lại; không coi lần bị che là PASS. Trong kiểm chứng ngày 29/10 đã gặp tình huống này và lưu ảnh failure.
- Timeout setup: app phải ở Login/PRODUCTS, không ở trang chi tiết/ABOUT; đưa về đúng màn hình rồi chạy lại. Không sửa assertion để PASS.
- Không đủ hai sản phẩm hoặc `UNKNOWN`: kiểm tra đầu danh sách, thứ tự sắp xếp và APK; xem ảnh/XML, không đoán tọa độ.
- Màu đỏ do assertion: đó là FAIL thật; đọc traceback và `result.json`. Lỗi dọn session cũng làm pytest báo lỗi.
- Chờ pytest hoàn tất. Dừng Appium foreground bằng Ctrl+C ở Terminal 2; đóng Emulator khi không dùng. Không kết thúc toàn bộ Node.

## Bàn giao cho nhóm

Bản tích hợp ngày 27/11/2026 dùng chung `snapshot()` cho cả ba test. TC01 nhận từ Vân Anh–Ánh Nguyệt, TC02 từ Thanh Hiền. Phần kiểm chứng bố cục TC02 đã được Codex bổ sung theo yêu cầu Huy sau khi gói Khôi Nguyên gửi lệch sang Đăng xuất. `notes.md` là ghi chú kỹ thuật chung theo yêu cầu Huy. Kết quả kiểm chứng mới xem README.md.
