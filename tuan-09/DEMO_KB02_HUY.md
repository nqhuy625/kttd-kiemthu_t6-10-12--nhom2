# Tuần 9 — KB02 của Huy

**Mục tiêu.** Gửi một phím Android BACK khi bàn phím ảo đang mở ở CHECKOUT. Test đạt khi bàn phím ẩn, Swag Labs vẫn ở CHECKOUT: INFORMATION và First Name giữ giá trị `Huy`.

## Chuẩn bị

Mở repository trong VS Code và chọn PowerShell ở Terminal. Giữ cửa sổ Emulator cạnh terminal để thấy bàn phím trước và sau thao tác. Đóng session Appium Inspector nếu đang mở. Swag Labs phải có sẵn trên A4_API33.

Dùng lại Emulator và Appium đang chạy. Nếu cần khởi động, dùng lệnh ở hai mục PowerShell 1 và 2 của [hướng dẫn môi trường đã kiểm chứng](SETUP.md). Terminal chạy Appium cần giữ mở. Các đường dẫn LocalCache trong tài liệu dành cho máy Huy.

## Kiểm tra và chạy

```powershell
Set-Location 'C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2'
git branch --show-current
$sdk = 'C:\Users\admin\AppData\Local\Packages\OpenAI.Codex_2p2nqsd0c76g0\LocalCache\Local\Android\Sdk'
$adb = "$sdk\platform-tools\adb.exe"
& $adb devices
& $adb -s emulator-5554 shell getprop sys.boot_completed
(Invoke-RestMethod http://127.0.0.1:4723/status).value.ready
```

Kết quả cần thấy là `week-09`, `emulator-5554 device`, boot `1` và Appium `True`. Nếu có hộp thoại System UI, chờ Android phản hồi và xử lý hộp thoại trước khi chạy. Trong lần khảo sát, chọn Wait chưa đủ và Android được reboot qua ADB.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
& '.\.venv-app\Scripts\python.exe' -m pytest '.\tuan-09\test_checkout_keyboard.py' -v -s
$LASTEXITCODE
```

Khi đạt, terminal in `BEFORE: keyboard=True, First Name=Huy`, `PASS W9-KB02`, `Session closed.`, `1 passed` và mã `0`. Lúc kết thúc điện thoại hiển thị form CHECKOUT với bàn phím đã ẩn.

## Đọc code theo thứ tự chạy

1. Fixture `android` tạo session UiAutomator2 và đóng bằng `driver.quit()` trong `finally`. `noReset=True` giữ dữ liệu app. `forceAppLaunch=True` khởi động lại tiến trình ứng dụng để vào luồng chuẩn bị.
2. `prepare_checkout()` đăng nhập nếu cần, mở giỏ, thêm một món nếu giỏ trống rồi mở form CHECKOUT. Giỏ hàng và form có thể còn dữ liệu chuẩn bị sau demo.
3. Test nhấn ô First Name, chờ `is_keyboard_shown()`, nhập `Huy` bằng `send_keys()` và đọc lại dữ liệu. Test xác nhận bàn phím vẫn đang hiện ngay trước khi gửi phím.
4. `press_keycode(AndroidKey.BACK)` gửi một sự kiện Back của Android. `WebDriverWait` sau đó đọc trạng thái bàn phím đến khi ẩn hoặc hết thời gian chờ.
5. Assertion kiểm tra tiêu đề CHECKOUT: INFORMATION, First Name giữ giá trị, package Swag Labs và bàn phím vẫn ẩn.

Ảnh và XML ở `build/week09-kb02/<thời-gian>/`. `01-before-back.png` và `02-after-back.png` là hai ảnh để đối chiếu. `result.json` lưu kết quả của kịch bản, còn `session_closed.txt` xác nhận `quit()` đã thành công. Dùng kết quả pytest và mã thoát để kiểm tra cả lần chạy.

## Kết quả kiểm chứng ngày 11/11/2026

Khảo sát trên A4_API33 ghi nhận bàn phím `True → False` và First Name `Huy → Huy` sau một phím BACK. Lần chạy pytest chính thức xác nhận cả ba điều kiện, báo `1 passed in 38.30s`, mã thoát `0` và đóng session thành công. Bằng chứng nằm ở `build/week09-kb02/20261111-171231-940639/`.

Các lượt chuẩn bị ban đầu gặp timeout UiAutomator2 và hộp thoại System UI. Lần đạt dùng lại Appium hiện có sau khi Android được reboot và boot hoàn tất.

## Lời trình bày khoảng 45 giây

> “Em kiểm thử phím Back của Android khi bàn phím ảo đang mở ở màn hình CHECKOUT. Appium vào form thông tin, chạm ô First Name, nhập Huy và xác nhận bàn phím đang hiện. Sau đó chương trình gửi đúng một phím Back. Explicit Wait chờ bàn phím ẩn. Bài kiểm thử tiếp tục xác nhận vẫn ở CHECKOUT: INFORMATION và First Name giữ nguyên giá trị. Ba điều kiện này cùng đạt thì KB02 PASS. Cuối lần chạy pytest đóng session, và em có hai ảnh để đối chiếu.”

Nếu được hỏi vì sao phải kiểm tra màn hình sau Back, hãy giải thích rằng bàn phím có thể biến mất khi ứng dụng rời form. KB02 cần chứng minh người dùng tiếp tục điền form với dữ liệu còn nguyên. Điều kiện bàn phím đang hiện cũng giải thích vì sao test chỉ gửi Back một lần.
