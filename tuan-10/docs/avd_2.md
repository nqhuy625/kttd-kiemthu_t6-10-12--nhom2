# AVD 2



AVD: Medium_Phone_API_37.0

Serial: emulator-5554

Android: 17

API: 37

Physical size: 1080x2400

Swag Labs: versionName=2.7.1, versionCode=12



# Kết quả chạy 14/12/2026 (Appium, UiAutomator2)



Pytest: 3 PASS, 1 FAIL trong 100,46 giây, mã thoát 1. Bốn session đóng thành công.



- KB01A TAB: FAIL. Username vẫn focused=true, Password focused=false, LOGIN focused=false, bàn phím vẫn hiện. Lỗi ở assertion (TAB không chuyển focus), không phải lỗi cấu hình.

- KB01B ENTER: PASS

- KB02 BACK: PASS

- KB03 hide_keyboard: PASS



Kiểm tra thủ công: gửi adb shell input keyevent 61 (TAB) khi con trỏ ở Username; ảnh sau TAB (sau_tab.png) cho thấy focus vẫn ở Username, Password chưa nhận focus, bàn phím vẫn hiện. Trùng với kết quả test KB01A.



Bằng chứng: reports/t10_avd2.txt, reports/avd2.xml, reports/evidence_avd2/ (tab-failure.png do test lưu, truoc_tab.png và sau_tab.png chụp thủ công).
