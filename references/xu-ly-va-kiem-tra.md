# Xử lý thiếu và kiểm tra dữ liệu bảng

## 1. Kiểm tra trước khi xử lý

Chạy `scripts/kiem_tra_du_lieu_bang.py`:

```
python kiem_tra_du_lieu_bang.py du_lieu.dta --id id --year year \
    --vars lnexp lnimp lnei ens aginf \
    --identity "lnei=lnexp_i-lnimp_i" --unit-range ens aginf --common op tpu
```

Script báo cáo:
- kích thước, số đơn vị, năm đầu và cuối;
- khóa trùng đơn vị–năm, số năm mỗi đơn vị, bảng có cân bằng không;
- số giá trị thiếu theo biến và theo đơn vị;
- biến chung mọi đơn vị có thật sự chỉ có một giá trị mỗi năm không;
- đẳng thức giữa biến: số dòng sai lệch, dòng sai lệch lớn nhất, xuất danh sách ra CSV;
- chỉ số nằm ngoài [0;1].

Script chỉ đọc, không sửa dữ liệu.

## 2. Quy tắc xử lý thiếu

| Tình huống | Cách làm | Ghi trong bài |
|---|---|---|
| Thiếu ở giữa chuỗi | Nội suy tuyến tính trong từng đơn vị (`ipolate v year, gen(v_i)` theo `by id`) | Số quan sát, đơn vị bị ảnh hưởng |
| Thiếu ở đầu hoặc cuối chuỗi | Ngoại suy theo xu hướng tuyến tính trong từng đơn vị (`ipolate …, epolate`) | Phân biệt rõ với nội suy; kiểm tra độ nhạy khi loại các dòng này |
| Chỉ báo chậm cập nhật ở cuối chuỗi | LOCF: giữ giá trị gần nhất, **giới hạn số năm** (ví dụ tối đa 5) | Số năm tối đa, các năm được điền |
| Thiếu nhiều, không có xu hướng rõ | Không điền; cân nhắc bỏ đơn vị hoặc giai đoạn | Lý do loại |

**Biến có quan hệ với nhau**: điền các biến gốc trước, rồi tính lại biến dẫn xuất từ chúng. Ví dụ điền ln X và ln M rồi tính ln(X/M) = ln X − ln M. Nếu điền riêng ln(X/M), đẳng thức sẽ bị phá vỡ tại các dòng được điền.

**Ví dụ (khóa luận 2026)**: 39 dòng thiếu X và M (ở Kazakhstan, Campuchia, Kuwait, Lào, Sri Lanka, Syria, Tajikistan, Turkmenistan, Uzbekistan, Yemen) được ngoại suy riêng cho ln X và ln M, trong khi ln(X/M) đã được điền trước bằng cách khác. Tại đúng 39 dòng này, ln(X/M) ≠ ln X − ln M (sai lệch tuyệt đối trung bình khoảng 0,02, lớn nhất khoảng 2,87). Nếu sửa thì phải chạy lại toàn bộ kiểm định và ước lượng.

## 3. Lấy log và số 0

- Lấy log cho chỉ báo lệch phải mạnh (lưu lượng container, vận tải hàng không, số máy chủ) trước khi chuẩn hóa hoặc PCA.
- Kiểm tra số 0 và giá trị âm trước khi lấy log. Không mặc định cộng 1; nếu phải xử lý, ghi rõ cách làm (ví dụ ln(x + 1) chỉ khi x là số đếm có số 0 thật).
- Với dòng thương mại song phương có nhiều số 0, không lấy log mà dùng PPML (skill `mo-hinh-hap-dan-ppml`).

## 4. Thống kê mô tả cần báo cáo

- N, trung bình, độ lệch chuẩn, nhỏ nhất, lớn nhất cho mọi biến dùng trong mô hình.
- Báo cáo cả biến gốc (trước khi điền) ở ghi chú hoặc phụ lục, để người đọc biết số quan sát thật.
- Ma trận tương quan và VIF để phát hiện đa cộng tuyến, nhất là giữa chỉ số và các thành phần của nó (ở khóa luận, EINF và ENS tương quan khoảng 0,86).
