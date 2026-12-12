# Tuần 10 – Chạy cùng bộ test bàn phím trên hai AVD

Bốn testcase lấy từ tuần 9. Fixture trong conftest.py chọn cấu hình theo --avd và đóng mỗi session sau test. AVD lấy theo serial ADB của từng máy.

## Vân Anh chạy AVD 2

1. Giải nén gói và mở thư mục chứa tuan-10 trong VS Code.
2. Khởi động AVD thứ hai, cài cùng APK Swag Labs như AVD 1, và mở Appium với UiAutomator2 trên máy của bạn. Kiểm tra Android đã boot xong. SETUP.md ghi môi trường của Huy để tham khảo.
3. Dùng PowerShell tại thư mục chứa tuan-10. Chạy với Python trong môi trường Appium của bạn. Chỉ cài dependencies nếu môi trường đó chưa có.

~~~powershell
python -m pip install -r tuan-10/requirements.txt
adb devices -l
$env:W10_AVD2_UDID = Read-Host 'Nhap serial AVD 2 tu adb devices'
adb -s $env:W10_AVD2_UDID emu avd name
adb -s $env:W10_AVD2_UDID shell getprop sys.boot_completed
$env:W10_AVD2_ANDROID = (adb -s $env:W10_AVD2_UDID shell getprop ro.build.version.release).Trim()
adb -s $env:W10_AVD2_UDID shell getprop ro.build.version.sdk
adb -s $env:W10_AVD2_UDID shell wm size
adb -s $env:W10_AVD2_UDID shell dumpsys package com.swaglabsmobileapp | Select-String 'versionName=|versionCode='
(Invoke-RestMethod 'http://127.0.0.1:4723/status').value.ready

New-Item -ItemType Directory -Force tuan-10/reports | Out-Null
$env:PYTHONIOENCODING = 'utf-8'
python -m pytest tuan-10/tests --avd avd2 -v -s --tb=short --junitxml=tuan-10/reports/avd2.xml 2>&1 | Tee-Object tuan-10/reports/t10_avd2.txt
$LASTEXITCODE
~~~

Gửi lại log, XML, ảnh TAB nếu lỗi và thông số thiết bị. Nếu ADB chưa có trong PATH, dùng adb.exe từ Android SDK của bạn. Nếu server dùng địa chỉ khác, đặt APPIUM_SERVER hoặc W10_AVD2_SERVER.

## Huy chạy AVD 1

Đặt W10_AVD1_UDID và W10_AVD1_ANDROID theo docs/avd_1.md. Dùng cùng lệnh pytest với --avd avd1 và đường dẫn báo cáo avd1. Dùng --collect-only với cả hai tham số để thấy 8 mục. Chỉ chạy --avd all khi đã cấu hình và kết nối được tới cả hai thiết bị.

KB01A giữ kỳ vọng TAB chuyển focus sang Password. Nếu test lỗi, gửi log focus trước/sau và ảnh lỗi. Ảnh được lưu theo AVD trong reports/evidence.
