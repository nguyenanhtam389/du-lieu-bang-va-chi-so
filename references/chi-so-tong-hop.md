# Xây dựng chỉ số tổng hợp

## Mục lục
1. Chuẩn hóa và chiều
2. Trọng số
3. Phương pháp khoảng cách Sarma (2012)
4. PCA lấy PC1
5. Ví dụ: ENS và AGINF (khóa luận 2026)
6. Kiểm tra sau khi tính
7. Viết phần phương pháp

---

## 1. Chuẩn hóa và chiều

**Min-max về [0;1]**, chiều "lớn hơn là tốt hơn":

$$x^n_{it} = \frac{x_{it} - \min x}{\max x - \min x}\ \text{(chỉ báo thuận)}, \qquad x^n_{it} = 1 - \frac{x_{it} - \min x}{\max x - \min x}\ \text{(chỉ báo nghịch)}$$

**Z-score**: $z_{it} = (x_{it} - \bar x)/s_x$; dùng trước PCA.

- Ghi rõ min, max lấy trên **toàn mẫu** hay **từng năm**. Toàn mẫu giữ được so sánh theo thời gian; từng năm chỉ so sánh trong cùng năm.
- Xác định chiều của từng chỉ báo bằng lý thuyết, ghi vào bảng chỉ báo. Ví dụ ENS1–ENS3 (áp lực tiêu thụ năng lượng) là nghịch; nhưng tiêu thụ thấp chưa chắc là an ninh cao, nên nêu giới hạn này.

## 2. Trọng số

**Hệ số biến thiên (CV)**: $CV_j = \sigma_j/\mu_j$, $w_j = CV_j/\sum_k CV_k$.
- Tính trên giá trị gốc của chỉ báo **dương, có thang tỷ lệ**. Ghi rõ tính trước hay sau chuẩn hóa.
- Không dùng khi trung bình gần 0 (điểm PCA, z-score): CV phình rất lớn và dồn trọng số vào một chỉ báo.
- Chỉ báo phân tán nhiều được trọng số lớn; đây là lựa chọn phương pháp, không phải tầm quan trọng kinh tế. Nêu trong phần hạn chế.

**Bằng nhau**: $w_j = 1/K$. Dùng khi các chiều có vai trò ngang nhau theo lý thuyết, hoặc khi CV cho trọng số lệch (ở AGINF, CV làm TINF chỉ còn 0,175).

**Theo PCA**: hệ số tải PC1 (xem mục 4).

## 3. Phương pháp khoảng cách Sarma (2012)

Với chỉ báo đã chuẩn hóa $x^n_j \in [0;1]$ và trọng số $w_j$:

$$d_j = w_j\, x^n_j, \qquad 0 \le d_j \le w_j$$

$$X_1 = \frac{\sqrt{\sum_j d_j^2}}{\sqrt{\sum_j w_j^2}}, \qquad X_2 = 1 - \frac{\sqrt{\sum_j (w_j - d_j)^2}}{\sqrt{\sum_j w_j^2}}, \qquad I = \tfrac{1}{2}(X_1 + X_2) \in [0;1]$$

- $X_1$: khoảng cách tới điểm tệ nhất (gốc 0); $X_2$: mức tiệm cận điểm lý tưởng $(w_1, \dots, w_K)$.
- Điều kiện $0 \le d_j \le w_j$ chỉ đúng khi đã chuẩn hóa về [0;1]. Dùng giá trị gốc là sai (bản ENS cũ mắc lỗi này).

## 4. PCA lấy PC1

**Các bước**
1. Lấy log các chỉ báo lệch mạnh; chuẩn hóa z.
2. Chạy PCA **riêng cho từng nhóm** chỉ báo (trên ma trận tương quan), trên các quan sát đủ chỉ báo.
3. Lấy hệ số tải PC1 làm trọng số $l_j$.
4. **Cố định dấu**: PCA có dấu tùy ý. Đảo dấu **cả vector**, không đảo riêng hệ số. Cách chọn: tổng hệ số tải dương; hoặc neo theo một chỉ báo có chiều rõ (EINF neo theo tỷ trọng tái tạo).
5. Tính điểm là trung bình có trọng số của các chỉ báo **có dữ liệu** tại (i, t):

$$INF_{it} = \frac{\sum_{j \in J_{it}} l_j\, z_{jit}}{\sum_{j \in J_{it}} |l_j|}$$

Mẫu số là **tổng trị tuyệt đối**. Nếu không, hệ số tải trái dấu triệt tiêu nhau và chỉ số bị phình hoặc đổi dấu.

**Lưu ý**
- Cách này khác điểm PC1 chuẩn khi có thiếu dữ liệu; so sánh giữa các quan sát có tập chỉ báo khác nhau cần thận trọng.
- Phân biệt hệ số tải (loading) và vector riêng (eigenvector); kiểm tra code dùng cái nào.
- Với PCA trên ma trận tương quan, eigenvalue PC1 luôn ≥ 1; tiêu chuẩn Kaiser không đủ để chứng minh PC1 đại diện tốt. Báo cáo % phương sai giải thích và ý nghĩa kinh tế của hệ số tải.
- Nếu PC1 giải thích ít (khoảng 50%) và có hệ số tải trái dấu, chỉ số phản ánh **một hướng** chứ không phải "mức phát triển" chung. Đặt tên và diễn giải đúng hướng đó (EINF phản ánh định hướng năng lượng tái tạo, không phải công suất).

## 5. Ví dụ: khóa luận 2026

**ENS: năm chỉ báo, chuẩn hóa min-max, trọng số CV, gộp Sarma**

| Chỉ báo | Ý nghĩa | Cách tính | Chiều | CV | w |
|---|---|---|---|---:|---:|
| ENS1 | Tính sẵn có | PEC/TEG | Nghịch | 0,484 | 0,100 |
| ENS2 | Cung ứng bình quân | PEC/POP | Nghịch | 1,531 | 0,315 |
| ENS3 | Nhu cầu bình quân | ED/POP | Nghịch | 1,221 | 0,251 |
| ENS4 | Tái tạo | REC/100 | Thuận | 1,254 | 0,258 |
| ENS5 | Hiệu quả | Super-SBM DEA | Thuận | 0,371 | 0,076 |

**Hạ tầng thành phần: PCA, PC1**

| Chỉ số | Hệ số tải PC1 | % phương sai |
|---|---|---:|
| TINF | lnT1 0,603; lnT2 0,634; lnT3 0,485 | 74,5% |
| ICTINF | I1 0,489; lnI2 0,480; I3 0,476; I4 0,392; I5 0,388 | 66,9% |
| EINF | E1 0,578; E2 −0,379; E3 −0,332; lnE4 0,591; lnE5 −0,250 | 50,5% |

**AGINF**: min-max ba thành phần, trọng số 1/3, gộp Sarma. Độ vững: trung bình cộng ba thành phần chuẩn hóa z (tương quan với AGINF khoảng 0,993).

## 6. Kiểm tra sau khi tính

- In trọng số thực tế và đóng góp % của từng chỉ báo.
- Thống kê mô tả: chỉ số Sarma phải nằm trong [0;1].
- Tương quan giữa chỉ số và từng thành phần: thành phần nào chi phối?
- So với chỉ số thay thế (cách gộp khác, trọng số khác).
- Kiểm tra chỉ số không chứa thành phần của biến phụ thuộc.

## 7. Viết phần phương pháp

1. Lý do cần chỉ số đa chiều (một chỉ báo không đại diện đủ).
2. Bảng chỉ báo: ký hiệu, ý nghĩa, cách tính, chiều, nguồn (có thể ở phụ lục).
3. Các bước: tiền xử lý, chuẩn hóa, trọng số, gộp; mỗi bước một công thức có đánh số.
4. Lý do chọn trọng số.
5. Kết quả trọng số hoặc hệ số tải (phụ lục).
6. Giới hạn của chỉ số (nêu lại trong phần hạn chế).
