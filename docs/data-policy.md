# Dữ liệu, mô hình và quyền sử dụng

- MIT áp dụng mã do nhóm viết và tài liệu do nhóm tạo, không cấp lại quyền cho ISOLET
  hoặc đề bài của trường. Chủ repository đã chấp thuận MIT ngày 2026-12-10.
- Dataset tải từ OpenML, name `isolet`, version 1; giữ metadata nguồn và license do
  OpenML báo trong `data/raw/source.json`. Kiểm tra điều kiện nguồn khi tái phân phối.
- Dữ liệu thô và cache không commit; người clone dùng `isolet download`. Mô hình nhị
  phân không commit. Kết quả nhỏ đã review có thể lưu `results/published/`.
- Repo không nhận file từ 10 MiB trở lên nếu chưa review. GitHub cảnh báo file trên
  50 MiB và chặn file trên 100 MiB trong Git thông thường; xem
  [tài liệu GitHub](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github).
- Nếu phát hành mô hình lớn, cân nhắc Releases hoặc kho lưu trữ ngoài kèm SHA-256.
  Chỉ cấu hình Git LFS khi thực sự cần, sau khi kiểm tra quota; hiện chưa cần LFS.
- Đề gốc có danh sách lớp giữ ở thư mục gốc và bị `.gitignore` loại bỏ. Không chép
  bản có roster vào tài liệu công khai. Không commit đánh giá chéo, MSSV, số điện
  thoại, email cá nhân hoặc thông tin đăng nhập.
- Họ tên hai thành viên và username chủ repo là thông tin người dùng đã cung cấp
  để lập danh sách nhóm; không công bố thêm định danh hay liên hệ khác.
- Dùng email GitHub noreply khi commit. `.env` không cần cho CLI hiện tại; cấu hình
  không bí mật nằm ở JSON. Đăng nhập GitHub bằng `gh auth login`, không đưa token
  vào `.env.example`, lệnh ghi trong tài liệu hay file dự án.
- Bộ quét repository chỉ phát hiện một số chữ ký, không chứng minh tuyệt đối rằng
  không có bí mật. Vẫn review `git diff --cached` trước commit/push.
