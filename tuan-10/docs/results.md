# Kết quả kiểm chứng

AVD 1 chạy ngày 12/12/2026 bằng Appium trên A4_API33, Android 13 / API 33, Swag Labs 2.7.1 (versionCode 12). Bốn session đóng thành công. Pytest báo 3 PASS, 1 FAIL trong 83,61 giây, mã thoát 1.

| Test | AVD 1 | AVD 2 |
|---|---|---|
| KB01A TAB | FAIL – Username vẫn có focus, Password chưa nhận focus sau 20 giây, bàn phím vẫn hiện | FAIL – Username vẫn giữ focus, Password không nhận focus |
| KB01B ENTER | PASS | PASS |
| KB02 BACK | PASS | PASS |
| KB03 hide_keyboard | PASS | PASS |

Xem reports/t10_avd1.txt và reports/avd1.xml. Thu thập hai tham số được 8 test. Chọn riêng avd2 thu được 4 test.

AVD 2 do Vân Anh chạy ngày 14/12/2026 trên máy riêng, Android 17/API 37, 1080×2400. Cùng fixture, 4 test và Swag Labs 2.7.1 (versionCode 12). Kết quả 3 PASS, 1 FAIL trong 100,46 giây. Xem [log AVD 2](../reports/t10_avd2.txt), [JUnit](../reports/avd2.xml) và [cấu hình](avd_2.md). Hai AVD được chạy qua hai lần gọi pytest riêng.
