# Tuần 7 — A4: Kiểm thử đổi chế độ Grid/List

## 1. Phạm vi và cơ sở chốt test case

- Ứng dụng: Swag Labs Android 2.7.1, package `com.swaglabsmobileapp`.
- Thiết bị khảo sát: Emulator `A4_API33`, Android API 33, màn hình 1080 × 2340.
- Công cụ: Appium 3.8.0, UiAutomator2, Appium Python Client; phiên khảo sát dùng `noReset=True`, không xóa dữ liệu ứng dụng.
- Ngày kiểm chứng: 27/10/2026. Đã trực tiếp điều khiển ứng dụng, đọc UI hierarchy, chụp màn hình và kiểm tra bằng assertion.
- Chức năng chính: nút Toggle trên PRODUCTS. Đăng nhập là tiền điều kiện.
- Ba test case được chốt sau khảo sát. Ngày 27/11/2026 đã tích hợp TC01 của Vân Anh–Ánh Nguyệt, TC02 của Thanh Hiền với TC03 của Huy trong `test_toggle_view.py`. Bài gốc Khôi Nguyên gửi là Đăng xuất; phần kiểm chứng hình học Toggle đã được Codex bổ sung theo yêu cầu Huy. Kết quả khảo sát cũ ở mục 8 được giữ làm lịch sử.

## 2. Chuẩn bị và dữ liệu

1. Khởi động A4_API33; ADB phải nhận thiết bị với trạng thái `device` và Android boot hoàn tất.
2. Khởi động Appium tại `http://127.0.0.1:4723`, UiAutomator2 tải được.
3. Dùng Python `.venv-app` của repository. Đóng session Inspector trước khi chạy test.
4. Đăng nhập bằng `standard_user` / `secret_sauce`; chờ PRODUCTS hiển thị.
5. Đóng menu/hộp thoại nếu có; đưa danh sách về đầu; không đổi bộ lọc/thứ tự sắp xếp trong các test này.
6. Mỗi test tự xác nhận và chuẩn bị chế độ ban đầu; không phụ thuộc test trước. Không mặc định mỗi lần mở app đều là Grid: khảo sát dùng dữ liệu hiện có.
7. Sản phẩm đối chiếu ở đầu danh sách trong môi trường đã kiểm tra:

| Sản phẩm | Giá quan sát được |
|---|---|
| Sauce Labs Backpack | $29.99 |
| Sauce Labs Bike Light | $9.99 |

Lưu dữ liệu tên–giá trước thao tác rồi đối chiếu sau thao tác. Giá trên là bằng chứng của APK khảo sát, không thay cho việc đọc dữ liệu trước test.

## 3. Locator đã xác nhận trực tiếp

| Phần tử | Chiến lược | Giá trị | Lưu ý |
|---|---|---|---|
| Username | `AppiumBy.ACCESSIBILITY_ID` | `test-Username` | Dùng nếu đang ở màn hình đăng nhập |
| Password | `AppiumBy.ACCESSIBILITY_ID` | `test-Password` | Nhập mật khẩu hợp lệ |
| LOGIN | `AppiumBy.ACCESSIBILITY_ID` | `test-LOGIN` | Nút đăng nhập |
| Vùng cuộn sản phẩm | `AppiumBy.ACCESSIBILITY_ID` | `test-PRODUCTS` | Là ScrollView, không phải chữ tiêu đề |
| Toggle | `AppiumBy.ACCESSIBILITY_ID` | `test-Toggle` | `clickable=true`, bounds quan sát `[805,335][915,445]` |
| Các thẻ sản phẩm | `AppiumBy.ACCESSIBILITY_ID` | `test-Item` | Dùng `find_elements`, không dùng một phần tử duy nhất |
| Tên sản phẩm trong thẻ | `AppiumBy.ACCESSIBILITY_ID` | `test-Item title` | Tìm trong phạm vi từng thẻ |
| Giá trong thẻ | `AppiumBy.ACCESSIBILITY_ID` | `test-Price` | Tìm trong phạm vi từng thẻ |
| Chữ PRODUCTS | `AppiumBy.XPATH` | `//android.widget.TextView[@text="PRODUCTS"]` | Không có content-desc; `clickable=false`; khác vùng `test-PRODUCTS` |

XPath tương đương để lấy các thẻ: `//*[@content-desc="test-Item"]`.
Nếu nhiều phần tử khớp, phải lọc/giới hạn đúng vùng PRODUCTS. Khi lấy thẻ đầu, sắp xếp các thẻ đang hiển thị theo `(y, x)`, không dựa mù quáng vào thứ tự trả về.

## 4. Cách xác nhận bố cục và lệnh chờ

### Bằng chứng đo được

| Chế độ | Thẻ Backpack | Thẻ Bike Light | Nhận xét |
|---|---|---|---|
| Grid | x=28, y=508, rộng=501, cao=1126 | x=557, y=508, rộng=501, cao=1126 | Hai thẻ cùng hàng, hai cột |
| List | x=28, y=508, rộng=1025, cao=341 | x=28, y=904, rộng=1025, cao=341 | Hai thẻ cùng vị trí ngang, xếp dọc |

Các số trên là mốc khảo sát trên thiết bị này, không phải tọa độ cần hard-code cho mọi máy.

### Quy tắc triển khai

- Dùng `find_elements`, `.location`, `.size` trên thẻ sản phẩm hiện đang hiển thị. Với hai sản phẩm đầu, xác nhận đúng tên và có đủ hai thẻ trước khi đo.
- Grid: hai thẻ đầu có y gần nhau, x khác nhau; bề rộng mỗi thẻ nhỏ hơn rõ rệt bề rộng vùng sản phẩm.
- List: hai thẻ đầu có x gần nhau, thẻ thứ hai nằm dưới thẻ thứ nhất; bề rộng thẻ lớn hơn rõ rệt so với Grid.
- Có thể dùng sai số tọa độ 10 px trên cấu hình khảo sát; khi thay thiết bị cần đánh giá lại sai số/tỷ lệ kích thước.
- Dùng `WebDriverWait` tối đa 20–30 giây, polling phù hợp, không dùng `time.sleep()`.
- Trước nhấn Toggle: chờ hiển thị và enabled. Sau nhấn: chờ bố cục đích cùng dữ liệu đối chiếu đã sẵn sàng.
- `EC.presence_of_all_elements_located` chỉ hỗ trợ chờ có phần tử; chưa đủ chứng minh bố cục mới hoặc tất cả phần tử đều nhìn thấy.
- Đã quan sát XML lấy ngay sau click vẫn là Grid nhưng screenshot kế tiếp đã là List. Có thời điểm danh sách thẻ chưa đủ trong lúc dựng lại giao diện. Trong điều kiện chờ, thiếu thẻ hoặc stale là trạng thái chưa sẵn sàng, cần tìm lại; không bấm Toggle thêm để làm test đạt.
- Đọc một snapshot nhất quán cho mỗi lần đánh giá điều kiện; tránh lấy hai snapshot rồi kết luận dựa trên dữ liệu trộn.
- Phần chuẩn bị có thể nhấn Toggle để về trạng thái ban đầu; phần thao tác kiểm thử TC01/TC02 chỉ nhấn một lần.

## 5. TC01 — Chuyển Grid sang List

**Loại:** Positive. **Phụ trách:** Vân Anh và Ánh Nguyệt.

**Mục tiêu:** Một lần nhấn Toggle ở Grid chuyển sang List, giữ dữ liệu sản phẩm đối chiếu.

**Tiền điều kiện:** Session hoạt động, đăng nhập hợp lệ, PRODUCTS hiển thị, ở đầu danh sách và đã xác nhận Grid. Nếu ban đầu là List, phần setup chuyển về Grid rồi chờ xác nhận.

| Bước | Thực hiện | Kết quả mong đợi |
|---|---|---|
| 1 | Lấy hai thẻ đầu, xác nhận tên và bố cục Grid; lưu tên–giá | Hai thẻ nằm cạnh nhau, dữ liệu đọc được |
| 2 | Chờ Toggle hiển thị và enabled | Nút sẵn sàng |
| 3 | Nhấn `test-Toggle` đúng một lần | Thao tác được gửi thành công |
| 4 | Tìm lại thẻ và chờ điều kiện List | Hai thẻ xếp dọc, rộng theo bố cục List |
| 5 | Đối chiếu tên–giá và PRODUCTS | Tên–giá hai sản phẩm giữ nguyên; vẫn ở PRODUCTS |

**PASS:** Tất cả assertion bước 4–5 đạt trong timeout. Click thành công hoặc chỉ tìm thấy PRODUCTS chưa đủ để PASS.

**FAIL:** Hết timeout mà chưa thành List; sai/mất dữ liệu đối chiếu khi đã ổn định; rời PRODUCTS ngoài ý muốn.

## 6. TC02 — Chuyển List sang Grid

**Loại:** Positive. **Phụ trách:** Bùi Thanh Hiền và Khôi Nguyên.

**Mục tiêu:** Một lần nhấn Toggle ở List chuyển sang Grid, giữ dữ liệu sản phẩm đối chiếu.

**Tiền điều kiện:** Tương tự TC01 nhưng đã xác nhận List. Nếu đang Grid, setup chuyển sang List rồi chờ xác nhận. Chạy được riêng, không cần TC01 chạy trước.

| Bước | Thực hiện | Kết quả mong đợi |
|---|---|---|
| 1 | Lấy hai thẻ đầu, xác nhận List; lưu tên–giá | Các thẻ xếp dọc, dữ liệu đọc được |
| 2 | Chờ Toggle hiển thị và enabled | Nút sẵn sàng |
| 3 | Nhấn `test-Toggle` đúng một lần | Thao tác được gửi thành công |
| 4 | Tìm lại thẻ và chờ điều kiện Grid | Hai thẻ đầu nằm cạnh nhau cùng hàng |
| 5 | Đối chiếu tên–giá và PRODUCTS | Dữ liệu giữ nguyên; vẫn ở PRODUCTS |

**PASS:** Assertion Grid và dữ liệu đạt trong timeout.

**FAIL:** Hết timeout mà chưa thành Grid; sai/mất dữ liệu khi ổn định; rời PRODUCTS ngoài ý muốn.

## 7. TC03 — Nhấn nhầm tiêu đề PRODUCTS không kích hoạt Toggle

**Loại:** Negative theo nghĩa thao tác sai/kiểm tra không kích hoạt ngoài ý muốn. **Phụ trách:** Huy.

**Căn cứ:** Tiêu đề thực tế là TextView `clickable=false`, bounds `[28,356][360,425]`. Đã tap tâm `(194,390)` bằng `mobile: clickGesture`; ứng dụng giữ Grid. Toggle thật vẫn chuyển sang List sau đó.

**Tiền điều kiện:** Đăng nhập hợp lệ, đầu danh sách, Grid đã xác nhận; tiêu đề hiển thị, tâm tiêu đề nằm ngoài Toggle.

| Bước | Thực hiện | Kết quả mong đợi |
|---|---|---|
| 1 | Xác nhận Grid, lưu tên–giá hai sản phẩm | Trạng thái đầu hợp lệ |
| 2 | Tìm chữ PRODUCTS bằng XPath; đọc vị trí/kích thước | Xác định được vùng tiêu đề, không phải ScrollView |
| 3 | Tap tâm tiêu đề bằng `mobile: clickGesture` | Tap nhầm được thực hiện; không giả lập tap bằng cách bỏ qua thao tác |
| 4 | Poll trạng thái trong ít nhất 3 giây tính từ sau tap | Mỗi mẫu kiểm tra vẫn Grid, PRODUCTS tồn tại, tên–giá giữ nguyên |
| 5 | Nhấn Toggle thật một lần; chờ List | List xuất hiện; chức năng vẫn phản hồi |

**PASS:** Không phát hiện thay đổi ngoài ý muốn trong cửa sổ quan sát và Toggle thật hoạt động ở bước 5.

**FAIL:** Bất kỳ mẫu nào đổi sang List, rời PRODUCTS hoặc thay dữ liệu ngoài ý muốn; Toggle thật không hoạt động trong timeout.

**Cách triển khai bước 4:** Dùng mốc `time.monotonic()` và polling qua `WebDriverWait`, không `time.sleep()`. Không dùng ngay `until(is_grid)` vì sẽ kết thúc tức thì. Assertion vi phạm phải làm test FAIL, không được nuốt assertion thành lần polling thất bại để sau đó PASS. Nếu không lấy được đủ mẫu trạng thái thì không kết luận PASS. Kiểm tra theo mẫu trong 3 giây không chứng minh được mọi thay đổi tức thời nằm giữa hai mẫu.

**Giới hạn phân loại:** Đây không phải kiểm tra từ chối dữ liệu nhập, không kỳ vọng alert/thông báo lỗi. Phù hợp yêu cầu Timeline có một trường hợp “thao tác sai”. Nếu giảng viên dùng định nghĩa Negative chặt hơn, cần xác nhận cách phân loại; không tự thêm yêu cầu ứng dụng phải báo lỗi khi nhấn tiêu đề.

## 8. Kết quả khảo sát thực tế

Phiên khảo sát Appium: `5a6d7e3d-ea45-42f1-bdfb-2b531797ac99`.

| Trường hợp | Kết quả xác minh |
|---|---|
| TC01 | PASS: Grid → List; Backpack $29.99 và Bike Light $9.99 giữ nguyên |
| TC02 | PASS: List → Grid; hai tên–giá giữ nguyên |
| TC03 | PASS: 7 mẫu kiểm tra trong khoảng quan sát ít nhất 3 giây đều giữ Grid và dữ liệu; sau đó Toggle thật chuyển được List |

Script xác minh hoàn tất exit code 0. Đây là kiểm chứng hành vi liên tiếp trong một session, chưa phải nghiệm thu ba bài pytest độc lập hoặc kiểm chứng PowerShell ngoài Codex. Sau khảo sát đã đưa giao diện về Grid.

Bằng chứng cục bộ (thư mục build được Git bỏ qua, không phải file bắt buộc nộp):

- `build/week07-inspection/initial.xml`, `initial.png`: trạng thái Grid trước khảo sát.
- `build/week07-inspection/list_settled.xml`, `list_settled.png`: List ổn định.
- `build/week07-inspection/TC01.xml`, `TC02.xml`: hierarchy lúc xác minh hai chiều.
- `build/week07-inspection/verified-results.json`: kết quả assertion và tọa độ.

## 9. Kế hoạch ban đầu trước khi tích hợp (lịch sử)

1. Ánh Nguyệt rà soát/chốt đặc tả này với cả nhóm trước khi viết bài nộp; Huy xác nhận cách phân loại TC03 nếu cần.
2. Vân Anh bàn giao locator; Khôi Nguyên và Ánh Nguyệt thống nhất hàm kiểm chứng bố cục.
3. Hai cặp triển khai TC01/TC02; Huy triển khai TC03 trong `test_toggle_view.py`, tự chuẩn bị trạng thái và đóng session đúng cách.
4. Vân Anh thực nghiệm LOGIN rồi tìm PRODUCTS không Wait/có Wait; ghi kết quả thật, không cố tạo FAIL.
5. Hiền tổng hợp `notes.md`, mỗi người tự viết kiến thức đã học, câu trả lời phần đọc, nhận xét thí nghiệm và khai báo AI nếu có.
6. Huy chạy từng test riêng, cả bộ và lặp lại từ PowerShell mới; hoàn thiện tài liệu rồi nộp nhánh `week-07`. Chưa commit/push trong lượt khảo sát này.

## 10. Kiểm tra bổ sung của bản tích hợp ngày 27/11/2026

TC01 và TC02 kiểm tra đủ 6 sản phẩm của APK bằng cách cuộn và ghép tên–giá trước/sau Toggle, kế thừa bài Vân Anh. Hai sản phẩm đầu tiếp tục được dùng để đo Grid/List bằng location và size. Mỗi test tự chuẩn bị trạng thái đầu và chỉ nhấn Toggle một lần trong bước kiểm thử chính. Đọc kết quả nghiệm thu mới trong README.md và INTEGRATION_REVIEW.md.

## Kiểm chứng hình học bổ sung của TC02

Sau List → Grid, đọc mới location/size của hai thẻ. Assert hai thẻ có độ lệch y ≤ 10 px, khoảng cách x > 25% bề rộng vùng sản phẩm, mỗi thẻ rộng < 65% vùng sản phẩm và hẹp hơn thẻ cùng tên lúc List. Các số đo trước/sau được lưu trong JSON và in trên terminal.
