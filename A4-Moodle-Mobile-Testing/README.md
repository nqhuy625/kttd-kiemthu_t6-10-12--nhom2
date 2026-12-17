# Kiểm thử Moodle Mobile – Nhóm A4

Nhóm khảo sát 15 module trên Android và tự động hóa luồng E2E-01. Appium đăng nhập bằng tài khoản kiểm thử, mở A4 - Quiz E2E, nộp ba đáp án và xác minh Finished, 10/10 và Done.

- [Phạm vi và khảo sát 15 module](docs/MODULE_SCOPE.md)
- [Script E2E-01](automation/tests/test_e2e_quiz.py) và [dữ liệu Quiz](test-data/quiz_data.json)

## Chuẩn bị và chạy

Dùng Python 3.11, Android SDK và ADB, Appium 3.8 với driver UiAutomator2, và Moodle Mobile trên emulator A4_API33. Các lệnh dưới đây chạy từ gốc repository trong PowerShell.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r .\A4-Moodle-Mobile-Testing\requirements.txt
if (-not (Test-Path .env)) {
    Copy-Item .\A4-Moodle-Mobile-Testing\.env.example .env
}
adb devices
```

Điền mật khẩu được cấp riêng vào `MOODLE_PASSWORD` trong `.env` ở gốc repository và đối chiếu `ANDROID_UDID` với serial ở trạng thái `device`. Trước khi chạy, kiểm tra `auto_student` đã ghi danh vào A4-AUTOMATION, Quiz còn 0 lượt và hiển thị To do. Nếu app còn hiện trạng thái cũ sau khi quản trị viên khôi phục dữ liệu, dùng **App settings → Synchronisation → Synchronise now** cho Automation Student. Đăng xuất về Accounts hoặc màn hình đăng nhập.

Chạy `appium --address 127.0.0.1 --port 4723` ở cửa sổ riêng. Sau đó chạy:

```powershell
Invoke-RestMethod http://127.0.0.1:4723/status
$reports = '.\A4-Moodle-Mobile-Testing\reports\generated'
New-Item -ItemType Directory -Force $reports | Out-Null
$xml = Join-Path $reports "e2e-01-full-$(Get-Date -Format yyyyMMdd-HHmmss).xml"
.\.venv\Scripts\python.exe -m pytest .\A4-Moodle-Mobile-Testing\automation\tests\test_e2e_quiz.py -v "--junitxml=$xml"
```

## Kết quả đã xác minh

Ngày 17/12/2026, luồng đầy đủ đạt **1 passed trong 84,22 giây**. Kết quả đã được nhập vào AIO Tests, Case **A4MM-TC-121**, Cycle **A4MM-CY-7**, Run 2 **Automated / Passed**.

- [JUnit XML của lần chạy đầy đủ](reports/verified-e2e-01/e2e-01-full-20261217-035850.xml)
- [To do trước khi làm](reports/verified-e2e-01/01-before-todo.png)
- [Finished và 10/10](reports/verified-e2e-01/03-finished-grade.png)
- [Done sau khi nộp](reports/verified-e2e-01/04-done.png)
