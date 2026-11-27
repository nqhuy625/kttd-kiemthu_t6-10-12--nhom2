# Tuần 7 – A4 – Toggle Grid/List

Nhánh nộp bài `week-07`. Bộ test dùng Appium điều khiển Swag Labs Android trên emulator A4_API33.

## Nội dung

- [testcases.md](testcases.md) mô tả TC01 Grid → List, TC02 List → Grid và TC03 nhấn nhầm PRODUCTS.
- [test_toggle_view.py](test_toggle_view.py) chứa 3 test pytest độc lập.
- [notes.md](notes.md) là ghi chú kỹ thuật chung và kết quả thí nghiệm Wait theo yêu cầu Huy.
- [DEMO_TC03_HUY.md](DEMO_TC03_HUY.md) hướng dẫn chi tiết phần demo TC03.
- [INTEGRATION_REVIEW.md](INTEGRATION_REVIEW.md) ghi nguồn bài nhận và các sửa đổi khi tích hợp.
- [results/pytest.txt](results/pytest.txt) và [results/pytest.xml](results/pytest.xml) lưu log nghiệm thu, kèm JSON từng test.

TC01 tích hợp bài Vân Anh–Ánh Nguyệt. TC02 tích hợp bài Thanh Hiền; phần hình học được phân công Khôi Nguyên được Codex bổ sung theo yêu cầu Huy. TC03 và các hàm dùng chung kế thừa bài Huy.

## Chạy demo

Mở repository trong VS Code. Khởi động emulator và Appium theo [hướng dẫn môi trường](../tuan-06/NguyenQuangHuy/DEMO_MANUAL.md). Cần ADB thấy emulator-5554 ở trạng thái device, Android boot hoàn tất và Appium sẵn sàng tại http://127.0.0.1:4723.

```powershell
Set-Location 'C:\Users\admin\kttd-kiemthu_t6-10-12--nhom2'
$env:PYTHONIOENCODING = 'utf-8'
& '.\.venv-app\Scripts\python.exe' -m pytest '.\tuan-07\test_toggle_view.py' -v -s
$LASTEXITCODE
```

Chọn riêng một test bằng cách thêm `-k tc01`, `-k tc02` hoặc `-k tc03`. Mỗi test tự chuẩn bị trạng thái đầu và đóng session trong finally. Danh sách cần dùng thứ tự mặc định với Backpack và Bike Light ở đầu. TC03 kết thúc ở List, lần chạy tiếp theo tự chuẩn bị lại Grid. Có thể đổi thiết bị/server qua biến ANDROID_UDID và APPIUM_SERVER.

## Kết quả nghiệm thu ngày 27/11/2026

Môi trường thực tế gồm Python 3.11.4 trong .venv-app, pytest 9.1.1, Appium Python Client 6.0.8, Selenium 4.51.0, Appium 3.8.0 và A4_API33 API 33.

| Test | Kết quả | Session |
|---|---|---|
| TC01 | PASS, Grid → List, đủ 6 tên–giá giữ nguyên | 085b5fac-e9c9-40a8-a6f2-339718989307 |
| TC02 | PASS, List → Grid, đủ 6 tên–giá giữ nguyên, hình học đạt | 0ba5bdcc-bc45-4859-a088-96f03c5d1536 |
| TC03 | PASS, 6 mẫu giữ Grid trong 3,36 giây, Toggle thật chuyển List | 00557f6e-d3fe-48c9-8946-64a61028237a |

Kết quả toàn bộ `3 passed in 99.01s`, exit code `0`. Ba session đóng thành công. TC02 đo thẻ List rộng 1025 px, hai thẻ cùng x=28; sau Toggle thẻ Grid rộng 501 px, x=28 và x=557, cùng y=508.

Lượt tích hợp đầu có 2 FAIL do gesture sát vùng điều hướng đưa Android sang Recent Apps/Home. Vùng cuộn đã thu vào giữa ScrollView. Lượt trước khi bổ sung assertion hình học cũng đã đạt 3/3 trong 100,23 giây. Các log lịch sử trong build/week07-integration và build/week07-tc03 được Git bỏ qua. Ảnh và số đo chi tiết được lưu cục bộ theo đường dẫn Evidence in trên terminal.

Ghi chú được tổng hợp theo nhóm theo yêu cầu Huy; timeline gốc yêu cầu có phần cá nhân của từng thành viên.
