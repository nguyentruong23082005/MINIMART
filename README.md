# 🛒 MiniMart - Hệ Thống Quản Lý & Bán Hàng Siêu Thị Mini Đa Nền Tảng

![Python](https://img.shields.io/badge/Python-3.12+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-6.0+-092E20?style=for-the-badge&logo=django&logoColor=white)
![Django REST Framework](https://img.shields.io/badge/DRF-3.16+-red?style=for-the-badge&logo=django&logoColor=white)
![React Native](https://img.shields.io/badge/React_Native-Expo-61DAFB?style=for-the-badge&logo=react&logoColor=black)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16.0+-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Redis](https://img.shields.io/badge/Redis-7.2+-DC382D?style=for-the-badge&logo=redis&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Enabled-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green.style=for-the-badge)

> **MiniMart** là giải pháp tổng thể cho mô hình kinh doanh siêu thị mini hiện đại, bao gồm **Backend RESTful API & Real-time WebSockets Server** xây dựng trên nền tảng **Django / Django REST Framework / Daphne / Redis** kết hợp với **Mobile App Client** phát triển bằng **React Native (Expo)**. Hệ thống cung cấp đầy đủ các tính năng nâng cao từ đặt hàng, giao hàng theo vị trí GPS, thanh toán trực tuyến VNPay, mã giảm giá thông minh, hỗ trợ khách hàng real-time qua WebSockets đến thông báo đẩy Firebase FCM và báo cáo doanh thu tự động.

---

## 📌 MỤC LỤC

1. [Tổng Quan Kiến Trúc Hệ Thống](#-tổng-quan-kiến-trúc-hệ-thống)
2. [Các Tính Năng Cốt Lõi](#-các-tính-năng-cốt-lõi)
3. [Công Nghệ Sử Dụng](#-công-nghệ-sử-dụng)
4. [Sơ Đồ Cơ Sở Dữ Liệu (Database Schema)](#-sơ-đồ-cơ-sở-dữ-liệu-database-schema)
5. [Danh Sách RESTful API & WebSockets](#-danh-sách-restful-api--websockets)
6. [Tích Hợp Dịch Vụ Bên Thứ Ba](#-tích-hợp-dịch-vụ-bên-thứ-ba)
7. [Tác Vụ Tự Động Ngầm (Background Jobs & Cron)](#-tác-vụ-tự-động-ngầm-background-jobs--cron)
8. [Hướng Dẫn Cài Đặt & Khởi Chạy](#-hướng-dẫn-cài-đặt--khởi-chạy)
9. [Bảo Mật & Kiểm Thử (Security & Testing)](#-bảo-mật--kiểm-thử-security--testing)
10. [Cấu Trúc Thư Mục Dự Án](#-cấu-trúc-thư-mục-dự-án)
11. [Tác Giả & Bản Quyền](#-tác-giả--bản-quyền)

---

## 🏗️ TỔNG QUAN KIẾN TRÚC HỆ THỐNG

Dự án MiniMart được thiết kế theo mô hình kiến trúc dịch vụ phân tầng (**Service-Oriented Architecture**), tách biệt hoàn toàn giữa ứng dụng di động phía người dùng (Client App) và hệ thống máy chủ xử lý trung tâm (Backend Server).

### 📐 Kiến Trúc Luồng Dữ Liệu (Dataflow Architecture)

```mermaid
graph TD
    Client[📱 Mobile App - React Native / Expo] -->|HTTP REST Request + JWT| Nginx[🌐 Nginx Reverse Proxy]
    Client -->|WebSocket WSS /ws/support/| Nginx
    
    Nginx -->|Async HTTP / WS| Daphne[⚡ Daphne ASGI Server]
    
    Daphne -->|WS Channel Layer| Redis[(🔴 Redis Cache / Channel Layer)]
    Daphne -->|REST Request| DRF[🐍 Django REST Framework]
    
    DRF -->|ORM Query| Postgres[(🐘 PostgreSQL Database)]
    DRF -->|Firebase Admin SDK| FCM[🔥 Firebase FCM & Auth]
    DRF -->|Maps API| Goong[🗺️ Goong Maps API]
    DRF -->|Payment API & IPN Webhook| VNPay[💳 VNPay Gateway]
    
    APScheduler[⏰ APScheduler Cronjob] -->|Hủy đơn PENDING > 15m & Email báo tồn kho| Postgres
```

### 🔁 Quy Trình Xử Lý Giao Dịch Đặt Hàng & Thanh Toán VNPay IPN

```mermaid
sequenceDiagram
    autonumber
    actor Customer as Khách hàng (Mobile App)
    participant BE as Django Backend
    participant Maps as Goong Maps API
    participant DB as PostgreSQL DB
    participant VNP as Cổng VNPay

    Customer->>BE: POST /api/orders/calculate-shipping/ (Tọa độ GPS)
    BE->>Maps: Request tính khoảng cách & thời gian di chuyển
    Maps-->>BE: Trả về khoảng cách (km) -> Tính phí ship
    BE-->>Customer: Trả về chi tiết phí giao hàng

    Customer->>BE: POST /api/orders/ (Thông tin đơn + Voucher + VNPay)
    BE->>DB: Kiểm tra tồn kho, khóa số lượng (Transaction Atomic)
    BE->>BE: Khởi tạo thanh toán VNPay (Tạo VNPAY URL Signature)
    BE-->>Customer: Trả về payment_url để mở WebView

    Customer->>VNP: Thực hiện chuyển khoản / Quét mã QR thanh toán
    VNP->>BE: GET /api/webhooks/vnpay-ipn/ (VNPay IPN Webhook ngầm)
    BE->>BE: Kiểm traChecksum (HMAC-SHA512) & Số tiền
    BE->>DB: Cập nhật status ORDER -> CONFIRMED, payment_status -> PAID
    BE-->>VNP: Trả về {"RspCode": "00", "Message": "Confirm Success"}
```

---

## ✨ CÁC TÍNH NĂNG CỐT LÕI

### 1. 🔑 Quản Lý Tài Khoản & Xác Thực Bảo Mật
- **Đăng ký / Đăng nhập thường:** Cấp phát cặp token JWT (`access_token` và `refresh_token`). Đăng xuất hỗ trợ đưa token vào danh sách cấm (Token Blacklisting).
- **Đăng nhập 1-Chạm qua Firebase Auth:** Tích hợp SDK Firebase xác thực Google / Facebook / Phone Auth, tự động đồng bộ tài khoản người dùng trên Django.
- **Quên mật khẩu an toàn via Email OTP:** Gửi mã xác thực 6 chữ số qua SMTP Email với giới hạn thời gian (Throttling anti-spam) và cấp `reset_token` dùng 1 lần.
- **Quản lý địa chỉ giao hàng:** Lưu trữ danh sách địa chỉ nhận hàng, số điện thoại, người nhận, đánh dấu địa chỉ mặc định và tọa độ GPS (`latitude`, `longitude`).

### 2. 🏪 Danh Mục Sản Phẩm & Tìm Kiếm Hàng Hóa
- **Danh mục đa cấp (Hierarchical Categories):** Hỗ trợ cấu trúc danh mục Cha - Con linh hoạt.
- **Tìm kiếm & Lọc:** Lọc sản phẩm theo danh mục, từ khóa, danh sách bán chạy (`best-selling`), hàng tồn kho thấp (`low-stock`).
- **Banner quảng cáo:** Quản lý danh sách banner khuyến mãi hiển thị ở trang chủ ứng dụng di động.
- **Thu thập dữ liệu đối thủ (Crawler):** Tích hợp BeautifulSoup4 crawler hỗ trợ import danh mục và sản phẩm từ các hệ thống siêu thị lớn (BachHoaXanh / Winmart).

### 3. 🛍️ Giỏ Hàng & Quản Lý Đơn Hàng
- **Giỏ hàng thời gian thực:** Thêm/sửa/xóa số lượng sản phẩm trong giỏ hàng, tự động tính tổng tiền tạm tính.
- **Trừ kho tự động (Stock Reservation):** Đảm bảo tính toàn vẹn dữ liệu khi đặt hàng, tự động giữ hàng và trừ tồn kho ngay khi tạo đơn.
- **Tính phí giao hàng GPS:** Sử dụng Goong Maps API tính chính xác khoảng cách từ cửa hàng đến vị trí giao hàng để áp phí ship linh hoạt.
- **Quản lý vòng đời đơn hàng:** Luồng trạng thái chuẩn `PENDING` ➔ `CONFIRMED` ➔ `SHIPPING` ➔ `COMPLETED` (hoặc `CANCELLED`). Hỗ trợ khách hàng tự hủy đơn khi đơn còn ở trạng thái `PENDING`.

### 4. 🎟️ Mã Giảm Giá (Voucher System)
- **Hình thức giảm giá:** Hỗ trợ giảm theo phần trăm (có mức giảm tối đa `max_discount`) hoặc giảm tiền cố định.
- **Điêu kiện áp dụng:** Giá trị đơn hàng tối thiểu (`min_order_value`), thời gian hiệu lực (`start_date` - `end_date`), giới hạn tổng lượt dùng (`usage_limit`).
- **Ví Voucher:** Khách hàng có thể lưu voucher vào ví cá nhân (`UserVoucher`) và áp dụng thử (`/api/vouchers/apply/`) để tính toán trước tiền giảm.

### 5. 💳 Thanh Toán Trực Tuyến VNPay
- Khởi tạo URL thanh toán bảo mật với mã hóa SHA512.
- Xử lý Webhook **VNPay IPN** tự động cập nhật trạng thái đơn hàng ngầm chính xác 100% kể cả khi người dùng đóng trình duyệt.

### 6. 💬 Chat Trực Tuyến Hỗ Trợ Real-time (WebSockets)
- Thiết lập kênh giao tiếp hai chiều thời gian thực giữa Khách hàng và Nhân viên hỗ trợ qua giao thức WebSocket (`ws://server/ws/support/`).
- Quản lý Ticket hỗ trợ, lưu trữ lịch sử hội thoại trong PostgreSQL và gửi broadcast notification qua Redis Channel Layer.

### 7. 🔔 Firebase Push Notifications (FCM)
- Đăng ký và quản lý FCM Device Token di động.
- Tự động phát thông báo đẩy cho khách hàng khi đơn hàng thay đổi trạng thái hoặc có chương trình khuyến mãi.

### 8. 📊 Thống Kê & Báo Cáo Doanh Thu
- Tổng hợp báo cáo doanh thu theo ngày, tuần, tháng, quý cho Admin.
- Truy xuất danh sách sản phẩm bán chạy nhất và biểu đồ biến động doanh thu.

---

## 🛠️ CÔNG NGHỆ SỬ DỤNG

### Backend & Database Services
- **Language:** Python 3.12+
- **Core Framework:** Django 6.0+ & Django REST Framework (DRF 3.16+)
- **Async & ASGI Server:** Daphne 4.0+ & Django Channels 4.0+ (WebSockets)
- **Database:** PostgreSQL 16.0+
- **Cache & Message Broker:** Redis 7.2+ (`django-redis`, `channels-redis`)
- **Background Scheduler:** APScheduler 3.10+ & `django-apscheduler`
- **Authentication:** `djangorestframework-simplejwt` (JWT Auth) & `firebase-admin` (Firebase OAuth)

### Frontend Mobile App
- **Framework:** React Native / Expo SDK
- **Navigation:** React Navigation v6
- **State Management:** Redux Toolkit / Zustand
- **Networking:** Axios client kèm JWT Interceptor auto refresh

### DevOps & Deployment
- **Containerization:** Docker & Docker Compose
- **Web Server / Reverse Proxy:** Nginx
- **API Testing & Verification:** pytest, Postman Collection

---

## 🗄️ SƠ ĐỒ CƠ SỞ DỮ LIỆU (DATABASE SCHEMA)

Hệ thống gồm 12 bảng chính được chuẩn hóa theo chuẩn 3NF:

```
┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│   UserProfile   │───────│     Address     │       │    Category     │
├─────────────────┤1    N ├─────────────────┤       ├─────────────────┤
│ user_id (FK)    │       │ user_id (FK)    │       │ name, slug      │
│ phone_number    │       │ receiver_name   │       │ parent_id (FK)  │
│ avatar          │       │ latitude, longi │       └────────┬────────┘
└─────────────────┘       └─────────────────┘                │1
                                                             │N
┌─────────────────┐       ┌─────────────────┐       ┌────────┴────────┐
│      Cart       │       │    CartItem     │       │     Product     │
├─────────────────┤1    N ├─────────────────┤ N   1 ├─────────────────┤
│ user_id (FK)    │───────│ cart_id (FK)    │───────│ sku, name, price│
└─────────────────┘       │ product_id (FK) │       │ stock, unit     │
                          │ quantity        │       └────────┬────────┘
                          └─────────────────┘                │1
                                                             │N
┌─────────────────┐       ┌─────────────────┐       ┌────────┴────────┐
│     Voucher     │       │      Order      │       │    OrderItem    │
├─────────────────┤1    N ├─────────────────┤1    N ├─────────────────┤
│ code, discount  │───────│ order_code      │───────│ order_id (FK)   │
│ min_order_value │       │ total_amount    │       │ product_id (FK) │
└─────────────────┘       │ status, payment │       │ price, quantity │
                          └─────────────────┘       └─────────────────┘

┌─────────────────┐       ┌─────────────────┐       ┌─────────────────┐
│  SupportTicket  │       │ SupportMessage  │       │    FCMDevice    │
├─────────────────┤1    N ├─────────────────┤       ├─────────────────┤
│ user_id (FK)    │───────│ ticket_id (FK)  │       │ user_id (FK)    │
│ status (OPEN)   │       │ sender_id, msg  │       │ token, device   │
└─────────────────┘       └─────────────────┘       └─────────────────┘
```

---

## 🌐 DANH SÁCH RESTFUL API & WEBSOCKETS

### 🔐 1. Authentication & Account Management
| Endpoint | Method | Permission | Description |
| :--- | :---: | :---: | :--- |
| `/api/register/` | `POST` | AllowAny | Đăng ký tài khoản người dùng mới |
| `/api/token/` | `POST` | AllowAny | Đăng nhập lấy cặp Token JWT (`access`, `refresh`) |
| `/api/token/refresh/` | `POST` | AllowAny | Refresh access token mới |
| `/api/logout/` | `POST` | IsAuthenticated | Đăng xuất và khóa refresh token (Blacklist) |
| `/api/auth/firebase/` | `POST` | AllowAny | Đăng nhập 1-chạm bằng Firebase Social Token |
| `/api/me/` | `GET/PATCH` | IsAuthenticated | Xem & cập nhật thông tin cá nhân |
| `/api/change-password/` | `POST` | IsAuthenticated | Đổi mật khẩu tài khoản |
| `/api/forgot-password/` | `POST` | AllowAny | Yêu cầu gửi mã OTP 6 số qua Email khi quên mật khẩu |
| `/api/verify-otp/` | `POST` | AllowAny | Xác thực mã OTP và nhận `reset_token` |
| `/api/reset-password/` | `POST` | AllowAny | Đặt mật khẩu mới bằng `reset_token` |

### 📦 2. Catalog & Products
| Endpoint | Method | Permission | Description |
| :--- | :---: | :---: | :--- |
| `/api/categories/` | `GET` | AllowAny | Lấy cây danh mục sản phẩm (Cha - Con) |
| `/api/products/` | `GET` | AllowAny | Danh sách sản phẩm (Tìm kiếm, Phân trang, Lọc) |
| `/api/products/{id}/` | `GET` | AllowAny | Xem thông tin chi tiết 1 sản phẩm |
| `/api/products/best-selling/` | `GET` | AllowAny | Lấy danh sách các sản phẩm bán chạy nhất |
| `/api/products/low-stock/` | `GET` | IsAdminUser | Xem danh sách sản phẩm sắp hết hàng (stock <= 10) |
| `/api/banners/` | `GET` | AllowAny | Danh sách banner quảng cáo trang chủ |

### 🛒 3. Cart & Shopping
| Endpoint | Method | Permission | Description |
| :--- | :---: | :---: | :--- |
| `/api/carts/me/` | `GET` | IsAuthenticated | Lấy thông tin giỏ hàng hiện tại của User |
| `/api/cart-items/` | `POST` | IsAuthenticated | Thêm sản phẩm vào giỏ hàng |
| `/api/cart-items/{id}/` | `PATCH/DELETE`| IsAuthenticated | Cập nhật số lượng hoặc xóa khỏi giỏ |

### 📋 4. Order & Checkout Flow
| Endpoint | Method | Permission | Description |
| :--- | :---: | :---: | :--- |
| `/api/orders/calculate-shipping/`| `POST` | IsAuthenticated | Tính phí vận chuyển GPS qua Goong Maps API |
| `/api/orders/` | `POST` | IsAuthenticated | Đặt hàng (Khóa kho, tạo đơn, áp mã giảm giá) |
| `/api/my-orders/` | `GET` | IsAuthenticated | Lịch sử đơn hàng của khách |
| `/api/my-orders/{id}/` | `GET` | IsAuthenticated | Chi tiết 1 đơn hàng của khách |
| `/api/my-orders/{id}/cancel/` | `POST` | IsAuthenticated | Hủy đơn hàng (khi status = PENDING) |
| `/api/orders/` | `GET` | IsAdminUser | Staff/Admin quản lý tất cả đơn hàng |
| `/api/orders/{id}/` | `PATCH` | IsAdminUser | Cập nhật trạng thái đơn (PENDING ➔ SHIPPING ➔ COMPLETED) |

### 💳 5. Payment & Webhook
| Endpoint | Method | Permission | Description |
| :--- | :---: | :---: | :--- |
| `/api/webhooks/vnpay-ipn/` | `GET` | AllowAny | Webhook VNPay IPN nhận kết quả thanh toán ngầm |

### 🎟️ 6. Vouchers & Promotions
| Endpoint | Method | Permission | Description |
| :--- | :---: | :---: | :--- |
| `/api/vouchers/` | `GET` | AllowAny | Danh sách voucher công khai |
| `/api/vouchers/{id}/claim/` | `POST` | IsAuthenticated | Thu thập voucher về ví cá nhân |
| `/api/my-vouchers/` | `GET` | IsAuthenticated | Danh sách voucher sở hữu |
| `/api/vouchers/apply/` | `POST` | IsAuthenticated | Áp dụng thử voucher tính giảm giá |

### 💬 7. Support Chat & WebSockets
| Endpoint | Method | Protocol | Description |
| :--- | :---: | :---: | :--- |
| `ws://server/ws/support/` | `CONNECT` | WebSockets | Kênh chat thời gian thực Khách ⚡ Staff |
| `/api/support/history/` | `GET` | REST | Xem lịch sử chat của khách hàng |
| `/api/support/send/` | `POST` | REST | Gửi tin nhắn chat từ Mobile Client |
| `/api/admin-support/` | `GET` | REST | Staff xem danh sách ticket cần hỗ trợ |
| `/api/admin-support/{id}/reply/` | `POST` | REST | Staff gửi tin nhắn trả lời ticket |

---

## 🔌 TÍCH HỢP DỊCH VỤ BÊN THỨ BA

1. **Goong Maps API (Location Services):**
   - Tự động lấy tọa độ địa chỉ cửa hàng và địa chỉ khách hàng để gọi API Matrix/Distance tính toán khoảng cách chính xác theo tuyến đường di chuyển thực tế.
2. **Cổng Thanh Toán VNPay:**
   - Tạo mã giao dịch duy nhất, tạo URL thanh toán đính kèm chữ ký bảo mật `vnp_SecureHash` (HMAC-SHA512).
   - Tiếp nhận dữ liệu IPN gửi ngầm từ VNPay Server để xác minh giao dịch tự động.
3. **Firebase Cloud Messaging (FCM) & Authentication:**
   - Đăng nhập xã hội bằng Firebase ID Token.
   - Gửi thông báo đẩy về thiết bị di động Android / iOS.

---

## ⏰ TÁC VỤ TỰ ĐỘNG NGẦM (BACKGROUND JOBS & CRON)

Sử dụng **APScheduler** chạy nền trên máy chủ Django:

1. **Hủy đơn VNPay quá hạn:** Tự động kiểm tra các đơn hàng chọn thanh toán VNPay nhưng chưa thanh toán (`payment_status = UNPAID`) sau **15 phút**, thực hiện hoàn trả số lượng hàng vào kho (Stock Release) và chuyển trạng thái đơn sang `CANCELLED`.
2. **Cảnh báo tồn kho hàng ngày (Daily Stock Report):** Tự động quét các sản phẩm có tồn kho dưới ngưỡng an toàn (`stock <= 10`) và gửi email thông báo định kỳ vào **09:30 AM** mỗi ngày cho Ban quản lý siêu thị.

---

## 🚀 HƯỚNG DẪN CÀI ĐẶT & KHỞI CHẠY

### 📋 Yêu Cầu Tiền Đề (Prerequisites)
- Docker & Docker Compose (Khuyên dùng)
- Hoặc Python 3.12+, PostgreSQL 16+, Redis 7.2+, Node.js 18+ (Nếu chạy thủ công)

---

### 🐳 Cách 1: Khởi Chạy Nhanh Bằng Docker Compose (Khuyến Khuyên)

1. **Clone mã nguồn dự án:**
   ```bash
   git clone https://github.com/nguyentruong23082005/MINIMART.git
   cd MINIMART
   ```

2. **Cấu hình file môi trường Backend (`minimart_backend/.env`):**
   ```env
   DEBUG=True
   SECRET_KEY=your-django-secret-key-here
   ALLOWED_HOSTS=*

   # Database
   POSTGRES_DB=minimart_db
   POSTGRES_USER=postgres
   POSTGRES_PASSWORD=your_secure_password
   POSTGRES_HOST=db
   POSTGRES_PORT=5432

   # Redis
   REDIS_URL=redis://redis:6379/0

   # External APIs
   GOONG_API_KEY=your_goong_api_key
   VNPAY_TMN_CODE=your_vnpay_tmn_code
   VNPAY_HASH_SECRET=your_vnpay_hash_secret
   VNPAY_PAYMENT_URL=https://sandbox.vnpayment.vn/paymentv2/vpcpay.html

   # Email SMTP
   EMAIL_HOST_USER=your_email@gmail.com
   EMAIL_HOST_PASSWORD=your_app_password
   ```

3. **Khởi chạy toàn bộ hệ thống (PostgreSQL + Redis + Django Daphne Server):**
   ```bash
   cd minimart_backend
   docker-compose up -d --build
   ```

4. **Thực hiện Migration & Tạo tài khoản Quản trị (Superuser):**
   ```bash
   docker-compose exec web python manage.py migrate
   docker-compose exec web python manage.py createsuperuser
   ```

Hệ thống Backend sẽ sẵn sàng tại: `http://localhost:8000` (WebSocket tại `ws://localhost:8000/ws/support/`).

---

### 💻 Cách 2: Khởi Chạy Thủ Công Trên Máy Cục Bộ (Local Manual Setup)

#### 1. Setup Backend (Django)
```bash
cd minimart_backend

# Tạo và kích hoạt môi trường ảo Python
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

# Cài đặt thư viện phụ thuộc
pip install -r requirements.txt

# Thực hiện chuyển đổi cơ sở dữ liệu
python manage.py migrate

# Khởi chạy server ASGI (Daphne)
daphne -b 0.0.0.0 -p 8000 core.asgi:application
```

#### 2. Setup Frontend Mobile App (React Native / Expo)
```bash
cd supermarket-fe

# Cài đặt thư viện dependencies
npm install

# Khởi chạy ứng dụng với Expo CLI
npx expo start
```

Quét mã QR trên màn hình bằng ứng dụng **Expo Go** (Android/iOS) để trải nghiệm ứng dụng trên điện thoại thật!

---

## 🛡️ BẢO MẬT & KIỂM THỬ (SECURITY & TESTING)

### 🔒 Giải Pháp Bảo Mật (OWASP Standard)
- **Xác thực JWT:** Token mã hóa ngắn hạn, mã hóa Refresh token lưu trữ bảo mật.
- **Chống Brute-force & Spam:** Áp dụng Rate Limiting trên các API nhạy cảm (`/api/forgot-password/`, `/api/vouchers/apply/`).
- **Chống MIME Spoofing:** Kiểm tra định dạng ảnh trực tiếp từ Magic Bytes bằng thư viện Pillow (PIL) trước khi cho phép lưu trữ avatar/review media.
- **Bảo mật cơ sở dữ liệu:** Toàn bộ các câu lệnh SQL truy vấn thông qua ORM của Django chống tấn công SQL Injection 100%.

### 🧪 Chạy Bộ Kiểm Thử Tự Động (Automated Testing)
```bash
cd minimart_backend
pytest store/tests/ --ds=core.settings
```

---

## 📂 CẤU TRÚC THƯ MỤC DỰ ÁN

```
MINIMART/
├── minimart_backend/               # 🐍 SOURCE CODE BACKEND (DJANGO/DRF)
│   ├── core/                       # Cấu hình dự án Django (Settings, ASGI, WSGI, URLs)
│   ├── store/                      # Application chính quản lý nghiệp vụ bán hàng
│   │   ├── consumers.py            # Async WebSockets Consumer (Real-time Chat)
│   │   ├── models.py               # Cơ sở dữ liệu Models (Product, Order, User,...)
│   │   ├── views/                  # API Views (User, Order, Payment, Voucher,...)
│   │   ├── services/               # Tách lớp Business Logic (Shipping, Support,...)
│   │   ├── management/commands/    # Custom Management Commands & Background Jobs
│   │   └── tests/                  # Bộ Test cases tự động (Pytest / Django Test)
│   ├── Dockerfile                  # Đóng gói ứng dụng Docker
│   ├── docker-compose.yml          # Cấu hình multi-container (Web, DB, Redis)
│   └── requirements.txt            # Danh sách thư viện Python
│
├── supermarket-fe/                 # 📱 SOURCE CODE MOBILE APP (REACT NATIVE / EXPO)
│   ├── src/
│   │   ├── components/             # UI Components tái sử dụng
│   │   ├── services/               # API Callers (Axios client, Storage)
│   │   ├── store/                  # Quản lý State ứng dụng
│   │   ├── types/                  # TypeScript Types Definitions
│   │   └── utils/                  # Helper functions
│   ├── App.tsx                     # Entry point ứng dụng Mobile
│   └── package.json                # Dependencies Frontend
│
├── BAO_CAO_THUCTAP_BACKEND.md      # 📑 Báo cáo thực tập kỹ thuật chi tiết
├── be_daily_workflow.png           # 🖼️ Sơ đồ quy trình công việc Backend
├── project_implementation_process.png # 🖼️ Sơ đồ quy trình triển khai dự án
├── .gitignore                      # Cấu hình loại bỏ file rác/nhạy cảm khỏi Git
└── README.md                       # 📜 Tài liệu hướng dẫn dự án chính
```

---

## 📄 TÁC GIẢ & BẢN QUYỀN

- **Tác giả:** Nguyễn Trúc Trường
- **Mã sinh viên:** 2123110167
- **Lớp:** CCQ2311E - Ngành Công nghệ Phần mềm, Trường Cao đẳng Công thương TP. Hồ Chí Minh
- **Đơn vị thực tập:** Công ty TNHH SONIX (SONIX Co., Ltd.)
- **Mentor Doanh Nghiệp:** Trần Văn Phước
- **Giảng viên Hướng dẫn:** ThS. Trần Nhật Nam

---

<p center="align">
  <i>Dự án được xây dựng và duy trì bởi <b>Nguyễn Trúc Trường</b>. Mọi thắc mắc và đóng góp vui lòng mở Issue hoặc Pull Request trên GitHub.</i>
</p>
