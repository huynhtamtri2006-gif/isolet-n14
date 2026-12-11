# Kiểm chứng và trạng thái bàn giao

Ngày khởi tạo: 2026-12-10. Đối chiếu lại: 2026-12-11, Asia/Bangkok.

## Bổ sung bộ notebook 01–07 — 2026-12-11

- Bản chính trong `notebooks/`, output thực thi được lưu, lời giải dùng cell Markdown.
- Notebook 03–04 chạy CV trên 80% train sau khi tách holdout, khác giao thức baseline
  CLI CV trên toàn dữ liệu. Không trộn các bảng fold giữa hai giao thức.
- Notebook 05 khảo sát 13 giá trị k đến 2401 trên train; k=15 đạt validation Accuracy
  khoảng 89,71%, còn k=2401 có train/validation khoảng 47%, minh họa vùng underfit.
- Notebook 06 là thử nghiệm hai thuật toán tại k=26 trên một tập train cố định.
- Notebook 07 hoàn tất 50 fit mới với năm k và năm tập con, lưu CSV, cấu hình/hash/
  phiên bản và completed.json. Sau bước fit, notebook có thể đọc lại artifact đã
  khớp cấu hình/hash/phiên bản để tạo bảng và hình; output ghi rõ nguồn. Có thể buộc
  fit mới bằng `reuse_completed_run=False`. Chỉ số gom cụm là nội bộ trên tập đã fit.
- Kiểm thử offline sau các bổ sung: 12/12 thành công. Kiểm tra notebook và ứng viên
  đưa lên Git được thực hiện cục bộ; chưa coi đây là GitHub Actions đã qua.
- Bản sao `file jupyter/` được bỏ qua bởi Git. Không push, merge hoặc tạo PR trong
  bước bàn giao này; chủ repo thực hiện theo `docs/upload-notebooks.md`.

## Hiện trạng ban đầu

Chỉ có PDF đề bài 102.764 byte và thư viện tạm đọc PDF từ phiên trước.
Không có mã nguồn, dataset, mô hình, notebook, web demo hoặc Git repository.
Không có logic đang hoạt động bị thay đổi. Đề PDF giữ nguyên và không commit.

## Quyết định do người dùng xác nhận

- Tên `isolet-n14`; chủ repo `huynhtamtri2006-gif`.
- Đồng ý Public sau kiểm tra.
- MIT cho mã nguồn do nhóm viết.
- Nhóm hiện có Huỳnh Tâm Trí và Cao Minh Luân; username của Luân bổ sung sau.

## Đã kiểm chứng

| Hạng mục | Bằng chứng thực tế |
|---|---|
| Môi trường sạch | Tạo `.venv`, cài requirements và `pip install -e .` thành công; `pip check` không có phụ thuộc lỗi |
| Python và nền tảng | Windows, Python 3.14.7; bản khóa dependency trong requirements-lock.txt |
| ISOLET | OpenML data ID 300, version 1; đúng 7797 × 617, 26 lớp; CSV 31,11 MiB |
| Kiểm kê | Không khuyết/trùng tính cả nhãn; 298–300 mẫu/lớp; không xóa mẫu |
| EDA | 7 loại biểu đồ, bảng kiểm kê 617 cột và 285 cặp tương quan tuyệt đối >0,9 |
| Phân lớp | 3 mô hình × 5 fold và holdout 80/20; có bảng từng fold, SD, thời gian và OOF |
| Validation curve | 7 giá trị k × 5 fold, chỉ trên phần train của holdout |
| Gom cụm | 2 thuật toán × 5 số cụm × 5 tập 4/5, 50 lần fit hoàn tất |
| Kiểm thử | 12/12 unittest thành công; gồm data/pipeline/CV và các chốt an toàn GitHub bằng mock |
| Cú pháp | compileall cho src/scripts/tests thành công; các lệnh nghiên cứu đều chạy thực tế |
| GitHub dry run | In đúng kế hoạch 12 Issues, 5 Milestones và 4 trạng thái; không gọi mạng trong chế độ mặc định |

Artifact đầy đủ và giới hạn khoa học tại [results/published](../results/published/README.md).
Thư mục published chỉ nhận lần chạy full có completed.json; không lấy output đang ghi dở.
Đây là kết quả baseline mới tạo, không phải báo cáo học phần đã được nhóm nghiệm thu.

## Kiểm tra Git và công bố

PDF gốc giữ nguyên; môi trường, công cụ tạm, raw dataset, cache, mô hình và tài liệu
riêng tư bị loại khỏi Git. Danh tính commit dùng username GitHub/noreply do chủ repo
cung cấp, không dùng email cá nhân cấu hình trước đó. Bộ quét chữ ký không thay thế
việc review diff thủ công.

Đã tạo commit khởi tạo thật `267b333` và clone bằng Git vào một thư mục khác.
Kiểm tra module import trỏ đúng mã trong clone, 12/12 tests pass, audit tái chạy
trên toàn bộ dữ liệu bằng đường dẫn `--data` và cho cùng thống kê. Kiểm tra này
dùng lại môi trường `.venv` đã cài sạch, `PYTHONPATH` trỏ `src/` của clone; không
coi là đã cài trên máy hay hệ điều hành thứ hai. Bộ quét trên clone kiểm tra 107
file, khoảng 1 MiB, không khớp chữ ký bí mật. CI Actions được cập nhật theo phiên
bản v7 trong tài liệu chính thức; CI trực tuyến vẫn cần kiểm tra sau push.

`origin` là `https://github.com/huynhtamtri2006-gif/isolet-n14.git`;
repository Public đã được tạo và push thành công bằng tài khoản chủ repo. Nhánh `main`,
`develop`, `feature/data-audit`, `feature/classification`, `feature/clustering`
được chuẩn bị từ cùng bản khởi tạo đã kiểm chứng, không có lịch sử công việc giả.

Git ownership khác nhau giữa sandbox và tài khoản máy được xử lý bằng ngoại lệ
`safe.directory` riêng tiến trình cho đúng checkout/.git, không đổi cấu hình Git
toàn máy và không đổi quyền truy cập thư mục.

## Chưa thực hiện / cần nhóm bổ sung

- Người dùng đã tự đăng nhập và publish bằng Terminal với `--skip-project`;
  repo Public, 12 Issues và 5 Milestones đã được kiểm tra thành công sau lần chạy.
  Nhánh Git đã push; bước Projects không nằm trong lần publish thành công đó.
- Đối chiếu API ngày 2026-12-11: 12 Issues vẫn OPEN, có ruleset Active tên
  `protect-main-owner-merge`; chưa có lượt chạy CI trả về. Chưa nghiệm thu CI
  Windows/Linux hoặc kiểm thử thực tế quyền merge bằng tài khoản thành viên.
- Chưa có web demo hoặc mô hình suy luận đã lưu.
- Chưa có báo cáo PDF, hồ sơ họp/phân công XLSX/đánh giá chéo thực tế; mẫu không phải dữ liệu đã xảy ra.
- Username của Luân và hạn nộp chưa có. Phân công là đề xuất chờ nhóm nhận việc.
- Cần xác nhận với giảng viên cách đánh giá gom cụm, danh sách nhóm hai người,
  và hoàn thiện diễn giải biểu đồ/nghiên cứu. Chưa đánh giá người nói hoàn toàn mới.

## Hướng dẫn nhiệm vụ bổ sung ngày 2026-12-11

Đã đối chiếu lại PDF 12 trang, mã nguồn và artifact. Bốn lần chạy công bố đều có
completed.json; số dòng fold classification/curve/clustering lần lượt 15/35/50.
Phần EDA có F=298 mẫu, M=299, lớp khác=300; 285 cặp r>0,9, không có r<−0,9.
Không chạy lại mô hình hoặc thay số liệu baseline trong lần rà soát này.

Tạo [hai file nhiệm vụ và lộ trình](tasks/README.md),
[dàn ý báo cáo](report-outline.md). File nhiệm vụ là phân chia chuyên môn;
không xác nhận đóng góp của Luân. Phần còn thiếu đáng chú ý là khảo sát vùng
dưới khớp trên validation curve, cách hiểu CV gom cụm và hồ sơ nộp cuối.
Các Issues trực tuyến không được tự động đổi nội dung/trạng thái trong lần này.
