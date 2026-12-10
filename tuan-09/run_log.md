# Nhật ký nghiệm thu tuần 9

Ngày 10/12/2026, chạy ba lượt liên tiếp trên A4_API33 với Appium bằng lệnh pytest trong README. Mỗi lượt thu thập bốn test và đóng đủ bốn session. Sau lượt đầu, bổ sung log trạng thái focus và ảnh lỗi TAB, giữ nguyên điều kiện đạt.

| Lượt | KB01A TAB | KB01B ENTER | KB02 BACK | KB03 hide_keyboard | Exit code | Thời gian |
|---|---|---|---|---|---|---|
| 1 | FAIL | PASS | PASS | PASS | 1 | 79.73 s |
| 2 | FAIL | PASS | PASS | PASS | 1 | 75.06 s |
| 3 | FAIL | PASS | PASS | PASS | 1 | 74.90 s |

KB01A hết 20 giây chờ Password nhận focus. Ở lượt 2 và 3, sau TAB, Username vẫn có focus, Password và LOGIN không có focus, bàn phím vẫn hiện. Giữ nguyên kỳ vọng chuyển focus theo bài Vân Anh. Chưa xác định nguyên nhân khiến hành vi khác kỳ vọng.

KB01B xác nhận bàn phím ẩn và vẫn ở Login. KB02 và KB03 xác nhận bàn phím ẩn tại CHECKOUT, tiêu đề và First Name giữ nguyên.

Log và JUnit XML từng lượt lưu cục bộ trong build/week09-integration. Ảnh lỗi TAB và ảnh các lượt kiểm thử lưu trong build/week09-kb02. Phạm vi nghiệm thu là bài bàn phím tuần 9.
