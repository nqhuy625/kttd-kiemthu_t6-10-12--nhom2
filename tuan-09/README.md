# Tuần 9 – Bàn phím Android trong Swag Labs

Mở Android Emulator và Appium theo [SETUP.md](SETUP.md). Dùng môi trường Python có pytest, Appium Python Client và Selenium.

```powershell
$env:PYTHONIOENCODING = 'utf-8'
& '.\.venv-app\Scripts\python.exe' -m pytest tuan-09 -v -s
$LASTEXITCODE
```

Thêm `-k kb02` để chạy riêng BACK. Xem [hướng dẫn demo của Huy](DEMO_KB02_HUY.md) và [kết quả nghiệm thu](run_log.md).

| Kịch bản | Tiền điều kiện và thao tác | Kết quả mong đợi |
|---|---|---|
| KB01A – Vân Anh | Tại Login, nhập Username rồi gửi TAB | Focus sang Password, Username giữ nguyên |
| KB01B – Ánh Nguyệt | Nhập tài khoản, Password có focus và bàn phím đang mở, gửi ENTER | Bàn phím ẩn, vẫn ở Login |
| KB02 – Huy | Nhập Huy ở First Name tại CHECKOUT, gửi BACK khi bàn phím đang mở | Bàn phím ẩn, form và dữ liệu giữ nguyên |
| KB03 – Thanh Hiền và Khôi Nguyên | Nhập Hien tại CHECKOUT, gọi hide_keyboard() khi bàn phím đang mở | Bàn phím ẩn, form và dữ liệu giữ nguyên |

Mỗi lượt dùng session riêng, tự chuẩn bị trạng thái và đóng session bằng quit(). Phần tích hợp giữ kỳ vọng của từng bài, thay các fixture riêng bằng fixture của Huy. KB03 dùng Explicit Wait từ bài Khôi Nguyên thay cho chờ cố định trong bài Thanh Hiền. KB01B truyền lỗi assertion cho pytest.
