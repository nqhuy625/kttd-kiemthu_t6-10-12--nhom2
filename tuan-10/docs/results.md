# Kết quả kiểm chứng

AVD 1 chạy ngày 12/12/2026 bằng Appium trên A4_API33, Android 13 / API 33, Swag Labs 2.7.1 (versionCode 12). Bốn session đóng thành công. Pytest báo 3 PASS, 1 FAIL trong 83,61 giây, mã thoát 1.

| Test | AVD 1 | AVD 2 |
|---|---|---|
| KB01A TAB | FAIL – Username vẫn có focus, Password chưa nhận focus sau 20 giây, bàn phím vẫn hiện | Chờ Vân Anh |
| KB01B ENTER | PASS | Chờ Vân Anh |
| KB02 BACK | PASS | Chờ Vân Anh |
| KB03 hide_keyboard | PASS | Chờ Vân Anh |

Xem reports/t10_avd1.txt và reports/avd1.xml. Thu thập hai tham số được 8 test. Chọn riêng avd2 thu được 4 test.
