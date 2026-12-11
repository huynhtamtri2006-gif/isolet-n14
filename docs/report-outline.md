# Dàn ý và checklist báo cáo N14

Cập nhật 2026-12-11. Đây là kế hoạch viết, **chưa phải báo cáo PDF hoàn chỉnh**.
Đối chiếu [đề](assignment.md) và [hai gói nhiệm vụ](tasks/README.md).

## 1. Bố cục gợi ý

Đề yêu cầu 15–20 trang theo năm phần A–E. D là chất lượng hình thức áp dụng
xuyên suốt, không cần kéo dài một chương chỉ để mô tả cách đánh số. Phân bổ
dưới đây khoảng 19 trang; xác nhận cách tính bìa/mục lục/phụ lục với giảng viên.

| Mục | Trang gợi ý | Nội dung và bằng chứng |
|---|---:|---|
| Giới thiệu | 1 | N14, hai bài toán và hai câu hỏi nghiên cứu, phạm vi không nhận WAV |
| A. Thu thập và EDA | 5 | Nguồn, dòng/cột/nhãn, inventory tóm tắt, tỷ lệ lớp, ≥6 loại hình, scatter có tiêu chí |
| B. Tiền xử lý và tương quan | 2 | Khuyết/ngoại lai/mã hóa/scaling; số bản ghi tác động; r>0,9 và lý do quyết định |
| B. Phân lớp và CV | 3 | Ba họ, tham số, cách chia, điểm từng fold/TB±SD, holdout, runtime, confusion |
| B. Validation curve | 1 | Hai đường và SD, vùng quá khớp/dưới khớp theo khảo sát thật |
| B. Gom cụm | 3 | Hai nguyên lý, k, nội tại, phạm vi refit 4/5, bảng chữ–cụm qua 5 lượt |
| C. Tự học chuyên ngành | 1 | ≥3 tài liệu, ≥1 tiếng Anh, ý lấy và chỗ áp dụng |
| E. Tổ chức thực hiện | 1 | Cách làm/đóng góp có thật, dẫn hồ sơ nộp riêng; không suy đóng góp từ tên nhóm |
| Kết luận và hạn chế | 1 | Trả lời gọn hai câu hỏi, giới hạn người nói, chưa tối ưu, hướng phát triển |
| Tài liệu tham khảo | 1 | Đúng nguồn đã trích trong nội dung |

## 2. Những bảng và hình nên có

1. Bảng tóm tắt dataset và bảng mẫu của inventory; bảng đầy đủ 617 cột để file kèm.
2. Bảy loại EDA hiện có, mỗi hình 3–5 câu diễn giải; có thể ghép hình hợp lý để đủ trang.
3. Bảng quyết định tiền xử lý và ví dụ các cặp tương quan >0,9.
4. Bảng Accuracy/Macro-F1 TB ± SD, điểm train, holdout và thời gian của ba mô hình.
5. Ma trận nhầm lẫn OOF và bảng một vài cặp lỗi lớn.
6. Đường cong train/validation theo k, có SD và lý giải vùng khớp.
7. Bảng gom cụm theo k, nội tại TB ± SD, ARI/NMI hậu kiểm, runtime.
8. Heatmap chữ–cụm và nhận xét đủ năm lần fit cho B/C/D/E/G/P/T.
9. Bảng ý từ tài liệu đã vận dụng và bảng đóng góp thực tế.

Mỗi bảng/hình có số hiệu riêng, chú thích và được nhắc trong đoạn văn. Thống nhất
Accuracy ở % và SD ở điểm phần trăm, hoặc dùng toàn bộ tỷ lệ 0..1, không trộn.
Metric per-class OOF là một bản tổng hợp dự đoán, không tự có SD theo fold nếu
chưa tính riêng; không gán SD của Accuracy cho precision/recall từng chữ.

## 3. Câu hỏi cần tự trả lời trước khi xuất PDF

- [ ] Vì sao 7.797 thay vì 7.800? Vì sao có hai lớp F/M ít hơn 300?
- [ ] Có biết f419/f395 đo đại lượng âm học nào không? Nếu chưa biết, đã ghi đúng giới hạn chưa?
- [ ] Đã phân tích từng hình hay mới chèn hình?
- [ ] Có giải thích giữ cờ IQR nhưng không xóa mẫu, không khuyết vẫn có imputer?
- [ ] Có đủ ba họ phân lớp, năm fold và TB ± SD, thời gian?
- [ ] Câu trả lời CV nói rõ dao động và holdout, không nói CV tự làm tăng điểm?
- [ ] Curve đã khảo sát vùng dưới khớp rõ chưa? Nếu chưa, đã bổ sung thí nghiệm phù hợp?
- [ ] Đã xác nhận cách hiểu CV gom cụm; mô tả đúng việc đo nội tại trên tập fit?
- [ ] Có bằng chứng cho bảy chữ ở đủ năm lượt, không suy mọi mẫu gộp chung từ cụm trội?
- [ ] Có ba nguồn được áp dụng thật và khai báo AI?
- [ ] Hồ sơ nhóm phản ánh thực tế; đề yêu cầu phiếu đánh giá chéo được xử lý đúng?
- [ ] Mã và config đi kèm đúng phiên bản sinh kết quả đang báo cáo?

## 4. Trạng thái đầu ra

Tài liệu hướng dẫn, mã và số liệu baseline đã có. Chưa có `baocao.pdf`,
`bien_ban_hop.pdf` hay `phan_cong.xlsx` được nghiệm thu trong thư mục dự án.
Đừng đổi đuôi Markdown/CSV sang PDF/XLSX; cần biên soạn và xuất đúng định dạng.
Hạn nộp chưa có trong PDF đề, cần lấy từ thông báo của giảng viên.
