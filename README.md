# Website Thời Khóa Biểu — Phase 0

## Cài đặt

```bash
cd tkb
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\Scripts\activate
pip install -r requirements.txt

cp .env.example .env
# Mở .env, điền MYSQL_HOST / MYSQL_USER / MYSQL_PASSWORD / MYSQL_DATABASE thật
# (hoặc điền thẳng DATABASE_URL)
```

Tạo database MySQL trống trước (ví dụ qua aaPanel hoặc mysql CLI):

```sql
CREATE DATABASE tkb_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
CREATE USER 'tkb_user'@'localhost' IDENTIFIED BY 'mat_khau_that';
GRANT ALL PRIVILEGES ON tkb_db.* TO 'tkb_user'@'localhost';
FLUSH PRIVILEGES;
```

## Chạy migration (Alembic qua Flask-Migrate)

```bash
flask db upgrade
```

Lệnh này sẽ tạo bảng `users` (nền tảng cho Flask-Login, Phase 1 sẽ hoàn thiện tính năng đăng nhập).

## Chạy project

```bash
flask run
# hoặc: python run.py
```

Mở trình duyệt: http://127.0.0.1:5000/ → sẽ thấy Dashboard mặc định (Gentelella 4.0.2 layout, sidebar + topbar + thẻ trạng thái hạ tầng).

## Kiểm thử Phase 0

1. `flask run` chạy không lỗi, log không báo exception.
2. Truy cập `/` → thấy Dashboard với sidebar bên trái (Gentelella), topbar trên cùng, 3 thẻ thống kê placeholder và bảng trạng thái hạ tầng.
3. Truy cập route không tồn tại (`/khong-ton-tai`) → hiện trang 404 tuỳ chỉnh.
4. Responsive: thu nhỏ trình duyệt xuống < 768px → sidebar tự ẩn, nút hamburger ở topbar hiện ra (do CSS gốc Gentelella xử lý qua `main-v4.js`).
5. `flask db upgrade` chạy thành công, bảng `users` được tạo trong MySQL.
6. Đổi theme sáng/tối bằng nút toggle ở topbar → giao diện chuyển theme (JS gốc Gentelella, lưu localStorage).

## Cấu trúc thư mục

```
tkb/
├── app/
│   ├── __init__.py              # App factory
│   ├── extensions.py            # db, migrate, login_manager
│   ├── blueprints/
│   │   └── dashboard/
│   │       ├── __init__.py
│   │       └── routes.py        # GET /  → dashboard mặc định
│   ├── models/
│   │   ├── base.py              # TimestampMixin
│   │   └── user.py              # User (nền tảng Flask-Login, hoàn thiện ở Phase 1)
│   ├── templates/
│   │   ├── base.html            # Layout Gentelella (sidebar/topbar/main) dạng Jinja block
│   │   ├── dashboard/index.html
│   │   └── errors/404.html, 500.html
│   └── static/
│       ├── gentelella/          # Build output Gentelella 4.0.2 (css/js/images)
│       └── custom/css/app.css   # Override nhỏ, không sửa trực tiếp file gốc
├── migrations/                  # Alembic (Flask-Migrate)
├── config.py                    # Đọc cấu hình từ .env
├── run.py
├── requirements.txt
├── .env.example
└── .flaskenv
```

## File đã tạo ở Phase 0

- `app/__init__.py`, `app/extensions.py`, `config.py`, `run.py`
- `app/models/base.py`, `app/models/user.py`, `app/models/__init__.py`
- `app/blueprints/dashboard/__init__.py`, `app/blueprints/dashboard/routes.py`
- `app/templates/base.html`, `app/templates/dashboard/index.html`
- `app/templates/errors/404.html`, `app/templates/errors/500.html`
- `app/static/gentelella/**` (build từ gentelella-4_0_2.zip bằng `npm run build`)
- `app/static/custom/css/app.css`
- `requirements.txt`, `.env.example`, `.flaskenv`, `.gitignore`, `README.md`
- `migrations/` (khởi tạo bằng `flask db init` + `flask db migrate`)

Chưa có file nào bị sửa lại vì đây là Phase đầu tiên.

---

# Phase 1 — Authentication

## Tính năng
- Đăng nhập (`/auth/login`) — trang riêng, không dùng layout sidebar/topbar.
- Đăng xuất (`/auth/logout`, chỉ POST, có CSRF).
- Đổi mật khẩu (`/auth/change-password`).
- Hồ sơ cá nhân — xem/sửa họ tên, email (`/auth/profile`).
- Phân quyền Admin/Teacher/Parent: decorator `role_required(*roles)` trong `app/utils/decorators.py`, sẵn sàng dùng cho các Phase quản lý sau (Phase 3, 4, 10...). Dashboard hiện tại chỉ yêu cầu đăng nhập (`@login_required`), chưa giới hạn theo role vì Phase 2 mới xây nội dung riêng theo vai trò.
- CSRF protection bật toàn app (Flask-WTF `CSRFProtect`).

## Vì sao có `flask create-admin`?
Dự án không có trang "Đăng ký" công khai theo đúng phạm vi các Phase (Admin sẽ tạo tài khoản Phụ huynh ở Phase 4). Vì vậy cần lệnh CLI để tạo tài khoản đăng nhập đầu tiên:

```bash
flask create-admin
# Nhập Họ và tên / Email / Mật khẩu theo prompt
```

## File tạo mới (Phase 1)
- `app/repositories/__init__.py`, `app/repositories/user_repository.py`
- `app/services/__init__.py`, `app/services/auth_service.py`
- `app/utils/__init__.py`, `app/utils/decorators.py`
- `app/blueprints/auth/__init__.py`, `app/blueprints/auth/forms.py`, `app/blueprints/auth/routes.py`
- `app/cli.py` (lệnh `flask create-admin`)
- `app/templates/auth/login.html`, `app/templates/auth/profile.html`, `app/templates/auth/change_password.html`
- `app/templates/errors/403.html`

## File đã sửa (Phase 1)
- `app/extensions.py` — thêm `csrf = CSRFProtect()`
- `app/__init__.py` — đăng ký blueprint `auth`, khởi tạo CSRF, đăng ký CLI, thêm error handler 403
- `app/blueprints/dashboard/routes.py` — thêm `@login_required`
- `app/models/user.py` — thêm `role_label`, `initials` (hiển thị UI)
- `app/templates/base.html` — sidebar-user hiển thị người dùng thật, topbar có dropdown tài khoản thật (Hồ sơ/Đổi mật khẩu/Đăng xuất) thay cho menu demo tĩnh của Gentelella
- `app/static/custom/css/app.css` — style cho dropdown tài khoản, `.field-error`
- `requirements.txt` — thêm `Flask-WTF`, `email-validator`

## Hướng dẫn kiểm thử

1. Cài lại dependencies (đã thêm Flask-WTF):
   ```bash
   pip install -r requirements.txt
   ```
2. Tạo tài khoản admin đầu tiên:
   ```bash
   flask create-admin
   ```
3. `flask run`, mở `http://127.0.0.1:5000/` → phải tự động chuyển hướng tới `/auth/login` (vì Dashboard đã yêu cầu đăng nhập).
4. Đăng nhập sai mật khẩu → hiện thông báo lỗi màu đỏ "Email hoặc mật khẩu không đúng."
5. Đăng nhập đúng → vào Dashboard, sidebar dưới cùng và avatar góc phải hiển thị đúng tên/vai trò vừa tạo.
6. Bấm avatar góc phải trên topbar → menu xổ xuống với "Hồ sơ", "Đổi mật khẩu", "Đăng xuất".
7. Vào "Hồ sơ" → sửa họ tên → Lưu → thấy thông báo "Cập nhật hồ sơ thành công."
8. Vào "Đổi mật khẩu" → nhập sai mật khẩu hiện tại → báo lỗi. Nhập đúng + mật khẩu mới hợp lệ → thành công, đăng nhập lại bằng mật khẩu mới phải hoạt động.
9. Đăng xuất → quay lại trang login; thử truy cập trực tiếp `/` → bị đá về `/auth/login`.
10. Thử truy cập `/auth/change-password` khi chưa đăng nhập → tự động chuyển hướng tới login kèm `?next=`, sau khi đăng nhập sẽ quay lại đúng trang đó.

---

# Phase 2 — Dashboard

## Tính năng
- **Admin**: 4 thẻ số liệu thật — Tổng giáo viên, Tổng phụ huynh, Tổng lớp, Tổng thời khóa biểu.
- **Teacher**: "Lớp quản lý" (danh sách lớp được gán làm giáo viên) + trạng thái "Lịch tuần" hiện tại.
- **Parent**: "Danh sách lớp" (lớp đã liên kết với phụ huynh) + trạng thái "Lịch tuần" hiện tại.

## Model nền tảng mới (để Dashboard đếm được số liệu thật)
Vì Phase 3/4/5 (CRUD Lớp học / Phụ huynh / TKB) chưa xây, nhưng Dashboard cần đếm số liệu thật, tôi tạo trước 3 model tối thiểu — giống cách `User` được tạo trước ở Phase 0 cho Flask-Login:
- `ClassRoom` (`classes`) — id, name, description, color, teacher_id. Trường khớp đúng đặc tả Phase 3.
- `ParentClassLink` (`parent_class_links`) — liên kết nhiều-nhiều Phụ huynh↔Lớp, khớp đặc tả Phase 4.
- `WeekSchedule` (`week_schedules`) — 1 bản ghi = 1 lịch tuần của 1 lớp, khớp đặc tả Phase 5 (chi tiết từng ô sẽ có ở Phase 5).

**Chưa có CRUD/giao diện quản lý nào cho 3 model này** — đó là phạm vi của Phase 3/4/5. Phase 2 chỉ đọc (SELECT) để hiển thị số liệu.

## File tạo mới (Phase 2)
- `app/models/class_room.py`, `app/models/parent_class_link.py`, `app/models/week_schedule.py`
- `app/repositories/class_repository.py`, `app/repositories/week_schedule_repository.py`
- `app/services/dashboard_service.py`
- `app/templates/dashboard/admin.html`, `app/templates/dashboard/teacher.html`, `app/templates/dashboard/parent.html`
- `migrations/versions/581725aec666_phase_2_classes_parent_class_links_week_.py`

## File đã sửa (Phase 2)
- `app/models/__init__.py` — import 3 model mới
- `app/repositories/__init__.py` — export 2 repository mới
- `app/services/__init__.py` — export `DashboardService`
- `app/blueprints/dashboard/routes.py` — chọn template theo `current_user.role`

## File đã xoá
- `app/templates/dashboard/index.html` (Phase 0, dashboard chung chung) — thay bằng 3 template riêng theo vai trò.

## Hướng dẫn kiểm thử

1. Cài lại: không có package Python mới ở Phase 2.
2. Chạy migration:
   ```bash
   flask db upgrade
   ```
3. Đăng nhập bằng tài khoản Admin đã tạo ở Phase 1 → thấy 4 thẻ số liệu (đều = 0 nếu DB chưa có lớp/phụ huynh/TKB nào, đúng thực tế).
4. Tạo thử 1 tài khoản Teacher và 1 Parent qua `flask shell` (Phase 3/4 sẽ có UI, tạm thời test qua shell):
   ```bash
   flask shell
   >>> from app.models.user import User, UserRole
   >>> from app.extensions import db
   >>> t = User(full_name="Cô Lan", email="teacher@test.com", role=UserRole.TEACHER); t.set_password("123456")
   >>> db.session.add(t); db.session.commit()
   ```
5. Đăng nhập bằng tài khoản Teacher/Parent vừa tạo → Dashboard hiển thị đúng nội dung riêng cho vai trò đó (không thấy 4 thẻ số liệu Admin).
6. Với tài khoản chưa có lớp nào, Teacher/Parent Dashboard hiển thị thông báo "chưa được phân công/liên kết", không bị lỗi.
