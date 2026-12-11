# Gói nhiệm vụ Huỳnh Tâm Trí — phân lớp, đánh giá và tái lập

Phạm vi N14/ISOLET, cập nhật 2026-12-11. Đây là hướng dẫn làm và nghiệm thu;
không đánh dấu cá nhân đã hoàn thành chỉ vì có kết quả do công cụ hỗ trợ tạo.
Trí có thể thực hiện thêm toàn bộ [gói dữ liệu/EDA/gom cụm](cao-minh-luan.md).

## T1. Hiểu đường đi của mã trước khi sửa

Đọc theo thứ tự:

1. `configs/default.json`: seed 42, CV 5 phần, holdout 20%, tham số mô hình.
2. `src/isolet_n14/data.py`: tách cột `letter` khỏi X, kiểm tra số, nhãn 1..26 → A..Z.
3. `src/isolet_n14/experiments.py`: `preprocessing()`, `classifiers()`, `splitter()`,
   `classification()`, `curve()` và `clustering()`.
4. `src/isolet_n14/cli.py`: kiểm tra input, chọn lệnh, thư mục output và metadata.

Pipeline hiện có: **điền trung vị → StandardScaler → mô hình**. Bộ đang tải không
có ô khuyết nên imputer là dự phòng. Scaler học trung bình/độ lệch chuẩn trên
train của từng lần fit; không fit một scaler trên cả dataset trước CV.
Random Forest vẫn dùng cùng pipeline để thống nhất triển khai, không có nghĩa
cây quyết định bắt buộc chuẩn hóa như mô hình khoảng cách.

Đầu ra tự viết: một đoạn mô tả X/y và quy trình fit/predict; chỉ ra trong mã nơi
nhãn bị loại khỏi đặc trưng và nơi pipeline được clone cho từng fold.

- [ ] Giải thích vì sao phải tách train/validation trước khi học tiền xử lý.
- [ ] Giải thích `fit`, `transform`, `predict`, seed và stratify bằng lời mình.
- [ ] Không gán ý nghĩa âm học cụ thể cho f419/f395 nếu chưa có tài liệu chứng minh.

Liên quan Issue [N14-01](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/1).

## T2. Đọc và so sánh ba họ phân lớp

| Thuật toán | Ý tưởng cần hiểu | Tham số baseline |
|---|---|---|
| Logistic Regression | Mô hình tuyến tính đa lớp có điều chuẩn | C=1, max_iter=2000; mã quy đổi sang alpha ở phiên bản hỗ trợ |
| kNN | Dự đoán theo các mẫu huấn luyện gần nhất | 5 láng giềng |
| Random Forest | Tổ hợp các cây quyết định | 200 cây, seed 42 |

Mở:

- `results/published/classification/summary.csv`: bảng tổng hợp.
- `results/published/classification/fold_metrics.csv`: 15 dòng của 3 × 5 fold.
- `results/published/classification/resolved_model_parameters.json`: tham số thực tế.
- `results/published/classification/run.json`: cấu hình và môi trường lần chạy.

| Mô hình | Accuracy CV, % ± điểm % | Holdout, % | Fit/fold, giây ± SD |
|---|---:|---:|---:|
| Logistic Regression | 95,81 ± 0,47 | 95,83 | 0,99 ± 0,03 |
| Random Forest | 94,73 ± 0,51 | 94,23 | 19,20 ± 1,14 |
| kNN | 87,42 ± 1,33 | 86,41 | 0,49 ± 0,04 |

Lập bảng báo cáo gồm thêm Macro-F1, thời gian predict, train accuracy, tham số.
Không chọn mô hình chỉ bằng thời gian fit: kNN fit nhanh nhưng phải tra cứu
mẫu khi dự đoán; thời gian predict được lưu để so sánh riêng.

Mẫu lập luận cần tự viết: trong cấu hình đã chạy, mô hình nào có điểm cao,
dao động thấp và chi phí fit hợp lý; điều đó chưa chứng minh nó tốt nhất cho
mọi cấu hình hoặc mọi bộ âm thanh.

- [ ] Bảng có TB ± SD cho mọi mô hình, không chỉ điểm cao nhất.
- [ ] Dẫn nguồn CSV, cấu hình, seed và phạm vi full dataset.
- [ ] Giải thích Macro-F1 cho 26 lớp và đọc thêm điểm từng lớp.

Liên quan [N14-05](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/5).

## T3. Trả lời câu hỏi riêng: một lần chia và CV 5 phần

Holdout: fit trên 80%, đánh giá trên 20%. CV: chia phân tầng thành 5 phần,
mỗi lượt giữ một phần để đánh giá, fit trên bốn phần còn lại. Mỗi mẫu có một
dự đoán ngoài phần dùng fit trong OOF; năm điểm cho phép quan sát dao động.

Trong CSV, điểm là tỷ lệ 0..1. Nhân 100 để chuyển sang %. SD=0,004741 tương
ứng **0,4741 điểm phần trăm**, không phải 47,41% và không phải khoảng tin cậy 95%.

Với điểm fold s1..s5, trung bình = tổng/5; SD mẫu dùng mẫu số 5−1.
Tính chênh lệch bằng `100 * (holdout_accuracy - accuracy_mean)`:

- Logistic Regression: khoảng **+0,03 điểm phần trăm**.
- Random Forest: khoảng **−0,50 điểm phần trăm**.
- kNN: khoảng **−1,01 điểm phần trăm**.

Cần kết luận CV cho cái nhìn về biến động; không khẳng định CV luôn làm tăng
accuracy hay tự xử lý quá khớp. Các train score trung bình là 100%, 100%,
92,80% theo thứ tự Logistic/Forest/kNN; đối chiếu với validation để bàn khoảng cách.

Đọc `logistic_regression_confusion.csv`: hàng = chữ thật, cột = chữ dự đoán.
Ví dụ OOF đã chạy: N → M có 24 mẫu, M → N có 18 mẫu, cộng 42 lỗi hai chiều.
Đây là quan sát từ ma trận, chưa phải chứng minh nguyên nhân âm học.
Chọn 3–5 cặp lỗi lớn, xem precision/recall trong `*_classification_report.csv`,
đưa một ma trận dễ đọc và một bảng lỗi vào báo cáo.

- [ ] Viết khoảng 1 trang trả lời trực tiếp câu hỏi N14, kèm bảng và số fold.
- [ ] Giải thích hạn chế: nhiều lần đọc cùng người có thể ở cả train/validation.
- [ ] Không coi kết quả hiện tại là đánh giá người nói hoàn toàn mới.
- [ ] Không tối ưu trên các điểm này rồi trình bày chúng như test độc lập.

Liên quan [N14-06](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/6).

## T4. Hoàn thiện validation curve và vùng dưới khớp

Mở `results/published/curve/summary.csv` và `validation_curve.png`.
Curve dùng CV bên trong phần train 80%; chưa dùng test để chọn k.
Do khác phạm vi dữ liệu, không so thẳng điểm curve với CV toàn bộ để kết luận
mô hình đã cải thiện bao nhiêu.

Kết quả có thật: k=1 train 100%, validation khoảng 84,74%; k=15 có validation
cao nhất trong dải đã thử, khoảng 89,71%. Khoảng k=25..41 chưa cho thấy vùng
dưới khớp rõ. Đề yêu cầu chỉ ra cả dưới khớp và quá khớp nên mục này **còn việc**.

Cách khảo sát tiếp, chưa được chạy trong bộ kết quả hiện tại:

```powershell
Copy-Item configs/default.json configs/validation-wide.json
```

Sửa riêng `validation_neighbors` trong bản sao thành:

```json
[1, 3, 5, 9, 15, 25, 41, 81, 151, 301, 601, 1201]
```

Giữ các trường khác của config, rồi chạy:

```powershell
.\.venv\Scripts\python.exe -m isolet_n14 curve --config configs/validation-wide.json --out results/runs/curve-wide-01
```

Giá trị lớn làm mô hình làm trơn mạnh hơn; chỉ kết luận dưới khớp nếu cả hai
đường thấp hoặc suy giảm phù hợp bằng chứng. Không bảo đảm trước kết quả sẽ ra
đúng một hình mẫu. Nếu vẫn chưa rõ, cần giải thích giới hạn hoặc khảo sát mô hình
khác đã học với siêu tham số phù hợp, không bịa vùng dưới khớp.

- [ ] Lưu config mới, đủ điểm từng fold, TB ± SD và hai đường.
- [ ] So sánh khoảng cách train/validation và mức điểm, không chỉ chọn đỉnh.
- [ ] Đọc `completed.json` trước khi dùng; không sửa số liệu cũ bằng tay.
- [ ] Nếu đổi cấu hình cuối theo curve, cần thiết kế đánh giá độc lập phù hợp.

Liên quan [N14-07](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/7).

## T5. Kiểm tra khả năng chạy lại và GitHub

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -v
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe scripts/check_repository.py
```

12 tests đã từng pass; vẫn cần biết tests dùng fixture riêng và không chứng minh
kết quả học máy tốt. Kiểm tra source metadata, thư mục output và cách cài trên
checkout mới theo README. Không cần huấn luyện lại tất cả chỉ vì chỉnh câu chữ.

Repo đã có 12 Issues và ruleset Active; API ngày 2026-12-11 chưa có lượt chạy CI.
Vào Actions xem có yêu cầu bật workflow hay thông báo lỗi không; chưa biết nguyên
nhân thì không ghi CI đã pass. PR vào `main` cần tuân thủ ruleset hiện có.
Không chạy lại script bootstrap chỉ để cập nhật tài liệu; sửa README/Issue local
không tự thay nội dung Issue đã tạo trên GitHub.

- [ ] Xác nhận Tests offline và dependency.
- [ ] Phân biệt kết quả test cục bộ với CI Windows/Linux.
- [ ] Không push dữ liệu thô, mô hình lớn, email cá nhân hay phiếu đánh giá chéo.

Liên quan [N14-12](https://github.com/huynhtamtri2006-gif/isolet-n14/issues/12).

## T6. Ghép báo cáo và đóng gói sau khi làm cả hai gói

Đọc [dàn ý](../report-outline.md), nhận/viết phần dữ liệu và gom cụm từ gói còn lại,
thống nhất ký hiệu TB/SD, phần trăm và tên hình. Kiểm tra các câu kết luận đều có
bảng/hình hoặc nguồn đỡ phía sau. Điền người thực hiện theo công việc đã xảy ra.

Gói nộp cuối là `HocMay_BTN_Nhom17_15DHTH07.zip`, cần có:

```text
baocao.pdf                   # 15–20 trang theo đề
ma_nguon/                   # src, configs, scripts, requirements và hướng dẫn chạy
bien_ban_hop.pdf             # chỉ ghi sự kiện thực tế
phan_cong.xlsx               # kế hoạch và kết quả thực tế, không chỉ đổi đuôi CSV
```

Phiếu đánh giá chéo nộp riêng theo quy định, không nhét vào repo/ZIP chia sẻ chung.
Không đưa `.venv`, `.git`, `.tools` hoặc cache vào gói mã. Đảm bảo mã vẫn tải lại
dữ liệu được; nếu cần chạy offline khi thuyết trình, chuẩn bị dữ liệu cục bộ theo
điều kiện nguồn và hướng dẫn giảng viên. ZIP mẫu từ GitHub chưa thay thế đủ hồ sơ nộp.

- [ ] Hoàn thiện cả phân tích dữ liệu lẫn phân lớp/gom cụm, không chỉ code.
- [ ] Khai báo AI và tự giải thích được pipeline, metric và từng hình.
- [ ] Có bản PDF đọc được, bảng phân công XLSX thật, tài liệu riêng xử lý đúng.
