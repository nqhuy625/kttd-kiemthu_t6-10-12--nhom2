# Tuần 8 – A4 – WebView trong Swag Labs Android

Nhánh nộp `week-08` chứa thư mục bài `tuan-08`.

## Bộ kiểm thử

| Test | Phụ trách | Kiểm tra |
|---|---|---|
| W8-TC01 | Vân Anh, Ánh Nguyệt | Menu → WEBVIEW → nhập URL → đúng context, URL và title trang chủ Selenium |
| W8-TC02 | Thanh Hiền, Khôi Nguyên | Mở trang chủ độc lập, nhấn Downloads bằng By.LINK_TEXT, xác nhận đúng URL/title/context |
| W8-TC03 | Huy | WebView → NATIVE_APP → Android Back → WEBVIEW SELECTION → Menu → ALL ITEMS → PRODUCTS, giữ nguyên session |

Đặc tả ở [testcases.md](testcases.md), mã ở [test_webview.py](test_webview.py), fixture ở [conftest.py](conftest.py), helper ở [webview_helpers.py](webview_helpers.py). [Báo cáo tích hợp](INTEGRATION_REVIEW.md) mô tả các sửa đổi từ gói thành viên. [notes.md](notes.md) là ghi chú kỹ thuật chung.

## Mở môi trường và chạy

Làm theo ba terminal trong [DEMO_TC03_HUY.md](DEMO_TC03_HUY.md) để mở Android Emulator và Appium. Máy Huy dùng WebView 109.0.5414.123 và ChromeDriver 109.0.5414.74. Binary có sẵn trong build và được Git bỏ qua. Khi chạy trên máy khác, chuẩn bị driver tương thích rồi đặt W8_CHROMEDRIVER tới file trên máy đó. [requirements.txt](requirements.txt) ghi phiên bản Python package đã kiểm chứng; môi trường .venv-app trên máy Huy đã đủ các thư viện này.

Chạy từ gốc repository khi Android boot hoàn tất và Appium lắng nghe tại 127.0.0.1:4723.

```powershell
Set-Location 'C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2'
$env:PYTHONIOENCODING = 'utf-8'
$env:W8_CHROMEDRIVER = "$PWD\build\week08-inspection\chromedriver109\chromedriver.exe"
& '.\.venv-app\Scripts\python.exe' -m pytest '.\tuan-08\test_webview.py' -v -s --html=tuan-08/report.html --self-contained-html
$LASTEXITCODE
Start-Process '.\tuan-08\report.html'
```

Chọn riêng một test bằng cách thêm -k tc01, -k tc02 hoặc -k tc03. Cấu hình thiết bị/server có thể đặt qua ANDROID_UDID và APPIUM_SERVER. Mỗi test tạo và đóng session riêng, có setup độc lập và dùng Explicit Wait. Ảnh và nguồn trang được lưu trong thư mục Evidence in trên terminal, mặc định build/week08-integration/evidence.

## Nghiệm thu ngày 27/11/2026

Kết quả chạy thực tế `3 passed in 54.34s`, exit code `0`. Cả ba session đóng thành công. Context web thực tế là WEBVIEW_com.swaglabsmobileapp. TC01 xác nhận title Selenium và URL https://www.selenium.dev/. TC02 xác nhận title Downloads &#124; Selenium và URL https://www.selenium.dev/downloads/. TC03 kết thúc tại PRODUCTS trong NATIVE_APP, cùng session như trước khi chuyển context.

Mở [report.html](report.html) bằng trình duyệt để xem ba test và log. Báo cáo self-contained chứa dữ liệu và script nội tuyến. [results/pytest.txt](results/pytest.txt), [results/pytest.xml](results/pytest.xml) và JSON/ảnh của từng test là bằng chứng kèm theo. Phạm vi báo cáo này gồm ba test WebView tuần 8. Bài Toggle nộp riêng ở nhánh week-07.

Môi trường gồm Python 3.11.4, Appium Python Client 6.0.8, Selenium 4.51.0, pytest 9.1.1, pytest-html 4.2.0, Appium 3.8.0 và A4_API33 Android API 33. Plugin pytest-html được bổ sung trong lần tích hợp này. Website Selenium và Internet trên emulator là dependency của demo.
