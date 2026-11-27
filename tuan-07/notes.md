# Ghi chú kỹ thuật tuần 7 – Nhóm A4

## Nội dung bài nộp

Ba test kiểm tra Toggle trên Swag Labs Android. TC01 chuyển Grid sang List, TC02 chuyển List sang Grid, TC03 kiểm tra nhấn nhầm tiêu đề PRODUCTS rồi xác nhận Toggle thật vẫn hoạt động. Đăng nhập và chuẩn bị bố cục là tiền điều kiện được thực hiện độc lập trong mỗi test.

TC01 tích hợp bài Vân Anh–Ánh Nguyệt, TC02 tích hợp bài Thanh Hiền. Phần kiểm chứng hình học được phân công Khôi Nguyên đã được Codex bổ sung theo yêu cầu của Huy, dựa trên hàm snapshot có sẵn. Gói gốc của Khôi Nguyên kiểm tra Đăng xuất và được giữ trong thư mục kiểm tra cục bộ.

## Kiểm chứng bố cục

Dùng find_elements trong vùng test-PRODUCTS, đọc location và size của các thẻ, lọc thẻ có tên và giá hiển thị. Hai sản phẩm đầu dùng để đo là Backpack và Bike Light. Grid cần hai thẻ cùng hàng, khác cột và chiều rộng nhỏ hơn 65% vùng sản phẩm. List cần hai thẻ cùng cột, xếp dọc và chiều rộng lớn hơn 80% vùng sản phẩm.

TC02 còn đối chiếu chiều rộng từng thẻ trước/sau Toggle, xác nhận thẻ Grid hẹp hơn thẻ List tương ứng. Tên và giá của đủ 6 sản phẩm được thu thập bằng cuộn danh sách và đối chiếu trước/sau TC01/TC02. Snapshot và số đo được lưu trong result.json.

## Câu hỏi phần đọc

- Vì sao dùng Explicit Wait? Thời gian hiển thị giao diện thay đổi giữa các lượt chạy. WebDriverWait kiểm tra điều kiện đến khi đạt hoặc timeout; bài test tìm lại phần tử khi giao diện dựng lại.
- Presence khác visibility và clickable thế nào? Presence xác nhận phần tử có trong hierarchy. Visibility yêu cầu hiển thị. Clickable yêu cầu hiển thị và enabled. Có thẻ chưa chứng minh giao diện đã chuyển chế độ, nên sau Toggle phải chờ điều kiện hình học.
- Vì sao không dùng time.sleep()? Khoảng chờ cố định có thể quá ngắn hoặc làm chậm cả lần giao diện đã sẵn sàng. Code bài nộp dùng điều kiện chờ, TC03 dùng time.monotonic để đo khoảng quan sát sau tap nhầm.

## Lỗi đã sửa khi tích hợp

- Thay time.sleep trong bài TC01 bằng chờ bố cục và dữ liệu.
- Chuyển các script sang pytest, dùng fixture tạo/đóng session và truyền lỗi lên pytest.
- Bổ sung đăng nhập và chuẩn bị chế độ ban đầu để các test tự chạy được.
- Thu vùng gesture vào giữa ScrollView sau khi lượt tích hợp đầu chạm vùng điều hướng và mở Recent Apps/Home.

## Hỗ trợ AI

Huy yêu cầu Codex rà soát, tích hợp, bổ sung phần kiểm chứng bố cục còn thiếu và chạy kiểm chứng thực tế. Đây là ghi chú kỹ thuật chung theo yêu cầu Huy. Log kết quả mới và thí nghiệm được cập nhật cùng bài nộp.

## Thí nghiệm có/không Explicit Wait ngày 27/11/2026

Mỗi lượt tạo session riêng, chuẩn bị PRODUCTS rồi LOGOUT về Login, chờ ô nhập và điền cùng tài khoản standard_user. Sau khi nhấn LOGIN, lượt thứ nhất tìm tiêu đề PRODUCTS ngay; lượt thứ hai dùng WebDriverWait tối đa 30 giây để chờ tiêu đề hiển thị. Cả hai lượt đều đóng session thành công.

| Lượt | Kết quả thực tế | Thời gian từ sau click đến khi đọc xong |
|---|---|---|
| Tìm ngay, không Explicit Wait cho PRODUCTS | Tìm thấy PRODUCTS | 0,954 giây |
| Explicit Wait cho PRODUCTS | Tìm thấy PRODUCTS | 0,953 giây |

Trong hai lượt này giao diện sẵn sàng trước khi lệnh tìm trả về. Appium/UIAutomator2 cũng có cơ chế đồng bộ nội bộ. Mẫu một lượt mỗi cách chưa đo được tỷ lệ lỗi ngẫu nhiên. Explicit Wait biểu đạt rõ điều kiện cần đạt và hỗ trợ những lần giao diện chậm hơn. Chi tiết ở results/wait-experiment.json.
