# Phạm vi kiểm thử Moodle Mobile

Khảo sát đã xác minh nghiệp vụ chính của 15/15 module bằng tài khoản Student trên Android. Mục tiêu 114 test case là kế hoạch triển khai.

| ID | Module | Phụ trách | Số dự kiến | Đã xác minh và lưu ý |
|---|---|---|---:|---|
| M01 | Account | TV1 | 6 | Đăng xuất, đăng nhập lại và xác nhận hồ sơ Student 01. |
| M02 | Course | TV1 | 6 | Mở MANUAL, tự ghi danh ENROL-OPEN và vẫn vào được sau đăng nhập lại. Khóa mới xử lý lỗi khóa ghi danh ban đầu. |
| M03 | Quiz | TV1 | 10 | Làm ba câu, nộp bài, Finished, 10/10, Done. Nút cuối là Submit rồi Submit all and finish. |
| M04 | Assignment | TV2 | 10 | Nộp văn bản và PDF, trạng thái Submitted for grading. |
| M05 | Gradebook | TV2 | 6 | Xem điểm Quiz 10.00. |
| M06 | Calendar | TV2 | 6 | Mở sự kiện của khóa và thấy hạn nộp Assignment. |
| M07 | Forum | TV3 | 9 | Trả lời chủ đề mẫu và tạo chủ đề mới. |
| M08 | Messaging | TV3 | 7 | Xác nhận ping và pong giữa student01 và student02. |
| M09 | Glossary | TV3 | 7 | Đọc Defect, thêm và tìm lại Boundary Value Analysis. |
| M10 | Choice | TV4 | 7 | Chọn Appium, xem phản hồi và đổi sang Selenium. |
| M11 | Feedback | TV4 | 8 | Gửi câu bắt buộc, để trống câu tùy chọn. |
| M12 | Lesson | TV4 | 8 | Đọc nội dung, trả lời đúng và đến cuối bài. |
| M13 | Learning Resources | TV5 | 7 | Đọc Page, chuyển chương Book, mở PDF trong trình xem Android. |
| M14 | Wiki | TV5 | 8 | Đọc, tạo trang và chỉnh sửa nội dung. |
| M15 | Database Activity | TV5 | 9 | Xem, thêm và tìm lại Mobile record. |
| | **Tổng** | | **114** | |

Phạm vi Automation gồm E2E-01 từ Account qua Course và Quiz tới xác minh điểm và hoàn thành. Quản trị Web phục vụ chuẩn bị dữ liệu. Kiểm thử backend, hiệu năng và các plugin ngoài danh sách nằm ngoài phạm vi.
