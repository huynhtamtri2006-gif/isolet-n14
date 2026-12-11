# Đưa repository lên GitHub

Repo đã tạo: [huynhtamtri2006-gif/isolet-n14](https://github.com/huynhtamtri2006-gif/isolet-n14).
Chủ repo đã publish thành công với `--skip-project`; hướng dẫn bootstrap dưới
đây giữ lại để tái lập, không cần chạy lại chỉ để cập nhật tài liệu. Thay đổi mới
nên đẩy lên nhánh riêng và tạo PR theo ruleset hiện có. Xem `docs/verification.md`.

## 1. Cài CLI và đăng nhập (PowerShell)

```powershell
winget install --id GitHub.cli --exact
```

Mở lại Terminal nếu `gh` chưa có trong PATH, về thư mục dự án, sau đó:

```powershell
gh auth login --hostname github.com --git-protocol https --web
gh auth setup-git
gh auth refresh --hostname github.com --scopes project
gh api user --jq .login
```

Tài khoản phải là `huynhtamtri2006-gif`. Đăng nhập trong trình duyệt, không gửi token
cho thành viên hay AI. Quyền `project` dùng để tạo Projects cá nhân. Nếu không cấp,
có thể chạy script với `--skip-project`, sau đó tạo bảng thủ công hoặc bổ sung sau.

## 2. Kiểm tra phần cục bộ

```powershell
git status --short --branch
git log --oneline --all --decorate -5
python -m unittest discover -s tests -v
python scripts/check_repository.py
python scripts/publish_github.py
```

Lệnh cuối chỉ in kế hoạch, không ghi lên GitHub. Môi trường Python cần đã cài theo
README. Script yêu cầu working tree sạch trước khi publish.

Nếu Git báo `dubious ownership` với thư mục do sandbox tạo, có thể kiểm tra bằng
`git -c safe.directory="$PWD" status`. Hai script tự giới hạn ngoại lệ này vào
đúng thư mục checkout trong từng tiến trình; không đổi Git config toàn máy.

## 3. Tạo và push, rồi tạo kế hoạch

Chủ repo đã đồng ý Public sau kiểm tra ngày 2026-12-10. Sau khi kiểm tra đạt:

```powershell
python scripts/publish_github.py --execute --public-approved
```

Muốn Private thì bỏ `--public-approved`. Script không đổi visibility của repo đã
tồn tại. Nếu tên đó đã có repo khác, dừng để kiểm tra, không force push. Script sẽ:

1. Xác nhận tài khoản, chạy tests và kiểm tra file/địa chỉ email trong lịch sử Git.
2. Tạo repository nếu chưa có; gắn origin chỉ khi chưa có hoặc cùng đúng địa chỉ.
3. Push `main`, `develop` và ba nhánh feature khởi đầu bằng push bình thường.
4. Tạo label, 5 Milestones và 12 Issues từ `docs/project-plan.json`.
5. Tạo Project riêng, cấu hình Status thành To Do, In Progress, Review, Done;
   liên kết repository và đưa Issues mới vào To Do.

Script giữ `.github-state.json` cục bộ để tiếp tục. Issue có marker để chống tạo
trùng, Milestone/label dò theo tên. Project đã có tiến độ không bị reset trạng thái.
Nếu mất state mà có Project trùng tên, script dừng để người dùng đối chiếu.
Nếu bước sau lỗi, các bước trước có thể đã hoàn tất; không chạy xóa để làm lại.

Script chưa được kiểm tra với API thật nếu chưa đăng nhập. GitHub UI có thể cần
chọn **Board → Group by Status** để lưu cách trình bày. Thêm Luân làm collaborator
chỉ khi có đúng username và chủ repo yêu cầu; script không gửi lời mời tự động.

## 4. Bảo vệ nhánh và kiểm tra sau publish

Trong Settings → Rules/Branches, đặt cho main/develop: PR bắt buộc, 1 approval,
CI quality phải pass, chặn force push và xóa nhánh. Tính năng phụ thuộc gói/quyền
GitHub; chưa coi là đã bật khi chưa kiểm chứng. Bật secret scanning/push protection
nếu tài khoản hỗ trợ. Không đưa CODEOWNERS của Luân khi chưa biết username.

```powershell
gh repo view huynhtamtri2006-gif/isolet-n14 --web
gh issue list --repo huynhtamtri2006-gif/isolet-n14
gh project list --owner huynhtamtri2006-gif
git ls-remote origin
```

CI chỉ xác nhận được sau push. Clone ra thư mục mới rồi làm lại README trước khi
chốt Issue tái lập và chuyển milestone bàn giao thành hoàn tất.
