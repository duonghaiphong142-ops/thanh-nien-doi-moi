# Thanh Niên Đổi Mới — Netlify + Decap CMS

Giữ logo và màu xanh dương #469DD6 của thiết kế. Website tĩnh, có trang chuyên mục, bài viết có đường dẫn riêng, tìm kiếm, dark mode và CMS. Không đưa tin giả lập từ mẫu lên trang chính thức; website ban đầu chưa có bài. Không có số giấy phép hay thông tin pháp lý tự tạo.

## Triển khai (một lần)
1. Tạo repository GitHub riêng tư, nhánh `main`. Giải nén ZIP, tải toàn bộ **nội dung bên trong** lên thư mục gốc repository, bao gồm `assets`, `admin`, `content`, `build.py`, `requirements.txt`, `netlify.toml` (không tải ZIP nguyên khối). Nếu giao diện upload bỏ qua file .gitkeep, các thư mục sẽ được tạo khi đăng bài đầu tiên; có thể thêm file README trống trong `content/posts` và `assets/uploads`.
2. Tại https://app.netlify.com/ chọn Add new project / Import an existing project > GitHub, chọn repo. Netlify đọc `netlify.toml`: build `python -m pip install -r requirements.txt && python build.py`, publish `dist`. Nếu repo không tự nhận diện, đặt biến môi trường `CMS_REPO=ten-github/ten-repository`, `CMS_BRANCH=main`. Không dùng Netlify Drop cho quy trình CMS tự động.
3. Tại https://github.com/settings/applications/new tạo OAuth App: Application name `Thanh Nien Doi Moi CMS`, Homepage URL = URL Netlify thực tế của dự án, Authorization callback URL `https://api.netlify.com/auth/done`. Tạo Client Secret. Tại Netlify > Project configuration > Security > OAuth > Authentication providers > Install provider > GitHub, điền Client ID và Client Secret. Không đưa secret vào GitHub, HTML hoặc chat. Người biên tập cần tài khoản GitHub có quyền ghi vào repository; chỉ cấp quyền cho người tin cậy. Nếu nhánh main được bảo vệ, cần thiết lập quyền merge tương thích với CMS.
4. Mở `https://<site>.netlify.app/admin/`, đăng nhập GitHub. Tạo bài, tải ảnh, nhập chuyên mục, nội dung, đánh dấu nổi bật nếu muốn; lưu bản nháp, chuyển sang sẵn sàng và Publish. Decap commit vào GitHub, Netlify tự build lại. Kiểm tra trạng thái deploy rồi mở website. Không có máy chủ xác thực tùy chỉnh và không sử dụng Git Gateway cũ.
5. Netlify > Domain management > Add a domain > Add a domain you already own. Điền domain thật, xem Pending DNS verification để lấy đúng bản ghi. Tại nhà đăng ký/DNS, thêm bản ghi Netlify yêu cầu, giữ nguyên MX/TXT email và các bản ghi khác. Kiểm tra DNS rồi xác minh HTTPS trên Netlify. Không đổi nameserver nếu chưa kiểm kê DNS hiện hữu. Sau khi domain chính hoạt động, kiểm tra lại đăng nhập tại `https://<domain>/admin/` và cập nhật Homepage URL của GitHub OAuth app nếu cần.

## Kiểm tra trên máy
`python -m pip install -r requirements.txt`
`python build.py`
`python -m http.server 8000 --directory dist`
Mở http://localhost:8000. CMS cần OAuth thật trên Netlify để đăng nhập. Thư mục dist là output build, không chỉnh trực tiếp.

## Lưu ý
- Bài viết, ảnh, thời gian, tác giả, sapo được quản lý trong CMS. Ảnh tải lên lưu trong GitHub. Chỉ các file JSON đã merge vào nhánh production mới lên website. Không có thống kê lượt xem thật, không có dịch vụ quảng cáo, bình luận hoặc đăng nhập độc giả. Có thể bổ sung sau.
- Thông tin đơn vị vận hành và quyền sử dụng thương hiệu cần được xác minh, bổ sung trước khi công khai. Chỉ sử dụng ảnh và nội dung có quyền sử dụng.
- Build đã được kiểm tra với dữ liệu thử nghiệm trên máy; OAuth, GitHub, DNS và HTTPS chưa kiểm tra thực tế do chưa có tài khoản/dự án/domain.

Tài liệu: https://decapcms.org/docs/github-backend/ | https://docs.netlify.com/manage/security/secure-access-to-sites/oauth-provider-tokens/ | https://docs.netlify.com/manage/domains/configure-domains/configure-external-dns/
