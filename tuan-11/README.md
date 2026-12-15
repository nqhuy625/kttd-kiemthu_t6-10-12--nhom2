# Tuần 11 – Page Object cho Swag Labs Android

[Bảng đối chiếu chức năng và người phụ trách](function_matrix.md). Các Page Object nằm trong pages/, kịch bản và assertion trong tests/, fixture Appium trong conftest.py.

## Chạy trên máy Huy

Khởi động A4_API33 và Appium theo [SETUP.md](SETUP.md). Từ thư mục gốc repo:

~~~powershell
$env:ANDROID_UDID = 'emulator-5554'
$env:APPIUM_SERVER = 'http://127.0.0.1:4723'
$env:W8_CHROMEDRIVER = (Resolve-Path 'build/week08-inspection/chromedriver109/chromedriver.exe').Path
$env:PYTHONIOENCODING = 'utf-8'
& '.\.venv-app\Scripts\python.exe' -m pytest tuan-11/tests --collect-only -q
New-Item -ItemType Directory -Force tuan-11/reports | Out-Null
& '.\.venv-app\Scripts\python.exe' -m pytest tuan-11/tests -v --tb=short --html=tuan-11/reports/local.html --self-contained-html
$LASTEXITCODE
~~~

Trên máy khác, dùng Python đã cài [requirements.txt](requirements.txt), đặt ANDROID_UDID theo adb devices và trỏ W8_CHROMEDRIVER tới ChromeDriver tương thích với WebView trên Android. Swag Labs 2.7.1 phải có sẵn. Mỗi test mở và đóng session riêng.

Mở các báo cáo bằng trình duyệt sau khi tải hoặc clone nhánh. Xem [tóm tắt nghiệm thu](reports/results.md).
