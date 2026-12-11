# Đưa bảy notebook lên GitHub

Bản làm việc nằm trong `notebooks/`; thư mục `file jupyter/` chỉ là bản lưu cá nhân
và được `.gitignore` loại bỏ. Giữ output đã kiểm tra, không thêm dataset hoặc `.venv`.
Thực hiện từ gốc repository, sau khi đã lưu notebook trên Jupyter.

## Kiểm tra và commit

Nhánh đang chuẩn bị bộ notebook là `feature/notebook-isolet-intro`. Kiểm tra tên
nhánh trước khi commit; không commit trực tiếp trên main. Nhánh này đã có commit
notebook 01 trước đó, các notebook bổ sung tạo commit tiếp theo với lịch sử thật.

```powershell
git status --short --branch
git branch --show-current
git add -- .gitignore README.md CHANGELOG.md notebooks docs/upload-notebooks.md docs/ai-usage.md docs/verification.md
git diff --cached --stat
git diff --cached --check
.\.venv\Scripts\python.exe scripts/check_repository.py
```

Chỉ tiếp tục khi danh sách là các file dự kiến và kiểm tra không báo lỗi. Mở từng
notebook trên Jupyter hoặc tab Files changed để kiểm tra nội dung Markdown/output.
Đảm bảo `file jupyter/`, `.tools/`, `.venv/` và `data/raw/isolet.csv` không nằm trong staged files.

```powershell
git commit -m "feat(notebooks): complete ISOLET experiments and Markdown answers"
git push -u origin feature/notebook-isolet-intro
```

Nếu Git báo dubious ownership, dùng tùy chọn tin cậy chỉ cho checkout hiện tại,
hoặc thiết lập biến môi trường tạm trong PowerShell đang dùng:

```powershell
$env:GIT_CONFIG_COUNT = '1'
$env:GIT_CONFIG_KEY_0 = 'safe.directory'
$env:GIT_CONFIG_VALUE_0 = (Get-Location).Path
```

Sau đó chạy lại lệnh thất bại. Không dùng force push hoặc reset để xử lý xung đột.
Nếu push bị từ chối, đọc thông báo và kiểm tra lịch sử remote trước khi tiếp tục.

## Tạo Pull Request và merge

```powershell
gh pr list --repo huynhtamtri2006-gif/isolet-n14 --head feature/notebook-isolet-intro --state open
```

Nếu chưa có PR mở cho nhánh này:

```powershell
gh pr create --repo huynhtamtri2006-gif/isolet-n14 --base main --head feature/notebook-isolet-intro --title "feat: add seven executed ISOLET notebooks" --body "Add notebooks 01–07 with actual outputs and Markdown answers. Document train-only classification CV, extended kNN validation curve, and internal clustering metrics across five subsets. Exclude personal notebook copies and raw data."
```

Nếu có PR rồi, mở PR đó để xem commit vừa push. Trong PR kiểm tra Files changed,
Checks và phạm vi nội dung. Chủ repo xem xét rồi merge khi chấp nhận. Chỉ dùng tùy
chọn bypass bằng quyền chủ repo nếu phù hợp quy tắc đã thiết lập và đã đọc các chặn
hiện tại; không tắt bảo vệ main hoặc bỏ qua check lỗi chưa giải quyết.

Sau khi merge, giữ thư mục làm việc sạch rồi cập nhật main:

```powershell
git switch main
git pull --ff-only origin main
```

Hoàn thành notebook chưa đồng nghĩa hoàn thành báo cáo và hồ sơ nộp: còn cần tổng hợp
15–20 trang, trích dẫn nguồn, kiểm tra phân công/hồ sơ thực tế và gói nộp theo đề.
