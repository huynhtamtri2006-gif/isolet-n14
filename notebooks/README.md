# Jupyter Notebook — học và chạy từng phần

## Notebook hiện có

[01_isolet_data_intro.ipynb](01_isolet_data_intro.ipynb) là phần làm thử L1–L2:
đọc ISOLET, xem X/y, kiểm kê 617 cột, kiểm tra khuyết/trùng, đếm lớp và vẽ một
biểu đồ cột. **8 ô mã đã được thực thi bằng kernel thật, có bảng và PNG inline**
được lưu ngay trong `.ipynb`. Đây chưa phải toàn bộ EDA/phân lớp/gom cụm của đề.

Notebook gọi lại hàm đọc/tải dữ liệu trong `src/isolet_n14/`, không sao chép
logic xử lý. Khi đã có CSV, chạy lại không tải dữ liệu hoặc huấn luyện mô hình.
Nếu thiếu CSV thì tự tải đúng bộ OpenML, cần mạng.

## Mở trên máy hiện tại

Jupyter và kernel đã được cài vào `.venv` của dự án. PowerShell, từ gốc repo:

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/01_isolet_data_intro.ipynb
```

Đợi trình duyệt mở. Chọn kernel **Python (ISOLET N14)** nếu được hỏi. Ô đầu tiên
hiển thị `Kernel dùng .venv của dự án: True` trong môi trường đã cấu hình này.

- Đọc khối Markdown để hiểu mục đích trước khi chạy mã.
- Bấm vào ô mã, nhấn **Shift + Enter** để chạy ô đó và chuyển tiếp.
- Dùng **Kernel → Restart Kernel and Run All Cells** (hoặc mục tương ứng Run All)
  để kiểm tra từ trạng thái mới. Chạy từ trên xuống, không bắt đầu ở ô giữa.
- Bảng và biểu đồ hiện dưới ô mã; nhấn **Ctrl + S** để lưu output mới.
- Giữ PowerShell chạy trong lúc dùng notebook. Khi xong có thể Ctrl+C và xác
  nhận dừng server. Không gửi đường dẫn đăng nhập Jupyter có token cho người khác.

Có thể mở file bằng VS Code với tiện ích Python/Jupyter, chọn Python thuộc
`.venv` hoặc kernel **Python (ISOLET N14)**. Không cần chạy đồng thời hai giao diện.

## Cài lại trên checkout/máy khác

Từ gốc repository, tạo `.venv` theo README nếu chưa có, rồi:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-notebook.txt
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe -m ipykernel install --sys-prefix --name isolet-n14 --display-name "Python (ISOLET N14)"
.\.venv\Scripts\python.exe -m notebook notebooks/01_isolet_data_intro.ipynb
```

Kernel được đăng ký trong **chính môi trường .venv**, không dùng `--user` hoặc
đổi kernel toàn máy. `kernel.json` chứa đường dẫn Python của máy đó và nằm trong
`.venv` bị Git bỏ qua; notebook chỉ lưu tên kernel và không gắn cứng ổ đĩa.
Trên Linux/macOS dùng `.venv/bin/python` thay cho đường dẫn Windows.

Notebook cần nằm trong checkout của repository để tìm configs/src. File đơn lẻ
chuyển sang Colab chưa đủ mã dùng chung; cần clone repo và cài môi trường trước.

## Tự nghiệm thu phần làm thử

- [ ] Chạy đủ 8 ô mã từ kernel mới mà không có lỗi.
- [ ] Đọc được X=(7797,617), 26 lớp và 618 cột CSV nếu tính cả nhãn.
- [ ] Phân biệt ba mẫu thiếu so với kế hoạch với số ô khuyết bằng 0.
- [ ] Đọc bảng F=298, M=299, các lớp khác=300 và nhận xét biểu đồ cột.
- [ ] Viết bằng lời mình mô tả nguồn, một dòng/cột/nhãn và mức cân bằng lớp.

## Khi đưa notebook lên GitHub

Giữ output của lần chạy thật đã kiểm tra. Không đưa lỗi chứa đường dẫn cá nhân,
token, thông tin liên hệ hoặc toàn bộ dataset vào notebook. `.ipynb_checkpoints`
đã bị Git bỏ qua. Notebook mẫu chỉ có ít dòng minh họa số công khai và bảng tổng hợp.
Các notebook sau nên gọi lại mã dùng chung, chạy từ đầu và review output trước PR.

Tham khảo cách [thực thi và lưu output bằng nbclient](https://nbclient.readthedocs.io/en/latest/client.html).

## Bài tiếp theo: EDA

[02_isolet_eda.ipynb](02_isolet_eda.ipynb) chạy độc lập với kernel **Python (ISOLET N14)**.
Notebook giải thích lựa chọn đặc trưng theo cùng quy tắc của `audit.py`, rồi vẽ histogram,
boxplot, violin plot, scatter plot và heatmap. Có thêm scatter riêng bảy chữ N14 để dễ quan sát;
hai hình scatter vẫn chỉ tính là một loại biểu đồ. Kết hợp biểu đồ cột trong notebook 01,
có sáu loại biểu đồ cho phần A. Vẫn cần viết nhận xét và trình bày nguồn trong báo cáo.

Nếu Jupyter đã mở, chọn **File → Open**, mở `02_isolet_eda.ipynb` trong thư mục `notebooks`.
Nếu chưa mở server, chạy từ gốc dự án:

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/02_isolet_eda.ipynb
```

Chạy từ trên xuống bằng **Shift + Enter** hoặc **Kernel → Restart Kernel and Run All Cells**,
rồi **Ctrl + S**. Notebook lưu output thực thi gồm bảng và sáu hình inline; không ghi đè CSV,
không xóa mẫu, không thay đổi thuật toán phân lớp/gom cụm. Bảng ANOVA chỉ dùng train;
lọc tương quan và các hình dùng toàn bộ dữ liệu để khám phá, không phải đánh giá trên holdout độc lập.

## Phân lớp đầu tiên: Logistic Regression

[03_isolet_classification.ipynb](03_isolet_classification.ipynb) chạy độc lập và dùng lại
pipeline của dự án: điền khuyết trung vị → StandardScaler → Logistic Regression.
Notebook tách 80% train / 20% holdout trước, chạy 5-fold CV chỉ trên train, rồi fit lại
trên train để đánh giá holdout một lần. Có bảng từng fold, trung bình ± SD mẫu,
classification report, confusion matrix của holdout và bảng cặp nhầm nhiều nhất.

Mở từ **File → Open** trên server Jupyter đang chạy, chọn kernel **Python (ISOLET N14)**
và chạy từ trên xuống. Nếu chưa mở Jupyter, chạy từ gốc repo:

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/03_isolet_classification.ipynb
```

Notebook này dùng đủ 617 đặc trưng và tham số cố định, chưa so sánh ba họ thuật toán.
CV ở đây khác CLI `classify` (CV trên toàn bộ dữ liệu), vì vậy không trộn hai bảng
kết quả thành cùng một thí nghiệm. Holdout đã xuất hiện trong EDA; cách chia theo
lần đọc chưa đánh giá tổng quát hóa sang người nói mới. Notebook không ghi đè CSV
hoặc kết quả baseline đã công bố. Output và thời gian được tính lại khi chạy các ô mã.

## So sánh ba mô hình

[04_isolet_model_comparison.ipynb](04_isolet_model_comparison.ipynb) so sánh Logistic
Regression, kNN và Random Forest trên cùng năm fold của 80% train, rồi báo cáo
holdout cho các cấu hình cố định. Có output thực tế, bảng thời gian, hình so sánh,
confusion matrix và lời giải viết trực tiếp trong ô Markdown cuối, dựa trên output đã lưu.

Mở bằng **File → Open** trong Jupyter, hoặc từ gốc repo:

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/04_isolet_model_comparison.ipynb
```

`notebooks/` là thư mục notebook làm việc. Thư mục `file jupyter/` dành cho các bản
người học lưu sau khi xem/chạy, không phải nơi tạo notebook mới. Khi chạy lại, đối chiếu
và cập nhật số liệu trong lời giải Markdown nếu cần, rồi Ctrl+S. Random Forest có thể
mất vài phút. Bước sau là validation curve.

## Validation curve của kNN

[05_isolet_validation_curve.ipynb](05_isolet_validation_curve.ipynb) khảo sát 13 giá trị
k từ 1 đến 2401, qua năm fold trên 80% train. Dải mở rộng được ghi rõ trong notebook,
không sửa cấu hình baseline. Pipeline được fit lại riêng cho từng k và fold;
không tính điểm hoặc dự đoán holdout trong bài này.

Có bảng 65 lượt fit, mean ± SD mẫu, đồ thị train/validation cho dải cơ sở và toàn bộ
dải k, cùng lời giải ở ô Markdown cuối dựa trên output đã lưu. Khi chạy lại, đối chiếu
và cập nhật số liệu trong lời giải nếu cần.
Chọn k theo validation trung bình cao nhất; điểm tối đa là điểm lựa chọn tham số,
không phải kết quả kiểm thử độc lập. Chạy đầy đủ có thể mất vài phút.

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/05_isolet_validation_curve.ipynb
```

Mở từ **File → Open** nếu Jupyter đã chạy, chọn **Python (ISOLET N14)**, chạy từ trên
xuống và Ctrl+S. Bước tiếp theo là gom cụm, khảo sát số cụm và đối chiếu bảy chữ N14.

## Gom cụm đầu tiên: KMeans và Agglomerative

[06_isolet_clustering_intro.ipynb](06_isolet_clustering_intro.ipynb) chạy hai thuật toán
với k=26 trên cùng 80% train, giữ đủ 617 đặc trưng và chuẩn hóa chỉ trên tập fit.
Nhãn không truyền vào fit_predict; chỉ dùng phân tầng khi lấy train và đối chiếu sau fit.
Notebook có chỉ số nội bộ, ARI/NMI, thời gian, bảng cụm trội, heatmap phân bố bảy chữ
N14 và tỷ lệ cặp mẫu cùng cụm. Lời giải là cell Markdown, không dùng code tạo câu trả lời.

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/06_isolet_clustering_intro.ipynb
```

Đây là bài làm quen trên một tập fit cố định, chưa phải khảo sát k tối ưu hoặc mean ± SD
qua năm lần chia. Các chỉ số tính trên chính tập đã gom cụm; không phải Accuracy trên
holdout. Silhouette dùng mẫu tối đa 1.500, Davies–Bouldin dùng toàn bộ tập fit.
Thời gian và bộ nhớ của Agglomerative có thể đáng kể. Mở bằng File → Open nếu server
đang chạy, chọn Python (ISOLET N14), chạy từ trên xuống và lưu. Khi chạy lại, đối chiếu
số liệu với phần lời giải Markdown đã lưu. Bước sau là khảo sát số cụm trên nhiều lần chia.

## Khảo sát gom cụm trên năm tập con

[07_isolet_clustering_study.ipynb](07_isolet_clustering_study.ipynb) dùng lại hàm
gom cụm của dự án: hai thuật toán × k=10,15,20,26,30 × năm tập con 4/5, tổng 50 fit.
Trong mỗi tập con, tiền xử lý được fit mới; nhãn chỉ dùng phân tầng và đối chiếu sau fit.
Notebook có mean ± SD mẫu, biểu đồ chỉ số/thời gian theo k, đối chiếu 21 cặp chữ N14
ở k=26 qua năm lần, cùng lời giải bằng cell Markdown.

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/07_isolet_clustering_study.ipynb
```

Các chỉ số đo trên chính các tập con đã fit, không phải CV dự đoán phần bỏ ra.
SD mô tả biến động qua các tập con chồng lấn; chưa đo độ ổn định gán cụm của cùng
một tập mẫu. Chọn k ứng viên bằng silhouette trung bình, đối chiếu DB và thời gian;
không dùng ARI/NMI để chọn k. Mặc định có thể dùng lại lần chạy hoàn tất nếu cấu hình,
hash dữ liệu và phiên bản khớp; output ghi rõ việc đọc lại thay vì fit mới.
Đặt `reuse_completed_run=False` để fit lại trong thư mục mới ở `results/runs/`,
có run.json và completed.json. Thư mục này không commit; output gọn nằm trong notebook.
Máy clone mới chưa có kết quả sẽ chạy đủ 50 fit, mất vài phút và cần RAM cho Ward.
Không ghi đè kết quả cũ.

Trước khi đưa bảy notebook lên GitHub, xem [hướng dẫn push và tạo PR](../docs/upload-notebooks.md).
