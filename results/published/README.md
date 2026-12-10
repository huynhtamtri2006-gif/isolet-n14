# Kết quả đã công bố

Các kết quả dưới đây đến từ lần chạy thật ngày 2026-12-10. `run.json` trong từng
thư mục ghi timestamp UTC, phiên bản, seed, cấu hình, số mẫu và mã băm CSV đầu vào;
`completed.json` xác nhận lệnh đã hoàn tất. Không dùng fixture kiểm thử hoặc smoke.

## Tái lập

Sau khi cài và tải dữ liệu theo README, chạy từ gốc repository với thư mục mới:

```powershell
python -m isolet_n14 audit --out results/runs/audit-reproduce
python -m isolet_n14 classify --out results/runs/classification-reproduce
python -m isolet_n14 curve --out results/runs/curve-reproduce
python -m isolet_n14 cluster --out results/runs/clustering-reproduce
```

Môi trường lần chạy: Windows, Python 3.14.7, scikit-learn 1.10.0, cấu hình trong
`configs/default.json`, 1 job và tối đa 2 luồng native. Phiên bản chi tiết trong
`requirements-lock.txt`. Thời gian không bảo đảm giống giữa máy; các solver có thể
khác nhỏ do thư viện nền. Dữ liệu CSV 31,11 MiB được giữ cục bộ, không đưa vào Git.
SHA-256: `bbbcca3047d0f53793aec6758d029be4d69c656eb6b77f99f4d593e519c8a18b`.

## Kiểm kê và EDA

| Chỉ tiêu | Kết quả |
|---|---:|
| Mẫu / đặc trưng / lớp | 7.797 / 617 / 26 |
| Ô khuyết / dòng trùng tính cả nhãn | 0 / 0 |
| Đặc trưng hằng | 0 |
| Số mẫu lớp nhỏ nhất / lớn nhất | 298 / 300 |
| Cặp có tương quan tuyệt đối >0,9 | 285 |
| Ô bị gắn cờ IQR / dòng có ít nhất một cờ | 124.512 / 7.534 |
| Dòng bị xóa | 0 |

Cờ IQR không đồng nghĩa mẫu sai. Xóa mọi dòng có ít nhất một cờ sẽ làm mất phần
lớn dữ liệu, chưa có căn cứ để làm vậy. Các pipeline giữ nguyên dòng; imputer chỉ
là xử lý dự phòng và không cần điền giá trị nào ở bộ tải hiện tại.

[Inventory 617 cột](audit/inventory.csv) · [Số mẫu theo lớp](audit/class_counts.csv) ·
[Các cặp tương quan mạnh](audit/high_correlation_pairs.csv) · [Tiêu chí chọn scatter](audit/scatter_selection.json).
Ma trận tương quan đầy đủ có thể tạo lại bằng audit; không đưa bản lớn lặp lại vào Git.

| Hình | Loại và mục đích | Nhận xét có căn cứ / việc nhóm cần diễn giải thêm |
|---|---|---|
| [1](audit/figures/01_class_counts.png) | Cột, số mẫu từng chữ | 298–300 mẫu/lớp, ít lệch số lượng |
| [2](audit/figures/02_histogram.png) | Histogram f419 | Xem mức tập trung ở biên thang đặc trưng; không giả định phân phối chuẩn |
| [3](audit/figures/03_boxplot.png) | Boxplot f419 của bảy chữ | Đối chiếu trung vị, IQR và điểm cực trị trước khi kết luận khác biệt |
| [4](audit/figures/04_violin.png) | Violin f395 của bảy chữ | Xem mật độ và mức chồng lấn, không chỉ so trung bình |
| [5](audit/figures/05_scatter.png) | Scatter f419–f395 | Nhiều lớp chồng lấn; hai cột không tách hết 26 lớp |
| [6](audit/figures/06_correlation.png) | Heatmap 20 cột đầu ANOVA | Phần phóng to để đọc; danh sách 285 cặp tính trên toàn bộ 617 cột |
| [7](audit/figures/07_ecdf.png) | ECDF f419 của bảy chữ | So tỷ lệ tích lũy theo ngưỡng; nhóm cần phân tích từng chữ trong báo cáo |

## Phân lớp và câu hỏi CV của N14

| Mô hình | Accuracy CV, % ± điểm % | Macro-F1, TB ± SD | Holdout, % | Fit/fold, giây ± SD |
|---|---:|---:|---:|---:|
| Logistic Regression | 95,81 ± 0,47 | 0,9581 ± 0,0048 | 95,83 | 0,99 ± 0,03 |
| Random Forest | 94,73 ± 0,51 | 0,9472 ± 0,0051 | 94,23 | 19,20 ± 1,14 |
| kNN, k=5 | 87,42 ± 1,33 | 0,8738 ± 0,0137 | 86,41 | 0,49 ± 0,04 |

[Bảng đầy đủ](classification/summary.csv) · [Từng fold](classification/fold_metrics.csv) ·
[Tham số thực tế theo phiên bản thư viện](classification/resolved_model_parameters.json).
Ba mô hình đều có bảng per-class, dự đoán out-of-fold và ma trận nhầm lẫn trong
`classification/`; dữ liệu đầu vào không chứa nhãn làm đặc trưng.

Trong cấu hình này, Logistic Regression có điểm CV cao nhất và thời gian fit thấp
hơn Random Forest. SD kNN lớn nhất (1,33 điểm phần trăm). Điểm holdout lệch so với
trung bình CV lần lượt khoảng +0,03; -0,50; -1,01 điểm phần trăm cho Logistic,
Random Forest, kNN. Một lần chia chưa biểu diễn được dao động qua các lần chia.

Train accuracy CV lần lượt là 100%, 100%, 92,80%. Khoảng cách với validation cần
được bàn khi đánh giá quá khớp; số chiều cao tự nó chưa đủ kết luận mô hình hỏng.
SD giữa các fold không phải khoảng tin cậy 95%. Cùng người nói có thể ở cả train
và validation, nên chưa suy rộng sang người nói hoàn toàn mới.

## Validation curve

[Bảng từng fold](curve/fold_metrics.csv) · [Bảng tổng hợp](curve/summary.csv) ·
[Hình train/validation](curve/validation_curve.png).

Trên CV bên trong phần train 80%, k=1 đạt train 100% nhưng validation khoảng
84,74%, cho thấy khoảng cách đáng chú ý. Trong các giá trị đã khảo sát, k=15 có
validation trung bình cao nhất, khoảng 89,71%. Ở k lớn hơn, điểm train giảm và
validation chững lại; chưa có bằng chứng một vùng dưới khớp nghiêm trọng trong
khoảng khảo sát. Không dùng khảo sát này để thay số baseline rồi coi điểm cũ là
đánh giá độc lập; nếu tối ưu cần thiết kế đánh giá tiếp.

## Gom cụm

Đã hoàn tất 2 thuật toán × 5 số cụm × 5 tập 4/5 = **50 lần fit**. Nội tại đo trên
tập được gom sau refit; không phải held-out predictive CV. Silhouette lấy 1.500
mẫu/tập, seed 42; Davies–Bouldin, ARI, NMI dùng toàn bộ tập được gom.

Kết quả ở k=26 để đối chiếu với 26 chữ:

| Thuật toán | Silhouette, TB ± SD | Davies–Bouldin, TB ± SD | ARI, TB ± SD | NMI, TB ± SD | Fit, giây ± SD |
|---|---:|---:|---:|---:|---:|
| K-Means | 0,0744 ± 0,0019 | 2,7540 ± 0,0830 | 0,4580 ± 0,0293 | 0,7057 ± 0,0124 | 3,42 ± 0,92 |
| Agglomerative | 0,0653 ± 0,0038 | 2,8614 ± 0,0519 | 0,4856 ± 0,0219 | 0,7309 ± 0,0083 | 9,02 ± 0,75 |

[Tất cả số cụm](clustering/summary.csv) · [50 lần fit](clustering/fold_metrics.csv) ·
[Phạm vi diễn giải](clustering/interpretation.json).
Thời gian gom cụm chưa bao gồm tiền xử lý (trung bình khoảng 0,38 giây/tập).

Trong phạm vi k={10,15,20,26,30}, Silhouette trung bình K-Means cao nhất ở k=10
(0,0853), nhưng gần k=15 (0,0831) so với mức dao động; chưa có cực đại nổi bật.
Agglomerative có Silhouette cao nhất ở k=15 (0,0881), đồng thời Davies–Bouldin
thấp nhất trong các k thử (2,4303). Vì vậy không có căn cứ chọn 26 chỉ vì có 26 lớp.
Silhouette khá thấp trong các cấu hình, gợi ý các cụm không tách rõ theo khoảng
cách và không gian đã dùng; không đồng nghĩa dữ liệu không chứa thông tin phân lớp.

Ví dụ **fold 1, k=26**, cụm có tỷ lệ lớn nhất của từng chữ:

| Chữ | K-Means: ID cụm / tỷ lệ | Agglomerative: ID cụm / tỷ lệ |
|---|---:|---:|
| B | 1 / 46,7% | 12 / 33,3% |
| C | 18 / 54,2% | 22 / 50,4% |
| D | 1 / 23,8% | 20 / 31,2% |
| E | 1 / 41,7% | 12 / 40,8% |
| G | 14 / 38,8% | 24 / 34,6% |
| P | 12 / 28,3% | 12 / 38,3% |
| T | 14 / 38,8% | 20 / 28,3% |

Ở lần fit này, K-Means có B/D/E cùng cụm trội, G/T cùng cụm trội; Agglomerative
có B/E/P cùng cụm trội và D/T cùng cụm trội. **Cả bảy chữ không dồn vào một cụm.**
Nhiều tỷ lệ trội vẫn dưới 50%, nên không được nói toàn bộ mẫu của các chữ đã gộp
chung. Đây là ví dụ một fold, cần đọc các bảng của bốn fold còn lại khi viết kết
luận tổng quát. ID cụm chỉ có nghĩa trong chính lần fit, không so ngang ID giữa
thuật toán hoặc fold. Chưa thể quy mọi cấu trúc quan sát được chỉ cho cách phát âm.

![Phân bố bảy chữ theo cụm K-Means, fold 1 k=26](clustering/kmeans_similar_letters.png)

*Hình 8. Tỷ lệ theo từng hàng chữ, không phải accuracy phân lớp.*
