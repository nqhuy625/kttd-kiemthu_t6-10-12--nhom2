# Nghiệm thu tuần 11

Chạy 12 kịch bản trên A4_API33 (Android 13) với Swag Labs 2.7.1. Mỗi lượt dùng cùng lệnh pytest và xuất báo cáo riêng.

| Lượt | Báo cáo | Kết quả pytest |
|---|---|---|
| 1 | [HTML](run1.html) · [XML](run1.xml) | 13 errors in 132.02s (0:02:12) |
| 2 | [HTML](run2.html) · [XML](run2.xml) | 1 failed, 10 passed, 1 error in 282.71s (0:04:42) |
| 3 | [HTML](run3.html) · [XML](run3.xml) | 1 failed, 11 passed in 236.67s (0:03:56) |

- Lượt 1 gặp hộp thoại System UI không phản hồi. Android được khởi động lại trong lượt này, nên có thêm lỗi Appium khi dịch vụ Android chưa sẵn sàng. Pytest có thể ghi nhiều lỗi trên cùng một test nếu cả phần chạy và dọn phiên gặp lỗi.
- Lượt 2 có một lỗi tạo phiên cho KB02 vì Appium Settings chưa chạy sau 30 giây. KB02 đã PASS ở lượt 3.
- KB01A vẫn FAIL khi phiên Appium chạy được. Sau TAB, Username còn focus và Password chưa nhận focus sau thời gian chờ. Assertion được giữ nguyên.
- Bộ kiểm thử chưa đạt ba lượt liên tiếp toàn PASS.
