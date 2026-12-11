# Gói trước đây đề xuất cho Cao Minh Luân — dữ liệu, EDA và gom cụm

Phạm vi N14/ISOLET, cập nhật 2026-12-11. Đây là hướng dẫn một **gói công việc**,
không xác nhận Luân đã nhận, làm hay review. Nếu Trí làm gói này, ghi Trí là người
thực hiện trong hồ sơ thực tế. [Gói phân lớp và tái lập](huynh-tam-tri.md) bổ sung
phần còn lại để hoàn thành toàn bài.

## L1. Hiểu nguồn và đơn vị quan sát

Đọc trang 2–3, 5 và 12 của PDF đề, `docs/assignment.md`, rồi đọc
`data/raw/openml_description.txt` trên máy và [UCI ISOLET](https://archive.ics.uci.edu/dataset/54/isolet).
File raw chứa thông tin gốc, bị Git bỏ qua; không cần chép toàn bộ vào báo cáo.

Viết lại khoảng nửa đến một trang trả lời:

1. Ai tạo dữ liệu, thu thập bằng cách nào, mục tiêu nhận dạng là gì?
2. Mỗi dòng là gì? Một lần đọc tên một chữ cái, không phải một người.
3. 617 cột đầu vào là gì? Đặc trưng âm học đã trích xuất, liên tục, được nguồn
   mô tả là đưa về khoảng [-1, 1]. Đây không phải 617 file âm thanh.
4. Nhãn là gì? Mã 1..26 tương ứng A..Z; mã đã chuyển về chữ cái.
5. Vì sao 7.797 thay vì 7.800? Nguồn mô tả 150 × 26 × 2, thiếu ba lần ghi nhận.

Mô tả OpenML nói không biết chính xác thứ tự các nhóm đặc trưng. Không suy diễn
f419 là tần số, f395 là độ ồn hay gán đơn vị Hz/dB nếu không có chứng cứ.

- [ ] Mô tả nguồn, đơn vị quan sát, đầu vào và đầu ra bằng lời mình.
- [ ] Dẫn ít nhất một nguồn gốc, không chỉ dẫn công cụ tải dữ liệu.
- [ ] Tách ba mẫu bị thiếu khỏi khái niệm ô khuyết trong bảng.

Liên quan [N14-02](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/2).

## L2. Kiểm kê toàn bộ dữ liệu

Đọc `src/isolet_n14/audit.py` và các file trong `results/published/audit/`:

| File | Cần lấy gì? |
|---|---|
| `summary.json` | Kích thước, khuyết, trùng, lớp, cờ IQR và số dòng xóa |
| `inventory.csv` | Đủ 617 cột, kiểu, unique, missing, count/mean/std/min/quartiles/max |
| `class_counts.csv` | Số mẫu từng lớp và tỷ lệ |
| `high_correlation_pairs.csv` | Hai tên cột và hệ số tương quan |

Số đã kiểm tra: 7.797 mẫu, 617 đặc trưng, 26 lớp; không ô khuyết; không dòng
trùng khi tính cả nhãn; không cột hằng. F có 298 mẫu, M có 299, các lớp còn lại
300. Tỷ lệ mỗi lớp = số mẫu lớp / 7.797; tỷ lệ lớn nhất/nhỏ nhất khoảng 1,0067.
Không cần áp dụng cân bằng lớp chỉ vì đây là bài phân lớp.

Báo cáo nên có một bảng tóm tắt dễ đọc; bảng 617 dòng giữ trong artifact hoặc
phụ lục điện tử, không dùng hết 15–20 trang để chụp bảng.

- [ ] Phân biệt cột đầu vào với cột nhãn, đừng báo X có 618 đặc trưng.
- [ ] Viết nhận xét mức lệch lớp bằng số, không chỉ nói “cân bằng”.
- [ ] Kiểm tra số liệu tự tính khớp bảng nguồn trước khi đưa vào PDF.

## L3. Viết nhận xét cho ít nhất sáu loại biểu đồ

Đã có bảy loại trong `results/published/audit/figures/`:

| Hình | Trả lời câu hỏi nào? | Cách đọc trước khi viết |
|---|---|---|
| `01_class_counts.png` | Lớp nào ít/nhiều, lệch bao nhiêu? | Dùng 298–300 và tỷ lệ, không suy ra khó/dễ từ số mẫu |
| `02_histogram.png` | f419 phân bố thế nào? | Tìm vùng tập trung, biên, lệch; không mặc định chuẩn |
| `03_boxplot.png` | f419 khác giữa B/C/D/E/G/P/T không? | So trung vị, IQR, mức chồng lấn và điểm cực trị |
| `04_violin.png` | Phân phối f395 của bảy chữ ra sao? | So hình dạng mật độ và độ chồng lấn, không chỉ độ cao |
| `05_scatter.png` | Hai cột phân biệt các lớp đến đâu? | Các đám màu có trùng nhau không, có tách được hết 26 lớp không? |
| `06_correlation.png` | Các đặc trưng liên hệ mạnh không? | Hình chỉ phóng to 20 cột; bảng cặp tính đủ 617 cột |
| `07_ecdf.png` | Tỷ lệ mẫu dưới một ngưỡng khác nhau không? | Với ngưỡng x, đọc tỷ lệ tích lũy y cho từng chữ |

Với mỗi hình, viết 3–5 câu theo khung: hình đo gì → quan sát cụ thể → ý nghĩa
cho bài toán → giới hạn. Đánh số, đặt chú thích, nhắc số hình trong phần chữ.
Trục phải rõ; giá trị đặc trưng là thang do nguồn cung cấp, chưa có đơn vị vật lý.

Scatter bắt buộc: `scatter_selection.json` ghi cặp **f419/f395**. Mã xếp hạng
ANOVA F-score trên train 80% cố định rồi chọn cột thứ hai có tương quan tuyệt
đối với cột đầu <0,9; bước lọc tương quan hiện dùng dữ liệu đầy đủ cho mục đích EDA.
Nêu đúng tiêu chí này, không nói “đã duyệt hết mọi cặp và tìm cặp tối ưu”.
Các mô hình phân lớp vẫn dùng toàn bộ 617 cột; không dùng lựa chọn EDA này như
feature selection đã được đánh giá độc lập trong CV.

- [ ] Có ít nhất 6 loại hình khác nhau, không đếm nhiều histogram thành nhiều loại.
- [ ] Mỗi hình có dữ liệu, trục, thang/đơn vị và nhận xét riêng.
- [ ] Giải thích căn cứ chọn scatter; nêu hai chiều còn nhiều lớp chồng lấn.
- [ ] Không kết luận phân lớp thất bại chỉ từ hình 2D.

Liên quan [N14-03](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/3).

## L4. Giải thích tiền xử lý, ngoại lai và tương quan

Quyết định hiện có:

- Không có khuyết nên không có ô thực tế cần điền; vẫn có imputer dự phòng.
- Đầu vào là số; không cần one-hot cho 617 cột. Ánh xạ nhãn chữ không phải
  mã hóa thuộc tính hạng mục đầu vào.
- IQR gắn cờ 124.512 ô thuộc 7.534 dòng; **không xóa dòng nào**. Cờ thống kê chưa
  chứng minh ghi âm sai. Xóa mọi dòng có ít nhất một cờ sẽ loại phần lớn dữ liệu.
- Chuẩn hóa nằm trong pipeline mỗi lần fit; dù nguồn đã đưa giá trị về [-1,1],
  phương sai các cột vẫn có thể khác. Việc dùng scaler cần được giải thích.
- Trong bảng tương quan hiện tại có **285 cặp r>0,9**, **0 cặp r<−0,9**.
  Không bắt buộc loại hết cột tương quan cao; nếu loại, phải có cách đánh giá.

Đầu ra viết: một bảng “vấn đề → số lượng → quyết định → lý do”, khoảng nửa
trang phân tích tương quan và một vài cặp tên cột/r thật trích từ CSV.
Ma trận Pearson đầy đủ tạo lại ở `results/runs/<lần-audit>/correlation.csv`;
bản công bố chỉ giữ heatmap phóng to và danh sách cặp gọn.

- [ ] Báo số mẫu/cột/ô bị thay đổi chính xác; số dòng xóa hiện tại bằng 0.
- [ ] Không ghi “đã làm sạch hết ngoại lai” khi chỉ gắn cờ.
- [ ] Nêu cặp tương quan dương mạnh theo đề và phân biệt ngưỡng tuyệt đối.

Liên quan [N14-04](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/4).

## L5. Đọc kết quả hai nguyên lý gom cụm

K-Means tối ưu độ gần với tâm cụm; Agglomerative/Ward gộp nhóm theo phân cấp.
Hai nguyên lý khác nhau, không phải hai tên của cùng một mô hình.

Mở `results/published/clustering/summary.csv`, `fold_metrics.csv`,
`interpretation.json` và `src/isolet_n14/experiments.py::clustering()`.
Đã thử k={10,15,20,26,30}, mỗi thuật toán trên năm tập train 4/5.

| Độ đo | Cách đọc |
|---|---|
| Silhouette | Cao hơn thường biểu thị tách cụm tốt hơn theo khoảng cách đang dùng |
| Davies–Bouldin | Thấp hơn thường tốt hơn |
| ARI/NMI | Đối chiếu với nhãn sau fit, không phải chỉ số nội tại hoặc nhãn fit |
| Fit seconds | Thời gian fit thuật toán; preprocessing được lưu riêng |

Ở k=26: K-Means có Silhouette 0,0744 ± 0,0019, ARI 0,4580 ± 0,0293;
Agglomerative có Silhouette 0,0653 ± 0,0038, ARI 0,4856 ± 0,0219.
Đừng gọi ARI=0,458 là accuracy 45,8%.

Trong dải đã thử, K-Means có Silhouette trung bình cao nhất ở k=10 nhưng gần
k=15 so với dao động. Agglomerative có Silhouette cao nhất và Davies–Bouldin
thấp nhất ở k=15. Vì vậy 26 lớp thật chưa chứng minh 26 cụm tối ưu.
Silhouette khá thấp gợi ý tách cụm yếu theo không gian đã dùng; không phủ nhận
kết quả phân lớp có giám sát cao hơn.

**Điểm cần xác nhận với giảng viên:** đề yêu cầu CV cho mọi mô hình; trong khi
Agglomerative không có predict cho mẫu mới. Quy trình hiện tại đo nội tại trên
tập 4/5 vừa được fit, rồi lấy TB ± SD qua năm lượt. Đây là refit các tập con,
không phải chấm dự đoán trên fold 1/5 giữ lại. Không viết phương pháp khác với mã.
Silhouette dùng 1.500 mẫu/tập; các độ đo còn lại dùng toàn bộ tập được gom.

- [ ] Bảng cả hai mô hình có nội tại TB ± SD, thời gian và phạm vi đo.
- [ ] Bàn cách chọn k bằng nội tại; ARI/NMI chỉ dùng đối chiếu sau fit.
- [ ] Ghi cách hiểu CV gom cụm đã được giảng viên xác nhận, nếu có.

Liên quan [N14-08](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/8)
và [N14-09](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/9).

## L6. Trả lời B, C, D, E, G, P, T có chung cụm không?

Mở cả năm file `*_k26_fold<N>_letter_cluster_proportions.csv` của mỗi thuật toán.
Hàng = chữ thật; cột = ID cụm; tổng mỗi hàng bằng 1. Tỷ lệ một ô cho biết bao
nhiêu phần mẫu của chữ đó nằm trong cụm, không phải độ chính xác.

Làm lần lượt:

1. Trích bảy hàng B/C/D/E/G/P/T, giữ mọi cột cụm.
2. Đọc tỷ lệ từng hàng, tìm cụm có tỷ lệ lớn nhất và mức phân tán.
3. Xem các chữ có cùng cụm trội trong **cùng một lần fit**.
4. Lặp lại đủ năm lần; không so số ID giữa lần fit vì ID tùy ý.
5. Kết luận mức chia sẻ cụm, sự ổn định và giới hạn, không mặc định giống âm
   thì mọi mẫu phải ở cùng cụm.

Tổng hợp trực tiếp ngày 2026-12-11 từ các bảng có sẵn, không chạy thêm mô hình:

| Cặp chữ | Cùng cụm trội trong K-Means, số lượt/5 | Agglomerative, số lượt/5 |
|---|---:|---:|
| G/T | 4/5 | 2/5 |
| E/P | 1/5 | 5/5 |
| D/P | 3/5 | 3/5 |
| B/E | 1/5 | 2/5 |
| C với từng chữ khác trong sáu chữ còn lại | 0/5 cho từng cặp | 0/5 cho từng cặp |

Cách tính bảng: trong từng lượt lấy `idxmax` của mỗi hàng, kiểm tra hai chữ có
cùng ID trong lượt đó không, rồi đếm qua năm lượt. Nếu có đồng hạng cực đại,
`idxmax` lấy cột xuất hiện đầu tiên; cần kiểm tra tie nếu thay dữ liệu/cấu hình.
Đây chỉ là **chỉ báo cụm trội**, không phải xác suất mọi cặp mẫu chung cụm, cũng
không chứng minh các phân phối không chồng lấn khi cụm trội khác nhau.

Ví dụ K-Means fold 1: B có 46,7%, D 23,8%, E 41,7% ở cụm trội chung số 1.
Không chữ nào trong ba chữ đó có hơn 50% ở cụm này. Vì vậy câu “B/D/E đều được
gom hoàn toàn vào cụm 1” là sai. Cả bảy chữ không có cùng một cụm trội trong
các lượt này; nhận xét “đọc giống nhau” chỉ được hỗ trợ một phần theo cách đo.

Để tự kiểm tra bảng cặp, có thể đọc CSV bằng pandas và dùng:

```python
import pandas as pd

focus = ["B", "C", "D", "E", "G", "P", "T"]
path = "results/published/clustering/kmeans_k26_fold1_letter_cluster_proportions.csv"
table = pd.read_csv(path, index_col=0).loc[focus]
dominant_cluster = table.idxmax(axis=1)
dominant_share = table.max(axis=1)
print(pd.DataFrame({"cluster": dominant_cluster, "share": dominant_share}))
```

- [ ] Báo rõ thuật toán, k, fold và tỷ lệ khi nêu ví dụ.
- [ ] Viết kết luận cho đủ năm lần, không chỉ dùng heatmap fold 1.
- [ ] Phân biệt bằng chứng định lượng với giải thích âm học còn là giả thuyết.

## L7. Tài liệu, báo cáo và hồ sơ thực tế

Đọc `docs/references.md` và [dàn ý báo cáo](../report-outline.md). Chọn ít nhất
ba tài liệu, có ít nhất một tiếng Anh; với mỗi nguồn ghi ý đã dùng và vị trí áp
dụng. Ví dụ: UCI cho nguồn dữ liệu; tài liệu scikit-learn cho pipeline/CV;
clustering guide cho cách đọc chỉ số. Chèn trích dẫn đúng đoạn, không chỉ liệt kê cuối.

Chuyển các ghi chú L1–L6 thành phần A, phần tiền xử lý/tương quan và gom cụm
trong B, ghép với phần phân lớp của gói Trí. Soát hình/bảng phải có số hiệu,
chú thích, tên trục và được nhắc trong chữ. Khai báo AI đúng phạm vi đã dùng.

`docs/templates/meeting.md` chỉ là mẫu, chưa phải biên bản họp. Chỉ điền sự
kiện thật. `assignment.csv` chưa phải `phan_cong.xlsx`; cần tạo bảng Excel thật,
ghi cả kế hoạch lẫn người thực hiện/kết quả thực tế. Không điền thay phiếu đánh
giá chéo hoặc bịa buổi họp/người review. Nếu thực hiện một mình, trao đổi giảng
viên về cách nộp phần E và danh sách nhóm thay vì tự tạo bằng chứng phối hợp.

- [ ] Phần A và gom cụm có nhận xét đủ để người đọc hiểu lập luận.
- [ ] Đủ tài liệu và trích dẫn có chỗ áp dụng.
- [ ] Báo cáo đạt 15–20 trang theo quy định; hồ sơ chưa có thì ghi là chưa có.
- [ ] Ghi nhận đúng người thực hiện thật, không suy từ tên file nhiệm vụ.

Liên quan [N14-10](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/10)
và [N14-11](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/11).
