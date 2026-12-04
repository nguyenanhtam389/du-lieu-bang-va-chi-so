# Biến phân nhóm

## 1. Nguyên tắc

- Tiêu chí khách quan, có mã chỉ báo và năm tham chiếu.
- Phân loại **cố định** (theo trung bình cả giai đoạn hoặc một năm mốc) dễ diễn giải nhưng bỏ qua thay đổi trạng thái. Phân loại **theo năm** sát thực tế hơn nhưng trạng thái có thể nội sinh với biến kết quả.
- Đếm số đơn vị mỗi nhóm và liệt kê các đơn vị **đổi trạng thái** trong giai đoạn.
- Phân loại cố định giảm nhạy với biến động ngắn hạn, nhưng không loại bỏ hết nội sinh hay sai số phân loại.

## 2. Ví dụ: vị thế thương mại năng lượng (khóa luận 2026)

- Exporter = 1 nếu trung bình 1990–2024 của nhập khẩu năng lượng ròng trên tổng sử dụng (WDI `EG.IMP.CONS.ZS`) < 0; ngược lại bằng 0.
- Kết quả: 18 nước xuất khẩu ròng, 20 nước nhập khẩu ròng.
- 8 nước đổi trạng thái: Trung Quốc, Lào, Malaysia, Mông Cổ, Syria, Uzbekistan, Việt Nam, Yemen.
- Độ vững: ước lượng lại sau khi bỏ 8 nước này (còn 30).
- Kiểm tra: nước có giá trị đúng bằng 0, nước thiếu dữ liệu.

## 3. Ví dụ: nhóm thu nhập

- Theo phân loại World Bank: thấp và trung bình thấp (15, gộp vì nhóm thấp chỉ có 3 nước), trung bình cao (13), cao (10).
- Ghi năm tài khóa dùng để phân loại. Không giả định nước giữ nguyên nhóm suốt giai đoạn nếu chưa kiểm tra.

## 4. Dùng biến nhóm trong mô hình

| Cách | Cho biết | Lưu ý |
|---|---|---|
| Tương tác với biến giả (Z × D) | Chênh lệch tác động giữa hai nhóm và kiểm định chênh lệch | Nếu D cố định theo đơn vị, tác động mức của D bị hấp thụ vào hệ số chặn riêng |
| Chia mẫu, ước lượng riêng | Hệ số từng nhóm | Không suy ra chênh lệch có ý nghĩa từ việc một nhóm có sao, nhóm kia không; cần kiểm định chênh lệch |

Với tương tác ENS × Exporter trong PMG: hệ số ENS là tác động ở nhóm nhập khẩu ròng; ENS + hệ số tương tác là tác động ở nhóm xuất khẩu ròng; hệ số tương tác là chênh lệch.

Không gán kết quả của nhóm cho riêng một nước (ví dụ Việt Nam).
