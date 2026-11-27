# Rà soát bài tuần 7 ngày 27/11/2026

## Nguồn và quyết định tích hợp

| Gói | Nội dung nhận | Xử lý |
|---|---|---|
| VanAnh_Week7.zip | tc01_toggle.py, công cụ khảo sát, test_login_wait.py, XML và 5 ảnh | Giữ mục tiêu Grid → List và kiểm tra đủ 6 tên–giá. Bổ sung chuẩn bị Grid độc lập, đăng nhập có Wait, giới hạn vùng cuộn và chuyển thành pytest. |
| Tuan7_Anhnguyet.zip | test_tc01.py, testcases.md, notes.md, README, ảnh/log, venv | Kết hợp kiểm tra bố cục và hai sản phẩm đầu với bài Vân Anh. Loại time.sleep(2), dùng locator test-Toggle đã kiểm chứng. Bản script chạy ngay khi import được chuyển thành hàm pytest. Venv riêng được bỏ qua khi giải nén. |
| tuan07_TH.rar | test_T02.py, note.md | Giữ List → Grid và đối chiếu tên–giá. Dùng chung fixture Appium, chuẩn bị trạng thái độc lập và kiểm tra location/size. Bản gốc cần app đã đăng nhập và không có fixture driver khi chạy pytest; khối main bắt lỗi rồi kết thúc bình thường. Bản tích hợp truyền lỗi cho pytest. |
| BuiLeKhoiNguyen_Week7.zip | test_02.py và testcases.md về Đăng xuất | Lệch phân công Toggle. Chưa đưa các test Đăng xuất vào bộ tuần 7. Bản gốc còn trỏ app/swag-labs.apk không được gửi và noReset=False. Huy yêu cầu Codex bổ sung phần kiểm chứng bố cục còn thiếu trong TC02. Đã bổ sung assertion tọa độ, bề rộng tương đối và đối chiếu bề rộng List/Grid theo cùng tên sản phẩm. |
| Bài Huy đang có | TC03, hàm đo snapshot, fixture và tài liệu | Giữ kịch bản thao tác sai, dùng chung hàm đo/chuẩn bị và đóng session. |

Bản gốc giải nén nằm tại build/week07-integration/incoming, được Git bỏ qua. Các gói gốc trong Downloads vẫn giữ nguyên. Bộ pytest chính thức chỉ thu thập 3 test trong test_toggle_view.py. Những script bản gốc chưa chạy nguyên trạng; kiểm chứng thực tế thực hiện trên bộ đã tích hợp.

## Phạm vi kiểm chứng

- TC01 Grid → List và TC02 List → Grid kiểm tra hình học hai thẻ đầu, đủ 6 sản phẩm và tên–giá giữ nguyên.
- TC03 tap tiêu đề PRODUCTS, quan sát Grid và dữ liệu trong ít nhất 3 giây, sau đó nhấn Toggle thật để xác nhận List.
- Mỗi test tạo và đóng session riêng, tự chuẩn bị chế độ ban đầu. forceAppLaunch=True mở lại ứng dụng, noReset=True giữ dữ liệu.
- Các test cần đầu danh sách có Backpack và Bike Light như đặc tả. Nếu dữ liệu đã được sắp xếp khác, điều kiện chuẩn bị có thể timeout; cần đưa cách sắp xếp về cấu hình mặc định trước khi demo.
- Trong lượt tích hợp đầu, thao tác cuộn vùng sát đáy màn hình đưa Android sang Recent Apps/Home. Đã thu vùng gesture vào giữa ScrollView. Log lỗi được giữ tại build/week07-integration/run1.log.

## Hoàn thiện theo yêu cầu Huy

Phần hình học TC02 được bổ sung bởi Codex theo yêu cầu Huy. notes.md sử dụng ghi chú kỹ thuật chung. Nội dung ghi chú gốc của thành viên vẫn có trong thư mục incoming cục bộ. Kết quả cuối và thí nghiệm Wait được ghi trong README.md và notes.md.
