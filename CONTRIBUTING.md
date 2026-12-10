# Đóng góp cho ISOLET N14

## Nhánh và Pull Request

- `main`: bản đã review, dùng để nộp và trình bày.
- `develop`: tích hợp công việc trước khi đưa sang `main`.
- `feature/<issue>-<mo-ta>`: tính năng hoặc thí nghiệm; ví dụ `feature/n14-03-eda`.
- `fix/<issue>-<mo-ta>`: sửa lỗi; `docs/<issue>-<mo-ta>`: tài liệu.

Các nhánh `feature/data-audit`, `feature/classification`, `feature/clustering`
được tạo làm điểm bắt đầu, chưa thể hiện các công việc đã được nhóm nghiệm thu.
Tạo nhánh nhiệm vụ từ `develop`; PR về `develop`, sau đó PR tổng hợp về `main`.
Không force push, không commit trực tiếp vào main sau giai đoạn khởi tạo.

## Commit

Dùng `<type>(<scope>): <mô tả cụ thể>`; type gồm `feat`, `fix`, `docs`, `test`,
`chore`, `refactor`. Ví dụ:

```text
feat(eda): export high-correlation feature pairs
fix(data): reject ISOLET targets outside 1..26
docs(report): explain holdout and CV differences
```

Không tạo commit lùi ngày, không chia commit để giả lập đóng góp. Người commit
dùng danh tính GitHub thật và địa chỉ noreply; không chia sẻ token.

## Trước khi mở PR

```powershell
python -m unittest discover -s tests -v
python -m compileall -q src scripts tests
git add <cac-file-da-review>
python scripts/check_repository.py
git diff --cached --check
git diff --cached
```

PR nêu vấn đề, thay đổi, kiểm chứng, giới hạn và Issue liên quan. Người còn lại
review trước khi merge. Nhánh `main` và `develop` nên bật yêu cầu PR, một approval,
CI `quality`, chặn force push và xóa nhánh; chưa bật bảo vệ tự động khi chưa biết
quyền và gói GitHub thực tế. Xem [thiết lập GitHub](docs/github-setup.md).

## Dữ liệu và kết quả

Giữ dataset trong `data/raw/`, mô hình trong `models/`; cả hai không commit.
Lưu lần chạy dưới `results/runs/<ten-moi>/`. Chỉ chuyển kết quả đã review sang
`results/published/`, kèm `run.json`, `completed.json` và lệnh tái lập.
Không thay thế số liệu cũ mà không ghi lý do trong CHANGELOG.
Smoke test chỉ kiểm tra thực thi, không dùng làm kết quả báo cáo.

Không fit chuẩn hóa, điền khuyết hoặc chọn đặc trưng trên toàn bộ dữ liệu trước CV.
Không đưa nhãn chữ cái vào dữ liệu fit gom cụm. Không diễn giải ID cụm như nhãn chữ.

## Phân công và sự riêng tư

Phân công trong tài liệu là đề xuất cho tới khi thành viên nhận việc. Luân chưa có
username nên chưa gán tài khoản GitHub thay. Thêm thông tin này bằng PR sau khi xác nhận.
Không commit MSSV, số điện thoại, email cá nhân, đề gốc có danh sách lớp hoặc đánh giá chéo.
