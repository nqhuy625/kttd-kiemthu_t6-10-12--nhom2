# Khởi động môi trường Appium trên máy Huy

## PowerShell 1 — Android Emulator

Nếu A4_API33 đã chạy, giữ cửa sổ điện thoại, không mở thêm máy ảo. Nếu chưa chạy:

~~~powershell
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$env:ANDROID_HOME = $sdk
$env:ANDROID_SDK_ROOT = $sdk
$env:ANDROID_AVD_HOME = 'C:\Users\admin\.android\avd'
& "$sdk\emulator\emulator.exe" -avd A4_API33 -sysdir "$sdk\system-images\android-33\google_apis\x86_64" -no-snapshot -gpu auto
~~~

-avd chọn AVD cũ; -sysdir chỉ image API 33; -no-snapshot không dùng snapshot; -gpu auto chọn chế độ đồ họa tự động.

Trong PowerShell 3, kiểm tra:

~~~powershell
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
& "$sdk\platform-tools\adb.exe" devices
& "$sdk\platform-tools\adb.exe" -s emulator-5554 shell getprop sys.boot_completed
~~~

Chỉ tiếp tục khi có emulator-5554 device và 1. Nếu trống/offline, đợi Android boot rồi kiểm tra lại. Nếu thiếu image, dùng Test-Path "$sdk\system-images\android-33\google_apis\x86_64\system.img"; không trỏ về đường dẫn SDK AppData ảo cũ.

## PowerShell 2 — Appium Server gốc

Trước khi khởi động, kiểm tra trong PowerShell 3:

~~~powershell
Invoke-RestMethod 'http://127.0.0.1:4723/status'
~~~

Nếu đã có ready: True, không mở server thứ hai. Muốn tự mở server của mình, dừng server cũ đúng cách trước. Khi server chưa chạy, nhập trong PowerShell 2:

~~~powershell
$env:ANDROID_HOME = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$env:ANDROID_SDK_ROOT = $env:ANDROID_HOME
$env:JAVA_HOME = 'C:\Program Files\Eclipse Adoptium\jdk-17.0.20.101-hotspot'
$env:APPIUM_HOME = 'C:\Users\admin\.appium'
$env:Path = "C:\Program Files\nodejs;$env:ANDROID_HOME\platform-tools;$env:Path"
$appium = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Roaming\npm\node_modules\appium\index.js'
& 'C:\Program Files\nodejs\node.exe' $appium --address 127.0.0.1 --port 4723
~~~

Giữ cửa sổ này mở. Appium phải tải uiautomator2@8.7.0. Trong PowerShell 3, kiểm tra /status có ready: True. Trạng thái này chỉ chứng minh server đang nghe; tạo session Android và chạy test mới chứng minh driver hoạt động.

Có thể liệt kê driver trước khi mở server, sau khi đặt các biến trên:

~~~powershell
& 'C:\Program Files\nodejs\node.exe' $appium driver list --installed
~~~

EADDRINUSE nghĩa là cổng 4723 đang được sử dụng; không mở server thứ hai. Nếu lỗi Cannot find package appium, xem [cấu hình dependency Appium đã dùng trên máy Huy](https://github.com/nqhuy625/kttd-kiemthu_t6-10-12--nhom2/blob/week-06/tuan-06/NguyenQuangHuy/DEMO_MANUAL.md#dependency-đã-sửa-và-cách-kiểm-tra).
