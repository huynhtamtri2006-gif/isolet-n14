# Tài liệu và cách vận dụng

| Nguồn | Ý dùng trong dự án | Vị trí áp dụng |
|---|---|---|
| [UCI ISOLET](https://archive.ics.uci.edu/dataset/54/isolet) | Nguồn dữ liệu, lần đọc, cấu trúc người nói và số đặc trưng | Mô tả dữ liệu, giới hạn đánh giá |
| [scikit-learn: Cross-validation](https://scikit-learn.org/stable/modules/cross_validation.html) | Phân tầng, chia fold và giới hạn giả thiết độc lập | `experiments.py`, so sánh CV/holdout |
| [scikit-learn: Common pitfalls](https://scikit-learn.org/stable/common_pitfalls.html) | Pipeline và tránh rò rỉ từ tiền xử lý | Pipeline mỗi lần fit |
| [scikit-learn: Clustering](https://scikit-learn.org/stable/modules/clustering.html) | K-Means, phân cấp, chỉ số nội tại/ngoại tại, transductive | Thí nghiệm gom cụm |
| [scikit-learn: Validation curves](https://scikit-learn.org/stable/modules/learning_curve.html) | Đọc đường train/validation khi đổi siêu tham số | Đường cong kNN |
| [GitHub CLI](https://cli.github.com/manual/) | Lệnh tạo repository, Issues, Projects | Script publish và hướng dẫn |
| [GitHub Projects API](https://docs.github.com/en/issues/planning-and-tracking-with-projects/automating-your-project/using-the-api-to-manage-projects) | Trường trạng thái và item trong Projects v2 | Bootstrap Project |
| [actions/checkout](https://github.com/actions/checkout), [actions/setup-python](https://github.com/actions/setup-python) | Phiên bản major v7 theo hướng dẫn chính thức tại lúc kiểm tra | Workflow CI (chưa chạy trên GitHub) |
| [GitHub: Large files](https://docs.github.com/en/repositories/working-with-files/managing-large-files/about-large-files-on-github) | Giới hạn file và lựa chọn LFS/lưu ngoài | Chính sách dữ liệu |

Nguồn tiếng Anh đáp ứng yêu cầu có ít nhất một tài liệu tiếng Anh. Báo cáo cuối
phải trích dẫn đúng đoạn thực sự sử dụng và ghi ngày truy cập; danh sách này chưa
thay thế phần tổng hợp bằng lời của nhóm.
