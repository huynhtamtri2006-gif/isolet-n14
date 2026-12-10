# Phân tích đề bài N14

Nguồn: PDF đề bài lớp 15DHTH07, học kỳ 1 năm học 2026–2027 trong thư mục gốc.
PDF giữ nguyên trên máy, không đưa vào Git do có danh sách lớp. Bản này tóm tắt yêu cầu,
không sao chép danh sách nhóm khác.

## Mục tiêu và phạm vi

Nhóm 17, N14: nhận dạng tên 26 chữ cái đọc thành tiếng. Đầu vào là 617 đặc trưng
âm học được trích xuất sẵn của 7.797 lần đọc. Nhãn là chữ A–Z. Có cả phân lớp và
gom cụm; không có yêu cầu thu âm, xử lý WAV trực tiếp hoặc giảm chiều bắt buộc.

PDF ghi ba thành viên và Cao Minh Luân là nhóm trưởng. Chủ repository xác nhận
ngày 2026-12-10 nhóm hiện có hai người: Huỳnh Tâm Trí và Cao Minh Luân; danh sách
thực tế hiện tại được dùng trong tài liệu dự án. Cần đối chiếu thay đổi với giảng viên.
Không có hạn nộp cụ thể trong PDF.

## Ma trận yêu cầu và đầu ra

| Phần | Điểm | Yêu cầu | Đầu ra/công việc |
|---|---:|---|---|
| A | 4.0 | Tải đúng dữ liệu, đọc mô tả, kiểm kê từng cột, tỷ lệ lớp | `isolet download`, `isolet audit`; nhóm viết diễn giải |
| A | | ≥6 loại biểu đồ; scatter hai đặc trưng có căn cứ; mỗi hình có nhận xét | 7 hình EDA; nhóm hoàn thiện chú thích/nhận xét |
| B | 3.0 | Khuyết, ngoại lai, mã hóa nếu có; số bản ghi bị tác động | Inventory, IQR flags, pipeline; hiện không xóa ngoại lai |
| B | | Ma trận tương quan, cặp r >0.9 | `correlation.csv`, `high_correlation_pairs.csv` (bao gồm cả r<-0.9) |
| B | | ≥3 họ phân lớp, CV phân tầng 5 phần, trung bình ± SD, thời gian | Logistic Regression, kNN, Random Forest; `isolet classify` |
| B | | ≥2 nguyên lý gom cụm, nội tại, số cụm và biến động | K-Means, Agglomerative; `isolet cluster` |
| B | | Validation curve train/validation theo một siêu tham số | `isolet curve`, số láng giềng k |
| B/N14 | | So sánh một lần chia với CV 5 fold | Bảng holdout 80/20 và CV, các fold riêng |
| B/N14 | | B,C,D,E,G,P,T có chung cụm không? | Bảng chữ–cụm, tỷ lệ và heatmap; nhóm đọc và kết luận |
| C | 1.0 | ≥3 tài liệu, ≥1 tiếng Anh, nêu ý áp dụng | `docs/references.md` và trích dẫn trong báo cáo |
| D | 1.0 | Bố cục, số mục, số hình/bảng, được nhắc trong chữ | Báo cáo cuối, chưa có |
| E | 1.0 | Biên bản họp, phân công, đánh giá chéo | Mẫu trong docs; chỉ ghi sự kiện thực tế |

## Đánh giá và giới hạn phương pháp

Phân lớp dùng cấu hình cố định, cùng `StratifiedKFold(5, shuffle=True, random_state=42)`.
Điền khuyết bằng trung vị và chuẩn hóa nằm trong pipeline mỗi lần fit. CV toàn bộ
dữ liệu là baseline mô tả để so sánh với holdout 80/20 cùng seed. Không chọn tham số
bằng các điểm này rồi gọi chúng là đánh giá độc lập; muốn tối ưu cần nested CV hoặc
tập test giữ riêng. Validation curve chỉ dùng phần train của holdout cố định.

Độ lệch chuẩn dùng mẫu (`ddof=1`), không phải khoảng tin cậy 95%. Thời gian fit
phân lớp bao gồm pipeline; gom cụm tách thời gian tiền xử lý khỏi fit thuật toán.
Mọi thời gian phụ thuộc phần cứng, phiên bản và số luồng; không so tuyệt đối giữa máy.

Đề ghi CV cho mọi mô hình, còn Agglomerative không có predict cho dữ liệu mới.
Mã hiện chạy hai thuật toán trên năm tập 4/5, dùng nhãn chỉ để phân tầng và đối
chiếu sau fit. Chỉ số nội tại trung bình ± SD đo chất lượng khi refit các tập con,
**không phải** chất lượng dự đoán trên phần giữ lại. Cần xác nhận cách hiểu với
giảng viên (Issue N14-08). Silhouette lấy tối đa 1.500 mẫu, seed cố định; các chỉ số
khác dùng toàn bộ tập được fit. Không chọn k bằng ARI/NMI rồi gọi là không giám sát.

Một người có nhiều lần đọc; phân tầng theo chữ không bảo đảm tách người nói.
Chưa có speaker ID đã xác minh nên chưa đánh giá người nói hoàn toàn mới. Không
suy đoán ID người nói từ thứ tự dòng. ANOVA và scatter chỉ là EDA, không thay thế
đánh giá 617 chiều; tương quan cặp dùng toàn bộ dữ liệu chỉ để mô tả.

## Hồ sơ nộp

`HocMay_BTN_Nhom17_15DHTH07.zip`: `baocao.pdf` 15–20 trang theo A–E,
`ma_nguon/` chạy lại được và requirements, `bien_ban_hop.pdf`, `phan_cong.xlsx`.
Phiếu đánh giá chéo từng người nộp riêng, không công khai trong nhóm/GitHub.
Đặt seed; khai báo công cụ AI; giải thích được mã khi được hỏi.
Trong 24 giờ đầu nộp trễ trừ 20% điểm đạt được, sau 24 giờ không nhận (theo PDF).
