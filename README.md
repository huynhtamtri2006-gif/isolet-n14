# ISOLET N14 · Nhận dạng tên 26 chữ cái đọc thành tiếng

![Python](https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-classification%20%26%20clustering-F7931E?logo=scikitlearn&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green)
![Group](https://img.shields.io/badge/15DHTH07-Nh%C3%B3m%2017%20%C2%B7%20N14-2563EB)

Đề tài môn **Các kỹ thuật phân lớp và gom cụm**, lớp **15DHTH07**, học kỳ 1,
năm học 2026–2027. Dự án dùng ISOLET để dự đoán chữ cái tiếng Anh từ đặc trưng
âm học và khảo sát cấu trúc cụm của các chữ có tên đọc gần giống nhau.

> Repository được khởi tạo từ đề bài PDF; trước đó chưa có mã nguồn, mô hình hay
> web demo. Mã hiện tại là nền tảng thí nghiệm mới. Xem [kiểm chứng thực tế](docs/verification.md)
> và [kết quả đã công bố](results/published/README.md); không coi mã có sẵn là nghiên cứu đã hoàn tất.

## Mục tiêu

- Kiểm kê và trực quan hóa **7.797 mẫu × 617 đặc trưng**, **26 lớp** theo đề.
- So sánh **Logistic Regression, kNN, Random Forest** trên cùng các fold.
- Trả lời câu hỏi N14: **một lần chia 80/20 khác CV phân tầng 5 phần thế nào,
  và độ lệch chuẩn giữa các phần bao nhiêu?**
- So sánh **K-Means và Agglomerative Clustering**; kiểm tra B, C, D, E, G, P, T
  có tập trung vào cùng các cụm hay không.
- Lưu cấu hình, seed, phiên bản thư viện, mã băm dữ liệu và số liệu từng fold để tái lập.

Đầu vào là bảng đặc trưng được trích xuất sẵn; mỗi dòng là một lần đọc, nhãn là
một chữ A–Z. Mã chuyển nhãn ISOLET 1–26 thành A–Z sau khi kiểm tra hợp lệ.
Theo [UCI ISOLET](https://archive.ics.uci.edu/dataset/54/isolet), 150 người đọc mỗi
chữ hai lần; bộ công bố thiếu ba mẫu so với 7.800 lần dự kiến. Điều này không đồng
nghĩa có ba ô khuyết. Chi tiết: [phân tích đề và ma trận yêu cầu](docs/assignment.md).

## Công nghệ

| Thành phần | Công cụ |
|---|---|
| Ngôn ngữ và giao diện | Python, CLI `isolet` |
| Dữ liệu | OpenML qua `fetch_openml`, pandas, NumPy |
| Mô hình và đánh giá | scikit-learn, joblib, threadpoolctl |
| Biểu đồ | Matplotlib, seaborn, backend Agg không cần màn hình |
| Kiểm thử và CI | unittest, GitHub Actions trên Windows/Linux (cấu hình sẵn; chỉ xác nhận sau push) |
| Quản lý | Git, GitHub Issues, Milestones, Projects v2 qua script bootstrap |

## Cấu trúc

```text
isolet-n14/
├── .github/                 # CI, Issue form và PR template
├── configs/default.json     # Seed, mô hình, CV, số cụm và số luồng
├── src/isolet_n14/
│   ├── data.py              # Tải, kiểm tra dữ liệu và ánh xạ nhãn
│   ├── audit.py             # Kiểm kê, tương quan và 7 loại biểu đồ
│   ├── experiments.py       # Phân lớp, validation curve, gom cụm
│   ├── common.py            # Provenance, JSON, SHA-256
│   └── cli.py               # Điểm chạy dùng chung
├── data/{raw,processed}/    # Dữ liệu cục bộ; Git bỏ qua nội dung
├── models/                  # Mô hình tương lai; hiện chưa phát hành mô hình
├── notebooks/               # Notebook học từng bước, có output thật và kernel Python
├── web/                     # Trạng thái web demo; chưa triển khai
├── results/
│   ├── runs/                # Lần chạy cục bộ, không ghi đè, không commit
│   └── published/           # Chỉ số/ảnh đã chạy thật và được chọn công bố
├── scripts/                 # Kiểm tra repo và bootstrap GitHub
├── tests/                   # Kiểm thử offline với fixture nhân tạo riêng
├── docs/                    # Yêu cầu, phương pháp, nhóm, tiến độ, nguồn
├── requirements.txt         # Khoảng phiên bản hỗ trợ
├── requirements-lock.txt    # Phiên bản của môi trường đã kiểm tra
├── pyproject.toml           # Đóng gói và entry point
├── CONTRIBUTING.md
├── CHANGELOG.md
└── LICENSE
```

Đề PDF gốc giữ nguyên trên máy và bị Git bỏ qua vì chứa danh sách lớp. Không cần
PDF để chạy chương trình. Không có secrets hoặc biến môi trường bắt buộc nên chưa
cần `.env.example`; cấu hình không bí mật dùng `configs/default.json`.

## Quy trình

```mermaid
flowchart TD
    A[OpenML isolet v1] --> B[CSV cục bộ và metadata nguồn]
    B --> C[Kiểm kê và EDA: 7 loại biểu đồ]
    B --> D[Phân lớp: cùng các fold và cấu hình cố định]
    D --> E[Pipeline trong mỗi lần fit: median → scaler → model]
    E --> F[Holdout 80/20 và CV 5 fold: điểm, SD, thời gian]
    B --> G[Gom cụm: fit không dùng nhãn chữ]
    G --> H[Chỉ số nội tại và đối chiếu nhãn sau fit]
    C --> I[Báo cáo và trả lời hai câu hỏi N14]
    F --> I
    H --> I
```

## Cài đặt

Yêu cầu Git, Python 3.11–3.14; cần mạng lần đầu cài thư viện và tải ISOLET.
Windows PowerShell, chạy từ thư mục repository:

```powershell
git clone https://github.com/huynhtamtri2006-gif/isolet-n14.git
cd isolet-n14
python -m venv .venv
.venv/Scripts/python.exe -m pip install -r requirements.txt
.venv/Scripts/python.exe -m pip install -e .
```

Repository tại URL trên đã được tạo và push thành công.
Nếu đã có thư mục cục bộ thì bỏ hai dòng đầu. Có thể dùng `requirements-lock.txt`
để tái lập đúng phiên bản đã kiểm tra trên Python 3.14/Windows; các Python khác
dùng `requirements.txt` để bộ giải phụ thuộc chọn phiên bản tương thích.

Linux/macOS dùng `.venv/bin/python` thay `.venv/Scripts/python.exe`.
Hoặc kích hoạt venv rồi dùng `python -m isolet_n14 ...` cho mọi hệ điều hành.
Không có đường dẫn ổ đĩa cố định trong mã.

## Chạy dữ liệu và thí nghiệm

```powershell
# Tải đúng bộ đề giao; không tải lại nếu đã có isolet.csv
.venv/Scripts/python.exe -m isolet_n14 download

# Toàn bộ dữ liệu: kiểm kê, tương quan, 7 loại biểu đồ
.venv/Scripts/python.exe -m isolet_n14 audit --out results/runs/audit-01

# Ba mô hình: CV 5 fold + chia một lần 80/20
.venv/Scripts/python.exe -m isolet_n14 classify --out results/runs/classify-01

# Đường cong kNN, train/validation và SD
.venv/Scripts/python.exe -m isolet_n14 curve --out results/runs/curve-01

# Hai thuật toán, 5 số cụm, 5 lần fit trên tập 4/5; có thể tốn thời gian/RAM
.venv/Scripts/python.exe -m isolet_n14 cluster --out results/runs/cluster-01
```

Mỗi thư mục đầu ra phải mới hoặc rỗng để tránh mất kết quả. `run.json` ghi nguồn
gốc; `completed.json` chỉ xuất hiện khi lệnh hoàn tất. Thư mục có run.json nhưng
chưa có completed.json là lần chạy dở, không dùng để kết luận.

Kiểm tra nhanh thực thi bằng dữ liệu thật lấy 20 mẫu mỗi lớp:

```powershell
.venv/Scripts/python.exe -m isolet_n14 classify --smoke --out results/runs/smoke-classify-01
.venv/Scripts/python.exe -m isolet_n14 cluster --smoke --out results/runs/smoke-cluster-01
```

**Smoke không phải kết quả cuối.** Nó giảm số cây và số cấu hình cụm; metadata
ghi rõ phạm vi. Không có dữ liệu được tạo giả để đưa vào bảng đánh giá.

### Web demo

Hiện **chưa có web demo**, API hoặc mô hình suy luận đã lưu nên chưa có lệnh chạy
web. [Phạm vi demo tương lai](web/README.md) là nhập 617 đặc trưng đúng schema.
Nhận âm thanh WAV cần thiết kế bộ trích xuất tương ứng trước; CLI hiện không nhận WAV.

### Bảy Jupyter Notebook thực hành

Các notebook trong `notebooks/` có output từ lần chạy thực tế và lời giải bằng
cell Markdown. Mỗi file chạy độc lập từ đầu trong checkout đã cài môi trường.

| Notebook | Nội dung |
|---|---|
| [01 — Kiểm kê](notebooks/01_isolet_data_intro.ipynb) | X/y, kiểu dữ liệu, khuyết/trùng, số mẫu và biểu đồ cột |
| [02 — EDA](notebooks/02_isolet_eda.ipynb) | Histogram, boxplot, violin, scatter, heatmap; lý do chọn đặc trưng |
| [03 — Phân lớp đầu tiên](notebooks/03_isolet_classification.ipynb) | Pipeline Logistic Regression, CV train-only và holdout |
| [04 — So sánh ba mô hình](notebooks/04_isolet_model_comparison.ipynb) | Logistic Regression/kNN/Random Forest, điểm, thời gian, lỗi |
| [05 — Validation curve](notebooks/05_isolet_validation_curve.ipynb) | 13 giá trị k của kNN, dấu hiệu overfit/underfit, giữ holdout ngoài khảo sát |
| [06 — Gom cụm đầu tiên](notebooks/06_isolet_clustering_intro.ipynb) | Hai thuật toán tại k=26 trên một tập train, đối chiếu bảy chữ |
| [07 — Khảo sát gom cụm](notebooks/07_isolet_clustering_study.ipynb) | Hai thuật toán × năm số cụm × năm tập con; mean ± SD và câu hỏi N14 |

Trên máy đã cấu hình Jupyter/kernel của dự án:

```powershell
.\.venv\Scripts\python.exe -m notebook notebooks/01_isolet_data_intro.ipynb
```

Chọn **Python (ISOLET N14)**. Cài lại kernel hoặc chạy trên máy khác theo
[hướng dẫn notebook](notebooks/README.md), dùng `requirements-notebook.txt`.

Notebook 03–05 CV trên 80% train sau khi tách holdout, khác bảng baseline CLI bên
dưới (CV trên toàn dữ liệu). Notebook 07 báo cáo chỉ số nội bộ trên các tập 4/5 đã
fit, không phải CV dự đoán holdout. Lời giải Markdown phản ánh output đã lưu;
đối chiếu và cập nhật số liệu nếu chạy lại. `file jupyter/` là bản sao cá nhân,
không đưa lên GitHub. [Hướng dẫn tạo PR cho bảy notebook](docs/upload-notebooks.md).

## Kết quả và hình ảnh thực tế

Xem [bảng kết quả cùng phạm vi và lệnh tái lập](results/published/README.md).
Chỉ công bố khi đã có tệp kết quả thật và đánh dấu hoàn tất. Bảng phân lớp phải
gồm Accuracy/Macro-F1 trung bình ± SD, điểm holdout và thời gian.

Baseline đã chạy trên toàn bộ 7.797 mẫu, 617 đặc trưng, seed 42; SD dưới đây tính
qua 5 fold. Dấu ± ở cột Accuracy biểu diễn **điểm phần trăm**.

| Mô hình | Accuracy CV | Macro-F1 CV | Accuracy holdout 80/20 | Fit mỗi fold (giây) |
|---|---:|---:|---:|---:|
| Logistic Regression | 95,81% ± 0,47 | 0,9581 ± 0,0048 | 95,83% | 0,99 ± 0,03 |
| Random Forest | 94,73% ± 0,51 | 0,9472 ± 0,0051 | 94,23% | 19,20 ± 1,14 |
| kNN (k=5) | 87,42% ± 1,33 | 0,8738 ± 0,0137 | 86,41% | 0,49 ± 0,04 |

Đây là baseline, chưa tối ưu siêu tham số. Thời gian phụ thuộc máy chạy. Bảng đầy
đủ và từng fold nằm trong [classification](results/published/classification/summary.csv).

![Phân bố lớp ISOLET từ lần chạy thật](results/published/audit/figures/01_class_counts.png)

*Hình 1. Mỗi lớp có 298–300 mẫu; lớp khá cân bằng.*

![Scatter hai đặc trưng ISOLET từ lần chạy thật](results/published/audit/figures/05_scatter.png)

*Hình 2. f419 và f395 được chọn bằng ANOVA trên phần train và tiêu chí tương quan.
Nhiều lớp chồng lấn trong hai chiều; hình này không thay thế đánh giá mô hình 617 chiều.*

![Đường cong kiểm chứng kNN từ lần chạy thật](results/published/curve/validation_curve.png)

*Hình 3. Đường train/validation và SD khi đổi k, chỉ trên phần train của holdout.
Đây là khảo sát tham số, chưa dùng để thay đổi cấu hình baseline.*

Gom cụm đã chạy đủ **50 lần fit**: hai thuật toán, năm số cụm, năm tập 4/5.
Ở k=26, ARI trung bình ± SD là **0,4580 ± 0,0293** với K-Means và
**0,4856 ± 0,0219** với Agglomerative. Đây là đối chiếu sau gom cụm; phạm vi đo,
chỉ số nội tại và phân tích B/C/D/E/G/P/T có trong [kết quả gom cụm](results/published/README.md#gom-cụm).

### Diễn giải đánh giá

- Phân lớp: tham số baseline cố định, 5 fold phân tầng; SD mẫu (`ddof=1`). Pipeline
  chỉ học trên phần train. Holdout và CV là hai mô tả của cùng cấu hình, chưa phải
  đánh giá độc lập sau tối ưu tham số.
- Gom cụm: K-Means và Agglomerative fit không có nhãn. Vì Agglomerative không có
  predict cho mẫu mới, điểm hiện tại đo trên từng tập 4/5 sau refit; đây là độ biến
  động nội tại, **không phải held-out predictive CV**. Cách hiểu yêu cầu cần xác nhận
  với giảng viên. Silhouette lấy tối đa 1.500 mẫu cố định seed; ARI/NMI đối chiếu sau fit.
- Không ép 26 cụm là tối ưu; so nội tại và thời gian theo số cụm. ID cụm không phải chữ cái.
- Không có speaker ID được xác minh; chưa đo được khả năng tổng quát tới người nói hoàn toàn mới.

## Kiểm thử và bảo mật

```powershell
.venv/Scripts/python.exe -m unittest discover -s tests -v
.venv/Scripts/python.exe -m compileall -q src scripts tests
.venv/Scripts/python.exe scripts/check_repository.py
```

Tests chạy offline với fixture riêng để kiểm tra ánh xạ nhãn, input lỗi, tiền xử
lý chỉ fit train và đầu ra CV. Fixture không được dùng làm kết quả nghiên cứu.
CI không tải ISOLET hoặc chạy lại thí nghiệm nặng ở mỗi PR.

Không commit dataset, mô hình nhị phân, môi trường, token hoặc hồ sơ đánh giá chéo.
Git scanner là heuristic và cần review diff thủ công. Xem [chính sách dữ liệu](docs/data-policy.md).

## Thành viên và công việc

| Thành viên | Vai trò | GitHub | Phần việc đề xuất, chưa phải xác nhận hoàn tất |
|---|---|---|---|
| Huỳnh Tâm Trí | Chủ repository | [huynhtamtri2006-gif](https://github.com/huynhtamtri2006-gif) | Mã nguồn, phân lớp/CV, CI, GitHub và tái lập |
| Cao Minh Luân | Nhóm trưởng theo đề | Bổ sung sau | Dữ liệu/EDA, phân tích gom cụm, tổng hợp báo cáo/hồ sơ nhóm |

Danh sách hai người do chủ repo xác nhận; PDF ban đầu ghi ba người. [Chi tiết nhóm](docs/team.md).

**Hướng dẫn nhiệm vụ:** [Lộ trình làm đủ cả hai phần](docs/tasks/README.md) ·
[Gói Huỳnh Tâm Trí](docs/tasks/huynh-tam-tri.md) ·
[Gói trước đây đề xuất cho Cao Minh Luân](docs/tasks/cao-minh-luan.md) ·
[Dàn ý báo cáo](docs/report-outline.md).
Các file là hướng dẫn công việc; đóng góp được ghi theo người thực hiện thật.
Kế hoạch có **12 Issues, 5 Milestones**, trạng thái **To Do → In Progress → Review → Done**.
Chưa có hạn nộp được xác nhận. Không có biên bản họp hoặc đánh giá đóng góp giả.

Quy tắc nhánh, commit và PR: [CONTRIBUTING](CONTRIBUTING.md).
Tạo repository và bảng tiến độ: [hướng dẫn GitHub](docs/github-setup.md).
Script mặc định chỉ xem kế hoạch; cần `--execute` mới ghi lên GitHub.

## Hạn chế và hướng phát triển

- Cần nhóm diễn giải từng hình, bảng, ma trận nhầm lẫn và câu hỏi nghiên cứu bằng lời mình.
- Chưa có báo cáo PDF 15–20 trang, hồ sơ họp, phân công XLSX và phiếu đánh giá chéo thực tế.
- Các baseline chưa tối ưu; nếu tối ưu cần nested CV/tập test độc lập.
- Gom cụm nhiều chiều tốn tài nguyên, cấu trúc tự nhiên có thể không trùng chữ cái.
- Chưa có mô hình triển khai hay demo web; chưa có đánh giá tách biệt người nói.
- Có thể bổ sung notebook mỏng gọi lại mã chung, thử SVM và demo bảng đặc trưng.
  Giảm chiều chỉ là mở rộng, không thay thế yêu cầu bắt buộc của đề.

## Tài liệu và giấy phép

[Nguồn chuyên ngành và ý đã vận dụng](docs/references.md) ·
[Khai báo hỗ trợ AI](docs/ai-usage.md) · [Changelog](CHANGELOG.md).

[MIT](LICENSE) áp dụng mã nguồn do nhóm viết theo chấp thuận của chủ repo;
ISOLET và đề bài giữ điều kiện quyền riêng của nguồn, không được cấp lại bằng MIT.
