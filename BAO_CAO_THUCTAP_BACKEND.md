# TRƯỜNG CAO ĐẰNG CÔNG THƯƠNG TP. HỒ CHÍ MINH
# KHOA CÔNG NGHỆ THÔNG TIN
# NGÀNH CÔNG NGHỆ PHẦN MỀM
# ---------------o0o---------------

# BÁO CÁO THỰC TẬP TỐT NGHIỆP
# ĐỀ TÀI: PHÁT TRIỂN HỆ THỐNG BACKEND RESTFUL API & REAL-TIME SERVICES CHO DỰ ÁN MINIMART
# TẠI CÔNG TY TNHH SONIX

# Học viên thực hiện: Nguyễn Trúc Trường
# MSSV: 2123110167
# Lớp: CCQ2311E
# Hệ đào tạo: Cao Đẳng chính quy
# Người hướng dẫn khoa học: ThS. Trần Nhật Nam
# Mentor tại doanh nghiệp: Trần Văn Phước

# TP. Hồ Chí Minh, năm 2026

---

## LỜI CẢM ƠN

Kính gửi Ban Lãnh đạo Công ty TNHH SONIX cùng Thầy hướng dẫn ThS. Trần Nhật Nam và Mentor hướng dẫn Trần Văn Phước,

Trong thời gian thực tập tại Công ty TNHH SONIX, em đã có cơ hội được tiếp cận với môi trường làm việc thực tế, chuyên nghiệp và năng động. Đây là khoảng thời gian vô cùng ý nghĩa, giúp em vận dụng những kiến thức đã học trên giảng đường vào thực tiễn công việc, đồng thời tích lũy thêm nhiều kiến thức chuyên môn sâu rộng về phát triển hệ thống backend, xây dựng API và quản trị cơ sở dữ liệu.

Trước hết, em xin bày tỏ lòng biết ơn sâu sắc đến ThS. Trần Nhật Nam đã tận tình hướng dẫn, định hướng kỹ thuật và hỗ trợ em trong suốt quá trình thực tập cũng như trong quá trình thực hiện báo cáo này. Những góp ý quý báu, sự quan tâm và định hướng của Thầy đã giúp em hiểu rõ hơn về nghiệp vụ phát triển phần mềm, hoàn thiện cấu trúc mã nguồn và nâng cao khả năng tự học của bản thân.

Em cũng xin gửi lời cảm ơn chân thành đến Ban Lãnh đạo cùng toàn thể các anh chị tại Công ty TNHH SONIX đã tạo điều kiện thuận lợi, hỗ trợ và giúp đỡ em trong suốt thời gian thực tập. Em vô cùng biết ơn anh Trần Văn Phước đã trực tiếp hướng dẫn, định hướng kỹ thuật và chia sẻ những kinh nghiệm quý giá về quy trình làm việc thực tế, giúp em hiểu rõ hơn về tác phong làm việc chuyên nghiệp của một kỹ sư phần mềm.

Những kiến thức, kỹ năng và kinh nghiệm mà em tích lũy được trong thời gian thực tập tại công ty sẽ là hành trang quan trọng giúp em tiếp tục hoàn thiện bản thân, nâng cao năng lực chuyên môn và sẵn sàng cho các công việc trong tương lai.

Xin chân thành cảm ơn!

---

## MỤC LỤC
1. CHƯƠNG 1: TỔNG QUAN
   - I. GIỚI THIỆU CHUNG
   - II. TỔNG QUAN VỀ CÔNG TY THỰC TẬP
2. CHƯƠNG 2: NỘI DUNG CÔNG VIỆC THỰC TẬP TẠI CÔNG TY
   - I. NỘI DUNG NHIỆM VỤ CHÍNH ĐƯỢC GIAO TRONG QUÁ TRÌNH THỰC TẬP
   - II. QUY TRÌNH TRIỂN KHAI DỰ ÁN TẠI CÔNG TY TNHH SONIX
   - III. VAI TRÒ VÀ QUY TRÌNH THỰC HIỆN CÔNG VIỆC HẰNG NGÀY
   - IV. KIẾN TRÚC VÀ CÁC CÔNG NGHỆ BACKEND SỬ DỤNG
   - V. THIẾT KẾ CƠ SỞ DỮ LIỆU (DATABASE SCHEMA)
   - VI. BẢNG MÔ TẢ HỆ THỐNG RESTFUL API
   - VII. NHẬT KÝ HOẠT ĐỘNG THỰC TẬP (8 TUẦN)
3. CHƯƠNG 3: KẾT LUẬN TRONG QUÁ TRÌNH THỰC TẬP
   - 3.1. Kiến thức và kĩ năng đạt được
   - 3.1.1. Kỹ năng
   - 3.1.2. Kiến thức
   - 3.2. Khuyết điểm và hạn chế
   - 3.3. Đánh giá kết quả và định hướng phát triển tương lai
4. TÀI LIỆU THAM KHẢO
5. DANH MỤC HÌNH ẢNH

---

## DANH MỤC HÌNH ẢNH

Hình 1: Quy trình phát triển phần mềm tại Công ty TNHH SONIX........................................................................... 5
Hình 2: Quy trình thực hiện công việc hằng ngày của Lập trình viên Backend........................................................... 7
Hình 3: Kiến trúc tổng thể của hệ thống MiniMart................................................................................................... 9
Hình 4: Các công nghệ được sử dụng trong dự án MiniMart.......................................................................................... 11
Hình 5.3: Ảnh cấu hình database Postgresql.............................................................................................................. 13
Hình 6: Ảnh test API đăng nhập JWT trên Postman................................................................................................... 15
Hình 9.2: Ảnh log ghi nhận backend gửi request chứa tọa độ sang API của Goong Maps.............................................. 17
Hình 10. Ảnh Postman WebSocket client kết nối thành công tới cổng ws://localhost:8000/ws/support/............................ 19
Hình 10.1. Giao diện Django Admin hiển thị bảng SupportMessage lưu trữ...................................................................... 21
Hình 10.3. Terminal chạy script Python sử dụng BeautifulSoup cào dữ liệu từ BachHoaXanh/Winmart và import.................. 23
Hình 11. Postman gọi API /api/forgot-password/ nhập email và nhận thông báo gửi mã OTP thành công.............................. 25
Hình 11.1. Ảnh chụp thư thực tế gửi từ Django về Gmail chứa mã xác thực 6 chữ số........................................................ 27
Hình 11.2. Postman hiển thị lỗi 429 Too Many Requests kèm thông báo bắt đợi khi gửi đăng nhập/gửi OTP.......................... 29
Hình 12. Postman gọi API đặt hàng chọn thanh toán VNPay, trả về link thanh toán payment_url....................................... 31
Hình 12.1. Log terminal Backend ghi nhận VNPay IPN gọi về và trả về mã thành công {"RspCode": "00"}........................... 33
Hình 12.2. Terminal chạy pytest hiển thị kết quả pass 100% tất cả các testcase kiểm thử tự động của Backend.................... 35
Hình 12.3. Firebase Authentication đã bật các provider Google, Facebook và Phone......................................................... 37
Hình 12.4. Firebase lưu danh sách tài khoản đã đăng nhập, hiển thị provider tương ứng................................................. 39
Hình 12.5. Backend Django đọc đường dẫn service account Firebase và bucket storage từ file .env................................ 41

---

## CHƯƠNG 1: TỔNG QUAN

### I. GIỚI THIỆU CHUNG
- **Họ và tên học viên:** Nguyễn Trúc Trường
- **MSSV:** 2123110167
- **Lớp:** CCQ2311E
- **Hệ đào tạo:** Cao Đẳng chính quy
- **Ngành:** Công nghệ Phần mềm

#### 1. Lý do chọn đi thực tập
Thực tập tốt nghiệp là cầu nối quan trọng giúp sinh viên chuyển dịch từ kiến thức học thuật sang kỹ năng thực tế tại doanh nghiệp. Đặc biệt trong ngành Công nghệ Phần mềm, công nghệ luôn đổi mới không ngừng. Việc thực tập tại doanh nghiệp giúp sinh viên nắm bắt quy trình làm việc thực tế, làm quen với cách giải quyết các bài toán kỹ thuật phức tạp dưới áp lực thời gian, đồng thời tích lũy kỹ năng làm việc nhóm, giao tiếp và giải quyết xung đột. Bản thân em lựa chọn định hướng phát triển Backend Developer, việc thực tập tại một doanh nghiệp công nghệ giúp em cọ xát với các khái niệm thực tế như thiết kế hệ thống chịu tải, bảo mật APIs, tối ưu hóa câu lệnh SQL và triển khai hệ thống thông qua Docker Container.

#### 2. Thông tin đơn vị thực tập
- **Tên công ty:** Công ty TNHH SONIX
- **Tên tiếng Anh:** SONIX Co., Ltd.
- **Vị trí thực tập:** Sinh viên thực tập phát triển phần mềm - Backend Developer.

### II. TỔNG QUAN VỀ CÔNG TY THỰC TẬP

#### 1. Giới thiệu công ty
- **Tên công ty:** CÔNG TY TNHH SONIX
- **Địa chỉ:** 602 - 602A Cộng Hòa, Phường Tân Bình, Thành phố Hồ Chí Minh, Việt Nam.
- **Điện thoại:** (+84) 028 3636 0890
- **Email:** info@sonix.vn
- **Website:** https://sonix.vn

#### 2. Văn hóa làm việc ở công ty
Công ty TNHH Sonix có môi trường làm việc cởi mở, tôn trọng cá nhân và tập trung vào hiệu suất. Nhân viên và thực tập sinh được khuyến khích đặt câu hỏi và phản biện để hoàn thiện chất lượng sản phẩm.
- **Giờ giấc làm việc:** 
  - Buổi sáng: 8:30 – 12:00
  - Buổi chiều: 13:00 – 17:30 (Từ thứ Hai đến thứ Bảy).
- **Môi trường làm việc:** Thực tập sinh được làm việc trực tiếp với các Mentor có kinh nghiệm, tham gia các buổi review code định kỳ và các buổi hướng dẫn kỹ thuật chuyên sâu.

#### 3. Phạm vi thực tập
- **Phòng ban thực tập:** Bộ phận Phát triển Phần mềm (Software Development Division).
- **Người hướng dẫn trực tiếp:** Anh Trần Văn Phước.
- **Đề tài thực tập:** Phát triển hệ thống Backend RESTful API & Real-time Services cho dự án MiniMart (Hệ thống quản lý và bán hàng siêu thị mini đa nền tảng).

#### 4. Kết cấu báo cáo thực tập
- **Chương 1: Tổng quan** (Trình bày lý do thực tập, thông tin công ty Sonix và phạm vi thực hành).
- **Chương 2: Nội dung công việc thực tập tại công ty** (Nêu chi tiết kiến trúc, thiết kế database, bảng API, nhật ký 8 tuần và các giải pháp đã triển khai).
- **Chương 3: Kết luận** (Tổng kết kiến thức, kỹ năng đạt được cùng các hạn chế và hướng đi tương lai).

---

## CHƯƠNG 2: NỘI DUNG CÔNG VIỆC THỰC TẬP TẠI CÔNG TY

### I. NỘI DUNG NHIỆM VỤ CHÍNH ĐƯỢC GIAO TRONG QUÁ TRÌNH THỰC TẬP
Trong suốt quá trình thực tập tại SONIX với dự án **MiniMart**, em được giao đảm nhận vai trò **Kỹ sư phát triển Backend (Backend Developer)**. Các nhiệm vụ chính bao gồm:
1. **Thiết kế cơ sở dữ liệu:** Xây dựng cơ sở dữ liệu quan hệ tối ưu trên hệ quản trị cơ sở dữ liệu **PostgreSQL** để lưu trữ thông tin sản phẩm, danh mục, giỏ hàng, đơn hàng, hóa đơn, voucher, hỗ trợ chat và thông báo đẩy.
2. **Xây dựng API RESTful:** Viết toàn bộ hệ thống API phục vụ Client Mobile App thông qua **Django REST Framework (DRF)**, tích hợp xác thực bảo mật bằng **JSON Web Token (JWT)** và đăng nhập một chạm qua **Firebase Auth**.
3. **Phát triển luồng Đặt hàng & Thanh toán:** Tích hợp logic tính phí vận chuyển thông minh sử dụng API tọa độ của **Goong Maps API**, kết nối cổng thanh toán **VNPay** và xây dựng webhook **VNPay IPN** xử lý giao dịch ngầm chính xác.
4. **Phát triển Real-time Support Chat:** Sử dụng thư viện **Django Channels** thiết lập giao thức **WebSockets** thông qua **Daphne ASGI server** và cấu hình **Redis** làm Channel Layer để hỗ trợ chat trực tuyến thời gian thực giữa khách hàng và Admin.
5. **Cấu hình Push Notifications:** Thiết lập dịch vụ thông báo đẩy bằng **Firebase Cloud Messaging (FCM)**, lưu trữ device token và gửi thông báo trạng thái đơn hàng thời gian thực.
6. **Background Tasks & Cronjobs:** Cấu hình **APScheduler** trong Django chạy các tác vụ nền tự động hủy đơn hàng VNPay pending quá 15 phút và gửi email báo cáo hàng tồn kho sắp hết cho Admin định kỳ lúc 9h30 sáng.
7. **Đóng gói triển khai:** Viết `Dockerfile` và `docker-compose.yml` đóng gói toàn bộ dịch vụ backend chạy độc lập, ổn định trên môi trường Docker.

### II. QUY TRÌNH TRIỂN KHAI DỰ ÁN TẠI CÔNG TY TNHH SONIX
Bộ phận kỹ thuật tại SONIX áp dụng mô hình phát triển phần mềm Agile/Scrum.
- **Quản lý công việc:** Sử dụng bảng **Trello (Kanban Board)** để chia nhỏ task, theo dõi trạng thái công việc (To Do, In Progress, Reviewing, Done).
- **Mã nguồn:** Quản lý phiên bản mã nguồn bằng **Git** trên hệ thống GitLab nội bộ của doanh nghiệp. Code backend sau khi viết xong phải thông qua Unit Test (pytest) và peer review của các thành viên trước khi được merge vào nhánh chính.

![Hình 1: Quy trình phát triển phần mềm tại Công ty TNHH SONIX](project_implementation_process.png)

### III. VAI TRÒ VÀ QUY TRÌNH THỰC HIỆN CÔNG VIỆC HẰNG NGÀY
Trong dự án này, tôi đóng vai trò là Thực tập sinh Phát triển Phần mềm Backend (Django/DRF Developer). Tôi chịu trách nhiệm chính trong việc phân tích thiết kế cơ sở dữ liệu trên PostgreSQL, xây dựng kiến trúc RESTful API, thiết lập kênh chat hỗ trợ trực tuyến thời gian thực qua WebSockets (Daphne/Django Channels) và tích hợp các dịch vụ bên thứ ba (Cổng thanh toán VNPay, thông báo đẩy Firebase FCM). Đối với phần ứng dụng di động phía người dùng (Client-side Mobile App), do thành viên khác phát triển, tôi đóng vai trò phối hợp chạy thử nghiệm (testing), cung cấp và hướng dẫn kết nối các endpoints API, đồng thời kiểm tra tính đồng bộ và toàn vẹn của dữ liệu trên ứng dụng di động để đối soát, đảm bảo dữ liệu xử lý chính xác trên Server-side và phản hồi đồng bộ trên giao diện điện thoại.

Quy trình làm việc hằng ngày của tôi gồm các bước chính sau:
- **Nhận nhiệm vụ & Thiết kế:** Xem các task được giao trên bảng Trello, đọc hiểu yêu cầu nghiệp vụ quản lý bán hàng từ phía siêu thị mini và trao đổi với Frontend Developer để thống nhất cấu trúc dữ liệu JSON phản hồi (API Contract).
- **Lập trình Backend & APIs:** Thiết kế cơ sở dữ liệu trên PostgreSQL, viết models, serializers, views và logic xử lý nghiệp vụ trên Django REST Framework. Xây dựng dịch vụ WebSocket Server phục vụ chat hỗ trợ trực tuyến và cấu hình APScheduler chạy các tác vụ nền tự động.
- **Kiểm thử API nội bộ:** Sử dụng Postman để kiểm thử thủ công tính chính xác của các endpoints API vừa xây dựng (HTTP Status Code, dữ liệu JSON phản hồi), đồng thời viết các test cases kiểm thử tự động bằng thư viện `pytest`.
- **Phối hợp kết nối & Hỗ trợ tích hợp:** Cập nhật tài liệu API (Swagger UI), hỗ trợ Frontend Developer gọi API trên Android Emulator/thiết bị thật, theo dõi log Daphne/Django trên máy chủ để phát hiện lỗi kết nối dữ liệu hoặc sai sót nghiệp vụ.
- **Báo cáo tiến độ:** Cuối ngày, cập nhật tiến độ công việc lên bảng Trello, báo cáo danh sách API đã hoàn thành, ghi nhận các lỗi backend phát sinh cần sửa và ghi chú các nội dung cần hỗ trợ lên Google Sheets của nhóm.

![Hình 2: Quy trình thực hiện công việc hằng ngày của Lập trình viên Backend](be_daily_workflow.png)

---

### IV. KIẾN TRÚC VÀ CÁC CÔNG NGHỆ BACKEND SỬ DỤNG

Hệ thống Backend của dự án MiniMart được thiết kế theo mô hình kiến trúc phân tầng dịch vụ (Service-oriented Architecture) giúp tách biệt logic và nâng cao khả năng mở rộng.

#### 1. Các thành phần cốt lõi của Stack Backend:
- **Ngôn ngữ:** Python v3.12+ mang lại cú pháp rõ ràng, phát triển nhanh.
- **Framework chính:** Django REST Framework (v3.16.1) xây dựng REST APIs nhanh chóng, mạnh mẽ.
- **Cơ sở dữ liệu:** PostgreSQL lưu trữ dữ liệu quan hệ ổn định và tin cậy.
- **ASGI Server (Daphne v4):** Xử lý giao thức truyền thông bất đồng bộ WebSockets và HTTP đồng thời.
- **Message Broker & Channel Layer:** Redis (v7.2) làm bộ đệm và trung gian truyền tin nhắn real-time.
- **Background Jobs (APScheduler v3.10):** Chạy các tác vụ tự động ngầm định kỳ.
- **Thanh toán trực tuyến:** Tích hợp SDK cổng thanh toán VNPay.
- **Firebase Admin SDK:** Dùng để xác thực Google Login token và gửi Push Notifications (FCM).

#### 2. Sơ đồ kiến trúc luồng dữ liệu (Dataflow):
- **Client App (React Native)** -> gửi HTTP Request (có đính kèm JWT header) -> **Nginx** (Reverse Proxy) -> **Daphne ASGI Server** -> **Django REST Framework** -> truy vấn/ghi dữ liệu vào **PostgreSQL** và trả về JSON Response.
- **Client App (React Native)** -> kết nối giao thức WebSocket -> **Nginx** -> **Daphne ASGI** -> **SupportConsumer** -> kết nối vào **Redis** Channel Layer nhận/gửi tin nhắn tức thời với Admin.

---

### V. THIẾT KẾ CƠ SỞ DỮ LIỆU (DATABASE SCHEMA)

#### 1. Bảng `UserProfile` & `Address` (Quản lý người dùng)
- **`UserProfile`:** Lưu thông tin tài khoản mở rộng.
  - `user`: OneToOneField (Django Auth User)
  - `phone_number`: CharField (số điện thoại)
  - `avatar`: ImageField
  - `birth_date`: DateField
- **`Address`:** Địa chỉ nhận hàng của khách.
  - `user`: ForeignKey (User)
  - `receiver_name`: CharField (tên người nhận)
  - `receiver_phone`: CharField (sđt người nhận)
  - `address_line`: CharField (số nhà, tên đường)
  - `latitude`, `longitude`: DecimalField (tọa độ định vị GPS phục vụ tính phí ship)
  - `is_default`: BooleanField (địa chỉ mặc định)

#### 2. Bảng `Category` & `Product` & `Banner` (Quản lý hàng hóa)
- **`Category`:** Danh mục sản phẩm.
  - `name`: CharField (tên danh mục)
  - `slug`: SlugField
  - `parent`: ForeignKey (`self`, cho phép tạo danh mục cha - con đa cấp)
- **`Product`:** Thông tin chi tiết sản phẩm.
  - `sku`: CharField (mã sản phẩm duy nhất)
  - `name`: CharField (tên sản phẩm)
  - `description`: TextField
  - `price`: DecimalField (giá bán gốc)
  - `discount_price`: DecimalField (giá khuyến mãi)
  - `stock`: IntegerField (lượng hàng tồn kho)
  - `unit`: CharField (đơn vị tính: cái, kg, chai, lon...)
  - `category`: ForeignKey (Category)
  - `image`: ImageField (ảnh sản phẩm)
- **`Banner`:** Quảng cáo slide ở trang chủ.
  - `title`: CharField
  - `image`: ImageField
  - `link_url`: URLField
  - `is_active`: BooleanField

#### 3. Bảng `Cart` & `CartItem` (Giỏ hàng)
- **`Cart`:** Giỏ hàng của người dùng.
  - `user`: OneToOneField (User)
  - `created_at`: DateTimeField
- **`CartItem`:** Chi tiết các sản phẩm trong giỏ hàng.
  - `cart`: ForeignKey (Cart)
  - `product`: ForeignKey (Product)
  - `quantity`: IntegerField (số lượng mua)

#### 4. Bảng `Order` & `OrderItem` (Đơn hàng)
- **`Order`:** Đơn hàng tổng quát.
  - `user`: ForeignKey (User)
  - `order_code`: CharField (mã đơn hàng duy nhất)
  - `status`: CharField (PENDING, CONFIRMED, SHIPPING, COMPLETED, CANCELLED)
  - `payment_method`: CharField (COD, VNPAY)
  - `payment_status`: CharField (UNPAID, PAID, REFUNDED)
  - `delivery_address`: TextField (địa chỉ nhận hàng dạng text)
  - `shipping_fee`: DecimalField (phí giao hàng tính từ API Goong Maps)
  - `total_amount`: DecimalField (tổng tiền thanh toán)
  - `voucher`: ForeignKey (Voucher)
- **`OrderItem`:** Chi tiết các mặt hàng trong hóa đơn.
  - `order`: ForeignKey (Order)
  - `product`: ForeignKey (Product)
  - `quantity`: IntegerField
  - `price`: DecimalField (giá tại thời điểm mua)

#### 5. Bảng `Voucher` & `UserVoucher` (Khuyến mãi)
- **`Voucher`:** Thông tin mã giảm giá.
  - `code`: CharField (mã code áp dụng)
  - `discount_type`: CharField (PERCENTAGE, FIXED_AMOUNT)
  - `value`: DecimalField (giá trị giảm)
  - `min_order_value`: DecimalField (giá trị đơn hàng tối thiểu)
  - `max_discount`: DecimalField (giảm tối đa)
  - `usage_limit`: IntegerField (giới hạn lượt dùng)
  - `start_date`, `end_date`: DateTimeField (hạn dùng)
- **`UserVoucher`:** Quản lý voucher của từng khách hàng.
  - `user`: ForeignKey (User)
  - `voucher`: ForeignKey (Voucher)
  - `is_used`: BooleanField (trạng thái sử dụng)

#### 6. Bảng `SupportTicket` & `SupportMessage` (Chat trực tuyến)
- **`SupportTicket`:** Kênh hỗ trợ của từng user.
  - `user`: ForeignKey (User)
  - `status`: CharField (OPEN, RESOLVED)
- **`SupportMessage`:** Tin nhắn trong kênh.
  - `ticket`: ForeignKey (SupportTicket)
  - `sender`: ForeignKey (User)
  - `message`: TextField (nội dung chat)
  - `is_staff`: BooleanField (phân biệt tin nhắn của nhân viên hay khách hàng)

#### 7. Bảng `FCMDevice` (Thông báo đẩy)
- **`FCMDevice`:** Thiết bị nhận notification.
  - `user`: ForeignKey (User)
  - `token`: CharField (token thiết bị lấy từ Firebase client)
  - `device_type`: CharField (android, ios)
  - `is_active`: BooleanField

---

### VI. BẢNG MÔ TẢ HỆ THỐNG RESTFUL API

Hệ thống API Backend được phân chia và cài đặt đầy đủ theo đặc tả RESTful và được bảo mật bởi JWT:

| Nhóm chức năng | Endpoint | Phương thức | Mô tả |
| :--- | :--- | :--- | :--- |
| **AUTH (Xác thực)** | `/api/register/` | POST | Đăng ký tài khoản thường (username, email, password) |
| | `/api/token/` | POST | Đăng nhập tài khoản thường, trả về access + refresh JWT |
| | `/api/token/refresh/` | POST | Refresh access token khi đã hết hạn sử dụng |
| | `/api/logout/` | POST | Đăng xuất, đưa refresh token vào danh sách cấm (blacklist) |
| | `/api/auth/firebase/` | POST | Đăng nhập bằng Google Token thông qua Firebase Auth |
| **USER (Tài khoản)** | `/api/me/` | GET/PATCH | Lấy và cập nhật hồ sơ cá nhân (avatar, thông tin liên lạc) |
| | `/api/change-password/` | POST | Thay đổi mật khẩu mới (yêu cầu mật khẩu cũ) |
| | `/api/forgot-password/` | POST | Gửi OTP 6 số qua email (SMTP) khi quên mật khẩu |
| | `/api/verify-otp/` | POST | Xác minh mã OTP để lấy reset_token bảo mật |
| | `/api/reset-password/` | POST | Đặt lại mật khẩu mới bằng reset_token |
| | `/api/users/profile/stock-alerts/`| PATCH | Admin/Staff bật/tắt email cảnh báo khi hàng hóa sắp hết |
| **PRODUCT (Sản phẩm)**| `/api/categories/` | GET | Lấy danh sách danh mục (hỗ trợ phân cấp cha - con) |
| | `/api/products/` | GET | Lấy danh sách sản phẩm (hỗ trợ tìm kiếm, lọc theo Category) |
| | `/api/products/{id}/` | GET | Xem thông tin chi tiết một sản phẩm cụ thể |
| | `/api/products/low-stock/` | GET | Admin xem danh sách sản phẩm có tồn kho <= 10 |
| | `/api/products/best-selling/`| GET | Lấy danh sách sản phẩm bán chạy nhất (phân trang và giới hạn) |
| | `/api/banners/` | GET | Lấy danh sách các banner đang chạy ở trang chủ |
| **CART (Giỏ hàng)** | `/api/carts/me/` | GET | Lấy thông tin chi tiết giỏ hàng hiện tại của khách hàng |
| | `/api/cart-items/` | POST | Thêm sản phẩm vào giỏ hàng |
| | `/api/cart-items/{id}/`| PATCH/DELETE| Thay đổi số lượng mua hoặc xóa sản phẩm khỏi giỏ hàng |
| **ORDER (Đơn hàng)** | `/api/orders/` | POST | Đặt hàng (checkout): Kiểm tra tồn kho, trừ kho và tạo đơn |
| | `/api/orders/calculate-shipping/`| POST | Tính toán phí ship tự động theo GPS (Goong Maps API) |
| | `/api/my-orders/` | GET | Khách hàng xem lịch sử các đơn hàng của mình |
| | `/api/my-orders/{id}/` | GET | Khách hàng xem chi tiết trạng thái đơn hàng cụ thể |
| | `/api/my-orders/{id}/cancel/`| POST | Khách hàng hủy đơn hàng (chỉ khả dụng khi trạng thái là PENDING) |
| | `/api/orders/` | GET | Admin xem toàn bộ danh sách đơn hàng của hệ thống |
| | `/api/orders/{id}/` | PATCH | Nhân viên cập nhật trạng thái đơn hàng (PENDING -> SHIPPING -> COMPLETED) |
| **PAYMENT (Thanh toán)**| `/api/webhooks/vnpay-ipn/`| GET | Webhook xử lý IPN từ VNPay để xác nhận giao dịch tự động |
| **REVIEW (Đánh giá)** | `/api/reviews/` | GET/POST | Xem danh sách đánh giá của sản phẩm / Tạo mới đánh giá |
| | `/api/reviews/{id}/` | PATCH/DELETE| Sửa/Xóa đánh giá của chính mình |
| **SUPPORT (Hỗ trợ Chat)**| `/api/support/history/` | GET | Khách hàng xem lịch sử cuộc hội thoại chat |
| | `/api/support/send/` | POST | Khách hàng gửi tin nhắn lên kênh hỗ trợ |
| | `/api/admin-support/` | GET | Nhân viên xem danh sách các kênh chat cần hỗ trợ |
| | `/api/admin-support/{id}/history/`| GET | Nhân viên xem lịch sử chat của một ticket khách hàng |
| | `/api/admin-support/{id}/reply/`| POST | Nhân viên gửi tin nhắn phản hồi chat |
| | `/api/admin-support/{id}/resolve/`| PATCH | Đóng hoặc mở lại ticket chat hỗ trợ |
| **WS (WebSocket)** | `ws://server/ws/support/`| WS | Kết nối kênh WebSocket truyền tin nhắn chat real-time |
| **VOUCHER (Khuyến mãi)**| `/api/vouchers/` | GET | Lấy danh sách voucher đang có hiệu lực trên hệ thống |
| | `/api/vouchers/{id}/claim/`| POST | Khách hàng lưu voucher về ví của mình |
| | `/api/my-vouchers/` | GET | Khách hàng xem danh sách voucher đang sở hữu |
| | `/api/vouchers/apply/` | POST | Áp dụng thử mã giảm giá để tính toán số tiền giảm trước khi đặt |
| **DEVICES (Thiết bị)** | `/api/devices/` | POST | Đăng ký FCM token của thiết bị di động lên hệ thống |
| | `/api/devices/{token}/`| DELETE | Xóa FCM token của thiết bị khỏi hệ thống (khi đăng xuất) |
| **REPORT (Thống kê)** | `/api/reports/revenue/summary/`| GET | Admin xem tổng hợp doanh thu trong ngày, tuần, tháng |
| | `/api/reports/revenue/range/`| GET | Lấy dữ liệu doanh thu theo ngày để vẽ biểu đồ |
| **CRAWLER (Thu thập)** | `/api/crawler/import/` | POST | Admin import dữ liệu sản phẩm crawl từ BachHoaXanh/Winmart |

---

### VII. NHẬT KÝ HOẠT ĐỘNG THỰC TẬP (8 TUẦN)

Dưới đây là bảng tổng hợp tiến độ thực hiện công việc qua 8 tuần thực tập:

| Tuần | Ngày | Công việc thực hiện |
| :--- | :--- | :--- |
| **1** | 03/03 - 09/03 | Tìm hiểu yêu cầu dự án, phân tích nghiệp vụ siêu thị mini. Khởi tạo project Django, cấu hình PostgreSQL, JWT. |
| **2** | 10/03 - 16/03 | Xây dựng API Đăng ký/Đăng nhập (JWT). Triển khai API Danh mục, Sản phẩm, Giỏ hàng. Cấu hình Docker. |
| **3** | 17/03 - 23/03 | Xây dựng API Đơn hàng: tạo đơn, quản lý trạng thái, trừ tồn kho tự động. Sửa lỗi API Giỏ hàng. |
| **4** | 24/03 - 30/03 | Xây dựng API Hồ sơ người dùng, Địa chỉ, Banner. Refactor tách logic sang Services layer. |
| **5** | 31/03 - 06/04 | Triển khai hệ thống Voucher/Mã giảm giá. Tích hợp Goong Maps API tính phí vận chuyển theo khoảng cách. |
| **6** | 07/04 - 13/04 | Xây dựng API Đánh giá sản phẩm, Hỗ trợ khách hàng (WebSocket real-time). Tối ưu trang Admin, Crawler giá đối thủ. |
| **7** | 14/04 - 20/04 | Rà soát bảo mật theo chuẩn OWASP: rate limit, mã hóa, chống brute-force. Xây dựng luồng Quên mật khẩu qua OTP email. |
| **8** | 21/04 - 29/04 | Tích hợp thanh toán VNPAY, Firebase Social Login, Push Notification (FCM). Xây dựng báo cáo doanh thu, Background Jobs. Viết test. |

---

### 1. TUẦN 1 (Từ 03/03/2026 đến 09/03/2026)
Tìm hiểu yêu cầu dự án, phân tích nghiệp vụ siêu thị mini. Khởi tạo project Django, cấu hình PostgreSQL, JWT.

**Yêu cầu công việc:**
- Khảo sát và tìm hiểu yêu cầu nghiệp vụ quản lý bán hàng từ siêu thị mini.
- Khởi tạo cấu trúc dự án Django và cấu hình cơ sở dữ liệu PostgreSQL.
- Tích hợp và cấu hình SimpleJWT phục vụ đăng nhập xác thực token bảo mật.

**Mô tả công việc:**
- Đọc tài liệu yêu cầu dự án, nghiên cứu các luồng dữ liệu chính của hệ thống MiniMart (đăng ký/đăng nhập, mua hàng, tính toán và thanh toán).
- Sử dụng Django CLI khởi tạo thư mục dự án với cấu trúc phân cấp, tạo app store để xử lý logic bán hàng cốt lõi.
- Cấu hình tệp tin settings.py kết nối cơ sở dữ liệu PostgreSQL an toàn qua các biến cấu hình từ môi trường.
- Thiết lập thư viện djangorestframework-simplejwt để cấp phát Access Token (thời hạn 1 ngày) và Refresh Token (thời hạn 7 ngày) cho các API yêu cầu đăng nhập.

**Hình ảnh minh họa:**
![Hình 1: Quy trình phát triển phần mềm tại Công ty TNHH SONIX](project_implementation_process.png)

**Kết quả đạt được:** Hoàn thành khởi tạo dự án Django Backend hoạt động ổn định, kết nối cơ sở dữ liệu PostgreSQL và cấu hình xong hệ thống xác thực người dùng JWT bảo mật.

### 2. TUẦN 2 (Từ 10/03/2026 đến 16/03/2026)
Xây dựng API Đăng ký/Đăng nhập (JWT). Triển khai API Danh mục, Sản phẩm, Giỏ hàng. Cấu hình Docker.

**Yêu cầu công việc:**
- Viết APIs Đăng ký/Đăng nhập sử dụng JWT token.
- Thiết kế cơ sở dữ liệu và triển khai API Danh mục (Category), Sản phẩm (Product), Giỏ hàng (Cart).
- Cấu hình đóng gói hệ thống bằng Docker và Docker Compose.

**Mô tả công việc:**
- Viết RegisterView xử lý đăng ký tài khoản thường và CustomTokenObtainPairView xử lý đăng nhập cấp token.
- Thiết kế model Category tự liên kết (self) hỗ trợ danh mục sản phẩm đa cấp. Thiết kế model Product chứa SKU, thông tin giá bán lẻ, giá khuyến mãi và số lượng tồn kho.
- Lập trình models Cart và CartItem liên kết OneToOne với User. Viết APIs thêm sản phẩm vào giỏ hàng (/api/cart-items/) kèm kiểm tra tồn kho trực tiếp từ DB.
- Thiết lập tệp Dockerfile và docker-compose.yml để đóng gói 3 container: web (Django/Daphne), db (PostgreSQL) và redis (Cache & Message Broker).

**Hình ảnh minh họa:**
![Hình 6: Ảnh test API đăng nhập JWT trên Postman](project_implementation_process.png)

**Kết quả đạt được:** Hoàn thành các APIs xác thực tài khoản và giỏ hàng cơ bản. Đóng gói thành công dự án trên môi trường ảo hóa Docker giúp phối hợp nhóm ổn định.

### 3. TUẦN 3 (Từ 17/03/2026 đến 23/03/2026)
Xây dựng API Đơn hàng: tạo đơn, quản lý trạng thái, trừ tồn kho tự động. Sửa lỗi API Giỏ hàng.

**Yêu cầu công việc:**
- Xây dựng API đặt hàng và thanh toán (/api/orders/).
- Lập trình logic tự động trừ số lượng tồn kho sản phẩm khi đơn hàng được tạo.
- Rà soát hệ thống và khắc phục các lỗi (bugs) phát sinh trên APIs Giỏ hàng.

**Mô tả công việc:**
- Xây dựng View và Serializer đặt hàng trong một Transaction nguyên tử (transaction.atomic()). Sử dụng cơ chế khóa dòng dữ liệu (select_for_update) trên bảng Product để phòng tránh Race Condition khi có nhiều khách hàng mua cùng lúc.
- Lập trình logic tự động trừ lượng hàng tồn kho của sản phẩm khi đơn hàng được xác nhận tạo thành công trong hệ thống.
- Kiểm thử và sửa các lỗi phát sinh liên quan đến tính toán tổng tiền giỏ hàng và đồng bộ sản phẩm trên API /api/carts/me/.

**Hình ảnh minh họa:**
![Hình 5.3: Ảnh cấu hình database Postgresql](project_implementation_process.png)

**Kết quả đạt được:** Luồng đặt hàng và trừ kho tự động được xây dựng chính xác, an toàn dữ liệu. Hệ thống giỏ hàng hoạt động mượt mà không lỗi.

### 4. TUẦN 4 (Từ 24/03/2026 đến 30/03/2026)
Xây dựng API Hồ sơ người dùng, Địa chỉ, Banner. Refactor tách logic sang Services layer.

**Yêu cầu công việc:**
- Xây dựng APIs quản lý hồ sơ cá nhân (User Profile) và danh sách địa chỉ nhận hàng (Address CRUD).
- Viết API lấy danh sách Banner quảng cáo ngoài trang chủ.
- Thực hiện tái cấu trúc mã nguồn (Refactor) tách biệt nghiệp vụ sang Services Layer.

**Mô tả công việc:**
- Lập trình model Address quản lý địa chỉ nhận hàng của user và viết APIs hỗ trợ CRUD địa chỉ. Lập trình action thiết lập địa chỉ mặc định /api/addresses/{id}/set-default/.
- Thiết kế model Banner và viết API hiển thị danh sách banner trang chủ hỗ trợ slide trượt trên app.
- Tách logic xử lý giỏ hàng và đặt hàng phức tạp từ Views sang các lớp dịch vụ store/services/cart_service.py và store/services/order_service.py để làm sạch mã nguồn và thuận tiện cho việc viết test.

**Hình ảnh minh họa:**
![Hình 6: Ảnh test API đăng nhập JWT trên Postman](project_implementation_process.png)

**Kết quả đạt được:** Hoàn thành APIs quản lý địa chỉ và banner quảng cáo. Mã nguồn Backend được cấu trúc lại tối ưu, rõ ràng và dễ mở rộng.

### 5. TUẦN 5 (Từ 31/03/2026 đến 06/04/2026)
Triển khai hệ thống Voucher/Mã giảm giá. Tích hợp Goong Maps API tính phí vận chuyển theo khoảng cách.

**Yêu cầu công việc:**
- Xây dựng CSDL và lập trình các APIs áp dụng Voucher/Mã giảm giá.
- Tích hợp Goong Maps API phục vụ tự động tính khoảng cách địa lý và quy đổi phí vận chuyển.

**Mô tả công việc:**
- Thiết kế model Voucher chứa thông tin giá trị giảm, hình thức giảm (phần trăm/tiền mặt), giới hạn sử dụng và hạn dùng. Viết API kiểm tra điều kiện áp dụng mã giảm giá khi đặt hàng.
- Lập trình module kết nối gọi sang Goong Maps API. Nhận tọa độ vị trí khách hàng từ app di động gửi lên, tính toán khoảng cách thực tế di chuyển bằng xe máy từ siêu thị đến nhà khách hàng để tự động nhân với đơn giá quy đổi thành phí vận chuyển (shipping_fee).

**Hình ảnh minh họa:**
![Hình 9.2: Ảnh log ghi nhận backend gửi request chứa tọa độ sang API của Goong Maps](project_implementation_process.png)

**Kết quả đạt được:** Hệ thống tích hợp thành công Voucher giảm giá động và Goong Maps API để tự động tính toán phí giao hàng thông minh, chính xác dựa trên GPS.

### 6. TUẦN 6 (Từ 07/04/2026 đến 13/04/2026)
Xây dựng API Đánh giá sản phẩm, Hỗ trợ khách hàng (WebSocket real-time). Tối ưu trang Admin, Crawler giá đối thủ.

**Yêu cầu công việc:**
- Xây dựng APIs cho phép khách hàng đánh giá xếp hạng sao cho sản phẩm.
- Thiết lập server WebSocket thời gian thực hỗ trợ Chat trực tuyến hỗ trợ khách hàng.
- Tối ưu hóa trang Django Admin và viết module thu thập dữ liệu (Crawler) từ website đối thủ.

**Mô tả công việc:**
- Thiết kế model Review quản lý rating từ 1-5 sao và viết API cho phép tạo đánh giá sản phẩm sau khi đơn hàng được hoàn thành.
- Cấu hình thư viện Django Channels sử dụng Daphne làm ASGI server lắng nghe tại ws/support/ kết hợp Redis làm Channel Layer để truyền phát tin nhắn thời gian thực giữa khách hàng và Admin.
- Viết kịch bản Crawler sử dụng thư viện requests và BeautifulSoup cào tự động thông tin sản phẩm (tên, hình ảnh, đơn giá) từ website đối thủ cạnh tranh (Bách Hóa Xanh/Winmart) để import làm dữ liệu sản phẩm mẫu cho hệ thống MiniMart.

**Hình ảnh minh họa:**
![Hình 10. Ảnh Postman WebSocket client kết nối thành công tới cổng ws://localhost:8000/ws/support/](project_implementation_process.png)

![Hình 10.1. Giao diện Django Admin hiển thị bảng SupportMessage lưu trữ](project_implementation_process.png)

![Hình 10.3. Terminal chạy script Python sử dụng BeautifulSoup cào dữ liệu từ BachHoaXanh/Winmart và import](project_implementation_process.png)

**Kết quả đạt được:** Tích hợp thành công kênh chat trực tuyến thời gian thực WebSockets. Trang Django Admin được tối ưu hóa hiển thị trực quan và hệ thống có công cụ crawler dữ liệu sản phẩm tự động.

### 7. TUẦN 7 (Từ 14/04/2026 đến 20/04/2026)
Rà soát bảo mật theo chuẩn OWASP: rate limit, mã hóa, chống brute-force. Xây dựng luồng Quên mật khẩu qua OTP email.

**Yêu cầu công việc:**
- Thực hiện đánh giá và tăng cường bảo mật cho hệ thống API theo tiêu chuẩn OWASP.
- Lập trình luồng khôi phục/đặt lại mật khẩu (Forgot Password) sử dụng mã OTP gửi qua Email.

**Mô tả công việc:**
- Sử dụng thư viện django-ratelimit để giới hạn tần suất gọi API đăng nhập và gửi OTP (Rate Limiting tối đa 5 requests/phút) để chống tấn công brute-force quét mật khẩu.
- Rà soát việc băm dữ liệu mật khẩu người dùng bằng PBKDF2 và ngăn chặn rò rỉ dữ liệu nhạy cảm trong log hệ thống.
- Xây dựng tính năng gửi email chứa mã OTP 6 chữ số ngẫu nhiên qua SMTP Gmail khi khách gọi API /api/forgot-password/. Mã OTP lưu trữ trong database kèm thời gian hết hạn 5 phút. Xác thực mã OTP thành công sẽ trả về token reset dùng để cập nhật mật khẩu mới.

**Hình ảnh minh họa:**
![Hình 11. Postman gọi API /api/forgot-password/ nhập email và nhận thông báo gửi mã OTP thành công.](project_implementation_process.png)

![Hình 11.1. Ảnh chụp thư thực tế gửi từ Django về Gmail chứa mã xác thực 6 chữ số.](project_implementation_process.png)

![Hình 11.2. Postman hiển thị lỗi 429 Too Many Requests kèm thông báo bắt đợi khi gửi đăng nhập/gửi OTP](project_implementation_process.png)

**Kết quả đạt được:** Hệ thống API Backend được gia tăng mức độ bảo mật chống xâm nhập và luồng khôi phục mật khẩu qua Email OTP hoạt động an toàn.

### 8. TUẦN 8 (Từ 21/04/2026 đến 29/04/2026)
Tích hợp thanh toán VNPAY, Firebase Social Login, Push Notification (FCM). Xây dựng báo cáo doanh thu, Background Jobs. Viết test.

**Yêu cầu công việc:**
- Tích hợp thanh toán trực tuyến qua cổng VNPAY và webhook VNPAY IPN.
- Tích hợp đăng nhập một chạm bằng tài khoản Google sử dụng Firebase Social Login.
- Tích hợp dịch vụ gửi thông báo đẩy thời gian thực bằng Firebase Cloud Messaging (FCM).
- Xây dựng API thống kê doanh thu cho Admin Dashboard và cấu hình các tác vụ nền định kỳ (APScheduler).
- Viết unit test & integration test nâng cao độ tin cậy của mã nguồn trước khi bàn giao.

**Mô tả công việc:**
- Tích hợp VNPAY: Viết logic sinh payment URL để chuyển hướng khách thanh toán trực tuyến và lập trình API VNPayIPNView xử lý webhook tự động cập nhật trạng thái đơn hàng.
- Tích hợp Firebase Social Login: Giải mã và xác thực Firebase Google ID Token từ client để tự động đăng nhập/đăng ký user.
- Lập trình notification_service.py kết nối Firebase Admin SDK: Khi trạng thái đơn chuyển sang CONFIRMED hoặc SHIPPING, Backend tự động quét token thiết bị của user trên bảng FCMDevice để gửi thông báo đẩy.
- Cấu hình APScheduler trong Django chạy các jobs nền định kỳ: job hủy đơn hàng quá 15 phút chưa thanh toán mỗi 5 phút một lần để hoàn trả voucher và tồn kho; job gửi mail báo cáo hàng tồn kho sắp hết lúc 9h30 sáng cho Admin.
- Lập trình API thống kê doanh thu cho Admin Dashboard (/api/reports/revenue/).
- Sử dụng pytest-django viết hơn 50 kịch bản kiểm thử tự động, chạy thử nghiệm kiểm tra tính toàn vẹn hệ thống Backend.

**Hình ảnh minh họa:**
![Hình 12. Postman gọi API đặt hàng chọn thanh toán VNPay, trả về link thanh toán payment_url.](project_implementation_process.png)

![Hình 12.1. Log terminal Backend ghi nhận VNPay IPN gọi về và trả về mã thành công {"RspCode": "00"}](project_implementation_process.png)

![Hình 12.2. Terminal chạy pytest hiển thị kết quả pass 100% tất cả các testcase kiểm thử tự động của Backend.](project_implementation_process.png)

![Hình 12.3. Firebase Authentication đã bật các provider Google, Facebook và Phone.](project_implementation_process.png)

![Hình 12.4. Firebase lưu danh sách tài khoản đã đăng nhập, hiển thị provider tương ứng.](project_implementation_process.png)

![Hình 12.5. Backend Django đọc đường dẫn service account Firebase và bucket storage từ file .env](project_implementation_process.png)

**Kết quả đạt được:** Hoàn thành các tích hợp nâng cao (VNPay, FCM, Firebase Auth) và các tác vụ tự động. Toàn bộ các test cases chạy đạt kết quả tốt, hệ thống đã sẵn sàng bàn giao.

---

## CHƯƠNG 3. KẾT LUẬN TRONG QUÁ TRÌNH THỰC TẬP

### 3.1. Kiến thức và kĩ năng đạt được

Trong quá trình thực tập tại Công ty TNHH Sonix, em đã có cơ hội tiếp xúc với môi trường làm việc thực tế trong lĩnh vực công nghệ thông tin và phát triển phần mềm. Đây là khoảng thời gian giúp em vận dụng những kiến thức đã học tại nhà trường vào dự án thực tế "Hệ thống quản lý và bán hàng siêu thị mini đa nền tảng - MiniMart", đồng thời bổ sung thêm nhiều kiến thức, kỹ năng chuyên môn và kinh nghiệm làm việc cần thiết.

Thông qua các nhiệm vụ được phân công và sự hướng dẫn của các anh chị Mentor, em đã hiểu rõ hơn về quy trình triển khai một dự án phần mềm: từ bước tiếp nhận, phân tích yêu cầu, xây dựng chức năng Backend, kiểm tra kết quả đến sửa lỗi và hoàn thiện sản phẩm.

### 3.1.1. Kỹ năng

Trong thời gian thực tập, em đã rèn luyện và phát triển được một số kỹ năng quan trọng sau:

**A. Nhóm kỹ năng chuyên môn (Hard Skills)**
- **Kỹ năng lập trình và xây dựng APIs:** Nâng cao tư duy lập trình và phát triển thành thạo hệ thống RESTful API bằng Python và Django REST Framework (DRF). Hình thành thói quen viết mã sạch (Clean Code), tổ chức cấu trúc dự án phân tách rõ ràng thành Services Layer và Views Layer để dễ dàng kiểm thử và bảo trì.
- **Kỹ năng thiết kế và tối ưu cơ sở dữ liệu:** Củng cố kiến thức thiết kế CSDL quan hệ chuẩn trên PostgreSQL. Thành thạo kỹ thuật tối ưu hóa câu lệnh truy vấn thông qua Django ORM, hạn chế tối đa lỗi N+1 Query và áp dụng khóa dòng dữ liệu (`select_for_update`) trong Database Transaction để bảo vệ tính toàn vẹn dữ liệu đơn hàng.
- **Kỹ năng xử lý dịch vụ thời gian thực (Real-time):** Nâng cao khả năng làm việc với giao tiếp không đồng bộ qua giao thức WebSockets sử dụng Daphne ASGI server kết hợp Redis làm Channel Layer để truyền tin nhắn hỗ trợ chat tức thời.
- **Kỹ năng tích hợp dịch vụ bên thứ ba:** Tích hợp thành công và an toàn các dịch vụ nâng cao bao gồm: cổng thanh toán trực tuyến VNPay (kèm IPN Webhook xác nhận giao dịch), Firebase Cloud Messaging (gửi thông báo đẩy), Firebase Auth (xác thực Google Login) và Goong Maps API (tự động tính phí vận chuyển dựa trên định vị).
- **Kỹ năng kiểm thử phần mềm và xử lý lỗi (Debug):** Thành thạo việc viết kiểm thử tự động với pytest-django để bao phủ các kịch bản APIs chính. Nâng cao kỹ năng đọc và phân tích log hệ thống từ máy chủ Daphne/Nginx để khoanh vùng và khắc phục lỗi kết nối nhanh chóng.
- **Kỹ năng DevOps cơ bản:** Sử dụng thành thạo Git/GitLab trong quy trình làm việc nhóm thực tế. Biết cách viết Dockerfile và docker-compose.yml để đóng gói và vận hành độc lập toàn bộ môi trường Backend (Django, PostgreSQL, Redis) trên Docker Container.

**B. Nhóm kỹ năng mềm (Soft Skills)**
- **Kỹ năng tiếp nhận và phân tích yêu cầu:** Học được cách tiếp nhận các yêu cầu nghiệp vụ quản lý bán hàng từ siêu thị, làm rõ các điểm mơ hồ trước khi chuyển hóa thành các logic nghiệp vụ tương ứng ở Backend.
- **Kỹ năng đọc hiểu tài liệu kỹ thuật:** Cải thiện vượt trội khả năng đọc tài liệu chuyên ngành (tiếng Anh) của các thư viện và dịch vụ API bên ngoài để tích hợp chính xác vào hệ thống.
- **Kỹ năng làm việc nhóm và giao tiếp:** Phối hợp nhịp nhàng với Frontend Developer để thống nhất API Contract chung, thảo luận để giải quyết các mâu thuẫn về cấu trúc JSON phản hồi, đồng thời báo cáo tiến độ rõ ràng hàng ngày cho Mentor.
- **Kỹ năng quản lý thời gian:** Biết cách chia nhỏ nhiệm vụ, ước lượng thời gian cần thiết cho từng task và cập nhật trạng thái liên tục trên bảng Trello Kanban để đảm bảo đúng tiến độ bàn giao.
- **Kỹ năng tự học và thích nghi:** Rèn luyện tinh thần chủ động tự học để bắt nhịp với công nghệ và chuẩn mực phát triển phần mềm thực tế tại doanh nghiệp.

### 3.1.2. Kiến thức

Bên cạnh những kỹ năng đã đạt được, quá trình thực tập còn giúp em củng cố và mở rộng các kiến thức chuyên môn:
- **Kiến thức về quy trình và kiến trúc hệ thống:** Hiểu sâu sắc mô hình Client-Server và cách xây dựng luồng đi của dữ liệu từ Client qua Gateway/Proxy đến Application Server và Database.
- **Kiến thức về lập trình hướng đối tượng (OOP) nâng cao:** Vận dụng đúng các nguyên lý thiết kế SOLID và các design patterns thông dụng trong Python giúp nâng cao khả năng tái sử dụng mã nguồn.
- **Kiến thức về bảo mật phần mềm:** Nhận thức rõ tầm quan trọng của an toàn thông tin, nắm chắc cơ chế bảo mật xác thực bằng JWT, kỹ thuật băm mật khẩu PBKDF2 và cơ chế Rate Limiting để ngăn chặn tấn công Brute-force trên APIs.
- **Kiến thức về chuyển đổi số doanh nghiệp:** Qua việc phát triển hệ thống MiniMart, em hiểu rõ hơn vai trò của phần mềm trong việc tối ưu quy trình bán hàng, quản lý kho bãi và nâng cao hiệu suất kinh doanh.
- **Kiến thức về tác phong và đạo đức nghề nghiệp:** Hiểu rằng người làm CNTT không chỉ cần chuyên môn mà còn phải có trách nhiệm với sản phẩm, bảo mật thông tin và tuân thủ quy định của doanh nghiệp.

### 3.2. Khuyết điểm và hạn chế

Mặc dù đã hoàn thành các yêu cầu cốt lõi của dự án, nhưng em nhận thấy bản thân vẫn còn một số điểm cần khắc phục:
- Kinh nghiệm xử lý cấu hình hệ thống máy chủ và kết nối mạng giữa các container Docker đôi lúc còn lúng túng, cần nhiều thời gian để nghiên cứu.
- Dự án mới chỉ dừng ở mức đóng gói Docker thủ công, chưa áp dụng các quy trình Tích hợp và Triển khai liên tục (CI/CD) chuyên sâu.
- Giới hạn về mặt thời gian nên một số chức năng mở rộng như thanh toán trực tuyến qua ví điện tử hoặc tích hợp AI gợi ý sản phẩm vẫn chưa được hoàn thiện.

### 3.3. Đánh giá kết quả và định hướng phát triển tương lai

Qua thời gian thực tập tại Công ty TNHH Sonix, em nhận thấy bản thân đã có nhiều tiến bộ cả về kiến thức chuyên môn, kỹ năng thực hành và tác phong làm việc. Mặc dù kết quả đạt được bước đầu còn khiêm tốn và kinh nghiệm thực tiễn của bản thân vẫn còn nhiều hạn chế, nhưng quá trình này đã giúp em nhận thức rõ hơn về những thiếu sót của mình để từ đó nỗ lực hơn nữa.

Những kiến thức và bài học học được từ dự án sẽ là hành trang quý giá giúp em từng bước làm quen với công việc thực tế. Trong thời gian tới, em tự nhủ sẽ tiếp tục nỗ lực học hỏi, trau dồi vững chắc hơn chuyên môn về React Native và Python/Django, từng bước tìm hiểu thêm các công nghệ mới nhằm khắc phục những điểm yếu hiện tại. Mục tiêu trước mắt của em là cố gắng hoàn thiện năng lực bản thân, với mong muốn có thể đóng góp một phần nhỏ bé của mình vào các dự án phần mềm mang lại giá trị thiết thực.

## TÀI LIỆU THAM KHẢO

1. Meta Open Source (2024). React Native Documentation. URL: https://reactnative.dev/docs/getting-started
2. Expo (2024). Expo Documentation - Building apps with React Native. URL: https://docs.expo.dev/
3. Django Software Foundation (2024). Django Documentation. URL: https://docs.djangoproject.com/
4. Encode OSS (2024). Django REST Framework Documentation. URL: https://www.django-rest-framework.org/
5. PostgreSQL Global Development Group (2024). PostgreSQL Documentation. URL: https://www.postgresql.org/docs/
6. Docker Inc. (2024). Docker Documentation. URL: https://docs.docker.com/
7. Google (2024). Firebase Cloud Messaging Documentation. URL: https://firebase.google.com/docs/cloud-messaging
8. Pmndrs (2024). Zustand Documentation - Bear necessities for state management in React. URL: https://zustand-demo.pmnd.rs/
9. Axios (2024). Axios Documentation. URL: https://axios-http.com/docs/intro
10. React Navigation (2024). React Navigation Documentation. URL: https://reactnavigation.org/docs/getting-started/
