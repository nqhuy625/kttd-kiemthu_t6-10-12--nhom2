# Ghi chú tuần 9 – A4

Dùng Explicit Wait để xác nhận focus và trạng thái bàn phím. Sau BACK hoặc hide_keyboard(), kiểm tra đồng thời màn hình CHECKOUT và dữ liệu đã nhập. Codex hỗ trợ tích hợp và chạy kiểm chứng theo yêu cầu Huy.

## Ghi chú Ánh Nguyệt gửi kèm

# Ghi chú cá nhân - Tuần 9
- Nội dung thực hiện: Kiểm thử phím ENTER tại màn hình LOGIN.
- File code: test_tc01_enter.py.
- File kịch bản: testcases.md.
- Đã kiểm tra trạng thái bàn phím trước khi gửi ENTER.
- Gửi ENTER đúng một lần.
- Sau thao tác, ứng dụng vẫn ở LOGIN và bàn phím đã đóng.
- Kết quả chạy: PASS.
- Bài học: Cần kiểm tra trạng thái màn hình và bàn phím sau khi gửi phím.
## Kết quả kiểm thử TC01 - ENTER
- Người thực hiện: Ánh Nguyệt
- Test case: TC01B - Kiểm thử phím ENTER
- File kiểm thử: test_tc01_enter.py
- File log: results/test_tc01_enter.log
Kết quả:
- Trước ENTER: bàn phím đang mở.
- Đã gửi phím ENTER đúng một lần.
- Sau ENTER: ứng dụng vẫn ở màn hình LOGIN.
- Bàn phím đã đóng.
Kết luận: PASS
Kiểm thử xác nhận ứng dụng vẫn ở màn hình LOGIN và bàn phím đóng sau khi nhấn ENTER.

Kết quả nghiệm thu máy Huy xem run_log.md.
