# Super-SBM DEA có đầu ra không mong muốn

Dùng để đo **hiệu quả** (ví dụ hiệu quả sử dụng năng lượng có xét phát thải) thay cho tỷ lệ đơn giản như cường độ năng lượng.

## 1. Mô hình (dạng đã dùng ở khóa luận 2026)

DMU là quốc gia–năm. Đầu vào: lao động L, vốn cố định K, tiêu thụ năng lượng sơ cấp PEC. Đầu ra mong muốn: GDP. Đầu ra không mong muốn: CO₂.

$$\rho^* = \min \frac{1 + \frac{1}{m}\sum_{i=1}^{m}\frac{s_i^x}{x_{ik}}}{1 - \frac{1}{q_1+q_2}\left(\sum_{r=1}^{q_1}\frac{s_r^y}{y_{rk}} + \sum_{l=1}^{q_2}\frac{s_l^b}{b_{lk}}\right)}$$

Ràng buộc: $x_{ik} \ge \sum_{j\ne k}\lambda_j x_{ij} - s_i^x$; $y_{rk} \le \sum_{j\ne k}\lambda_j y_{rj} + s_r^y$; $b_{lk} \ge \sum_{j\ne k}\lambda_j b_{lj} - s_l^b$; $\lambda_j, s^x, s^y, s^b \ge 0$.

Vì DMU k bị loại khỏi tập tham chiếu ($j \ne k$), điểm có thể lớn hơn 1: $\rho^* = 1$ hiệu quả, $> 1$ siêu hiệu quả, $< 1$ kém hiệu quả.

Dạng super-efficiency SBM gốc là của Tone (2002); biến thể có đầu ra không mong muốn được phát triển ở các bài sau. Khi viết, dẫn đúng bài chứa biến thể đã dùng, không mặc định Tone (2002) có đủ mọi biến thể.

## 2. Những gì phải ghi lại

| Mục | Ví dụ |
|---|---|
| DMU và tập tham chiếu | Quốc gia–năm; một tập chung cho mọi năm hay từng năm (cửa sổ) |
| Đầu vào, đầu ra, đầu ra xấu | L, K, PEC; GDP; CO₂ (đơn vị, năm giá) |
| Định hướng | Không định hướng (non-oriented) |
| Hiệu quả theo quy mô | CRS hay VRS |
| Phần mềm | MaxDEA, DEAP, R (`deaR`), Python; phiên bản |
| Xử lý thiếu và số 0 | DEA yêu cầu giá trị dương |

Không có cấu hình và điểm số gốc thì không viết lại công thức mục tiêu như thể đã xác minh.

## 3. Dùng điểm DEA trong chỉ số

- Điểm DEA (> 0, có thể > 1) chuẩn hóa min-max trước khi gộp với chỉ báo khác.
- Điểm DEA có CV nhỏ nên nhận trọng số CV nhỏ (ENS5 chỉ 0,076 ở khóa luận). Nêu điểm này khi giải thích trọng số.
- Điểm siêu hiệu quả làm min-max nhạy với ngoại lai; kiểm tra phân phối.

## 4. Phần mềm

Kiến thức chung, chưa qua thực hành trong dự án ngoài kết quả đã có:
- R: gói `deaR` có các mô hình SBM và super-efficiency; kiểm tra tài liệu gói về đầu ra không mong muốn.
- Python: có thể tự viết bài toán quy hoạch tuyến tính sau biến đổi Charnes–Cooper bằng `scipy.optimize.linprog`.
- Phần mềm chuyên dụng (MaxDEA) có sẵn biến thể đầu ra không mong muốn.
