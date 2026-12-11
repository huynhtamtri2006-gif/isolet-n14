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
