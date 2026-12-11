# Changelog

Chỉ ghi thay đổi có thật; ngày dùng theo Asia/Bangkok.

## Chưa phát hành — 2026-12-11

- Bổ sung bộ notebook 01–07: EDA, phân lớp train-only CV, so sánh ba mô hình,
  validation curve mở rộng, gom cụm ban đầu và khảo sát số cụm trên năm tập con.
- Lưu output thực thi và lời giải bằng cell Markdown; không trộn giao thức CV
  của notebook với baseline CLI. Thư mục bản sao `file jupyter/` được Git bỏ qua.
- Cập nhật README và hướng dẫn push/PR các notebook, giữ nguyên tham số baseline.

- Thêm notebook làm thử L1–L2 có 8 ô mã được thực thi thật, output bảng và biểu đồ inline.
- Thêm requirements Jupyter tùy chọn, kernel `.venv` tên `Python (ISOLET N14)` và hướng dẫn chạy lại.

- Đối chiếu lại PDF N14, mã và artifact đã có; tạo hai file nhiệm vụ riêng cùng lộ trình làm đủ hai gói.
- Thêm dàn ý báo cáo 15–20 trang, checklist nghiệm thu và liên kết từ README/phân công chung.
- Làm rõ việc còn thiếu: vùng dưới khớp trên validation curve, cách đánh giá gom cụm và hồ sơ cuối.
- Tổng hợp lại số liệu đã có qua năm lượt gom cụm; không huấn luyện lại hoặc thay số liệu baseline.
- Cập nhật trạng thái GitHub đã kiểm tra và phân biệt kế hoạch phân công với đóng góp thực tế.

## 0.1.0 — 2026-12-10

- Khởi tạo từ thư mục chỉ có đề bài PDF; không có mã nguồn hay mô hình cũ để chuyển đổi.
- Thêm CLI tải ISOLET, kiểm kê, EDA, ba baseline phân lớp, validation curve và hai thuật toán gom cụm.
- Thêm cấu hình, provenance, kiểm thử offline và workflow CI Windows/Linux.
- Thêm tài liệu phân tích đề, quy tắc đóng góp, kế hoạch 12 Issues/5 Milestones và script GitHub.
- Áp dụng MIT cho mã nguồn theo chấp thuận của chủ repository.
- Loại đề gốc có danh sách lớp, môi trường, dữ liệu thô, mô hình và tài liệu riêng tư khỏi Git.
- Chạy thật EDA, ba mô hình trên toàn bộ ISOLET và đường cong kNN; công bố artifact và provenance.
- Hoàn tất 50 lần fit gom cụm (hai thuật toán, năm số cụm, năm tập 4/5), công bố chỉ số và bảng chữ–cụm.
- Kiểm tra bản clone cục bộ khác thư mục: 12/12 tests và audit toàn bộ dữ liệu thành công.
- Cập nhật workflow theo actions/checkout và actions/setup-python v7; CI trực tuyến chờ sau push.

Trạng thái kiểm chứng thực tế được cập nhật trong `docs/verification.md` và
`results/published/README.md`; không coi tính năng có mã là đã hoàn thành nghiên cứu.
