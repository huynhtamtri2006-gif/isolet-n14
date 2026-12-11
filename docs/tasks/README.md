# N14 / ISOLET — lộ trình làm đủ hai gói nhiệm vụ

Cập nhật: **2026-12-11**. Phạm vi: nhóm 17, mã N14, lớp 15DHTH07,
repository `isolet-n14`. Repo `ml-stroke-da01-nhom17` là đề tài khác.

## 1. Đọc file nào trước?

| Tài liệu | Dùng khi nào? |
|---|---|
| [Gói của Huỳnh Tâm Trí](huynh-tam-tri.md) | Hiểu mã nguồn, phân lớp, CV/holdout, validation curve, kiểm thử và đóng gói |
| [Gói trước đây đề xuất cho Cao Minh Luân](cao-minh-luan.md) | Nguồn dữ liệu, EDA, tiền xử lý, tương quan, gom cụm và tổng hợp báo cáo |
| [Dàn ý báo cáo](../report-outline.md) | Biến các bảng/hình thành báo cáo 15–20 trang |
| [Đề và ma trận yêu cầu](../assignment.md) | Đối chiếu từng mục với yêu cầu giảng viên |
| [Kết quả đã chạy](../../results/published/README.md) | Đọc số liệu thật, không cần chạy lại ngay |

Trước lần cập nhật này chỉ có phân công chung trong `docs/team.md`,
`docs/project-plan.json` và 12 GitHub Issues, chưa có hướng dẫn riêng từng người.
Hai file mới là **hai gói chuyên môn**, không phải bằng chứng ai đã làm xong.
Nếu Trí thực hiện cả hai, ghi Trí là người thực hiện thực tế; không ghi Luân đã
review, họp hoặc làm thí nghiệm khi chưa có việc đó. Không tự điền đánh giá chéo.

## 2. Bài này thực sự yêu cầu gì?

**Phân lớp:** từ 617 số mô tả một lần đọc, dự đoán chữ cái A–Z.
Mô hình được học cùng nhãn ở train rồi đánh giá trên mẫu không dùng để fit.

**Gom cụm:** chỉ dùng 617 đặc trưng để tìm nhóm gần nhau. Nhãn chữ cái chỉ
dùng phân tầng mẫu và đối chiếu sau fit; không đưa nhãn vào đầu vào gom cụm.

Hai câu hỏi N14 phải trả lời bằng số liệu:

1. Một lần chia 80/20 khác CV phân tầng 5 phần thế nào? Mô hình nào dao động
   nhiều giữa các phần? Có dấu hiệu quá khớp nào?
2. B, C, D, E, G, P, T có được gom chung không? Chung một phần hay toàn bộ,
   và nhận xét có ổn định qua các lần fit không?

Đầu vào là **đặc trưng âm học trích xuất sẵn**. Chưa có hệ thống nhận WAV trực
tiếp. Web demo, PCA/LDA và giảm chiều không phải yêu cầu bắt buộc của bài N14.
Đừng đưa yêu cầu của đồ án stroke sang đề này.

## 3. Đã có gì, còn thiếu gì?

Kiểm tra artifact tại thời điểm cập nhật, không huấn luyện lại trong lần rà soát:

| Hạng mục | Đã có bằng chứng | Việc còn làm để nộp |
|---|---|---|
| Dữ liệu | 7.797 × 617, 26 lớp; không khuyết/trùng tính cả nhãn | Viết mô tả nguồn, dòng/cột/nhãn bằng lời mình |
| EDA | 7 loại biểu đồ, inventory đủ 617 cột | Nhận xét cụ thể từng hình; đánh số/chú thích trong báo cáo |
| Tương quan | 285 cặp có r > 0,9; không có cặp r < -0,9 ở bảng xuất hiện tại | Chọn ví dụ để phân tích sự dư thừa; không chỉ chèn heatmap |
| Phân lớp | 15 dòng metric = 3 mô hình × 5 fold; thêm holdout | Đọc per-class/confusion, giải thích SD và chênh lệch |
| Validation curve | 35 dòng = 7 giá trị k × 5 fold | Vùng dưới khớp chưa rõ trong dải đang thử; cần khảo sát thêm để đáp ứng đề |
| Gom cụm | 50 dòng = 2 thuật toán × 5 số cụm × 5 tập 4/5 | Xác nhận phương pháp đánh giá với giảng viên; phân tích cả 5 lần fit |
| Tài liệu | Danh mục nguồn và khai báo AI | Trích dẫn đúng đoạn, giải thích từng ý đã vận dụng |
| GitHub | Repo Public, 12 Issues đang mở, 5 Milestones đã tạo | Issue mở không có nghĩa mã chưa chạy; còn bước review/nghiệm thu |
| Ruleset | Có ruleset Active tên `protect-main-owner-merge` | Không coi tên ruleset là bằng chứng mọi quyền đã được kiểm thử |
| CI | Có file workflow; API chưa trả về lượt chạy CI nào | Kiểm tra tab Actions, không ghi CI đã pass |
| Hồ sơ cuối | Có mẫu biên bản/phân công | Chưa có PDF báo cáo, biên bản thật, XLSX và phiếu đánh giá chéo thực tế |

Mỗi lần chạy được công bố đều có `completed.json`; các số ở trên là đầu ra mã
đã kiểm chứng, chưa phải chứng nhận nhóm đã hiểu và hoàn tất báo cáo.

## 4. Thang điểm để ưu tiên công sức

| Phần | Điểm | Nên dành công sức vào |
|---|---:|---|
| A | 4,0 | Hiểu dữ liệu, kiểm kê, ít nhất 6 loại biểu đồ và giải thích scatter |
| B | 3,0 | Tiền xử lý, tương quan, mô hình, đánh giá, thời gian, hai câu hỏi N14 |
| C | 1,0 | Ít nhất 3 tài liệu, có ít nhất 1 tiếng Anh; nêu ý áp dụng |
| D | 1,0 | Bố cục, số hiệu hình/bảng, chú thích và được nhắc trong chữ |
| E | 1,0 | Hồ sơ nhóm thực tế và đánh giá chéo theo quy định |

Mã chỉ là phương tiện tạo bằng chứng. Phần A có số điểm cao nhất, nên đừng bỏ
nhận xét biểu đồ để dành toàn bộ thời gian viết thêm mô hình hoặc web.

## 5. Thứ tự nếu Trí làm cả hai gói

Các buổi dưới đây là thứ tự gợi ý, không phải buổi họp đã diễn ra hay hạn nộp.

| Buổi | Học và làm | Đầu ra trước khi chuyển bước |
|---|---|---|
| 1 | Đọc đề và dữ liệu — gói Luân, mục L1–L2 | Tự giải thích X, y, 7.797 mẫu, 617 cột, 26 lớp |
| 2 | EDA, tương quan, quyết định tiền xử lý — L3–L4 | Nhận xét 7 hình và số bản ghi bị tác động |
| 3 | Pipeline và ba mô hình — gói Trí, T1–T2 | Bảng so sánh có TB ± SD và thời gian |
| 4 | Câu hỏi CV, confusion và curve — T3–T4 | Hai đoạn phân tích, bảng nhầm lẫn; khảo sát dưới khớp nếu cần |
| 5 | Gom cụm — L5–L6 | Bảng nội tại, chọn k, nhận xét bảy chữ qua 5 lần fit |
| 6 | Viết theo dàn ý — L7 và phần chung | Bản báo cáo có nguồn, hình/bảng được giải thích |
| 7 | Tái lập, kiểm tra và đóng gói — T5–T6 | Chạy lại được, PDF/XLSX thực tế, ZIP đúng cấu trúc |

## 6. Mở và chạy dự án

PowerShell, từ thư mục repository:

```powershell
# Nếu .venv đã tồn tại và từng chạy được, không cần cài lại ngay.
.\.venv\Scripts\python.exe -m isolet_n14 --help
Test-Path data/raw/isolet.csv
```

Nếu chưa có venv, làm phần cài đặt trong README. Chỉ khi CSV chưa tồn tại mới chạy:

```powershell
.\.venv\Scripts\python.exe -m isolet_n14 download
```

Để học cách đọc đầu ra, mở `results/published/` trước. Chạy lại không làm thay
phần hiểu số liệu. Khi cần tái lập, chọn tên thư mục **mới**, ví dụ:

```powershell
.\.venv\Scripts\python.exe -m isolet_n14 audit --out results/runs/audit-study-01
.\.venv\Scripts\python.exe -m isolet_n14 classify --out results/runs/classify-study-01
.\.venv\Scripts\python.exe -m isolet_n14 curve --out results/runs/curve-study-01
.\.venv\Scripts\python.exe -m isolet_n14 cluster --out results/runs/cluster-study-01
```

Nếu báo output không rỗng, đổi hậu tố `-02`, không xóa kết quả cũ để chạy lại.
Không dùng `--smoke` làm kết quả báo cáo. Thời gian có thể khác máy chạy trước.

## 7. Quy tắc ghi nhận tiến độ

- [ ] Đã mở file đầu ra và hiểu ý nghĩa của từng cột đang dùng.
- [ ] Có đoạn phân tích bằng lời người thực hiện, dẫn đến bảng/hình cụ thể.
- [ ] Nêu giới hạn, không biến quan sát một fold thành kết luận cho tất cả.
- [ ] Ghi người thực hiện thật, ngày và bằng chứng; không nhận thay đóng góp.
- [ ] Chỉ nghiệm thu Issue khi đủ tiêu chí, không chỉ vì có một file mã.

12 Issues giữ nguyên trạng thái trực tuyến trong lần cập nhật hướng dẫn này.
Hai file nhiệm vụ cũng chưa tự được upload chỉ vì đã tạo cục bộ; cần commit/PR
để xuất hiện trên GitHub theo quy tắc bảo vệ `main`.
