---
name: du-lieu-bang-va-chi-so
description: Thu thập, làm sạch, kiểm tra dữ liệu bảng (quốc gia-năm) và xây dựng chỉ số tổng hợp từ nhiều chỉ báo bằng chuẩn hóa min-max hoặc z-score, trọng số hệ số biến thiên (CV), trọng số bằng nhau, phương pháp khoảng cách Sarma (2012), PCA lấy thành phần chính thứ nhất, Super-SBM DEA có đầu ra không mong muốn. Dùng khi người dùng cần nguồn dữ liệu (WDI, OWID, FRED, IMF, CEPII, Bruegel REER, TPU), xử lý giá trị thiếu (nội suy, ngoại suy, LOCF), kiểm tra khóa bảng và đẳng thức giữa biến, tạo biến phân nhóm (xuất khẩu ròng năng lượng, nhóm thu nhập), hoặc dựng và kiểm tra các chỉ số như an ninh năng lượng, hạ tầng, logistics, chuyển đổi số, ESG. Panel data cleaning, composite index, PCA weights, Sarma index, DEA efficiency.
---

# Dữ liệu bảng và chỉ số tổng hợp

Trạng thái: **đã thực hành** (khóa luận 2026: ENS bằng Super-SBM DEA và Sarma; TINF, ICTINF, EINF bằng PCA; AGINF bằng Sarma trọng số bằng nhau; Eureka KT34: chỉ số ESI).

## Quy trình

1. **Lập bảng biến** trước khi tải: ký hiệu, tên biến trong phần mềm, đơn vị, nguồn, mã chỉ báo, ngày tải. Nguồn gợi ý: `references/nguon-du-lieu.md`.
2. **Ghép và kiểm tra dữ liệu bảng** bằng `scripts/kiem_tra_du_lieu_bang.py`: khóa đơn vị–năm, số năm mỗi đơn vị, biến thiếu, biến chung mọi đơn vị, đẳng thức giữa biến.
3. **Xử lý thiếu** theo quy tắc ghi được trong bài: `references/xu-ly-va-kiem-tra.md`.
4. **Dựng chỉ số** (nếu có): chọn phương pháp theo bảng dưới; đọc `references/chi-so-tong-hop.md`; dùng `scripts/chi_so_tong_hop.py` (Python) hoặc `scripts/mau-chi-so.do` (Stata).
5. **In trọng số thực tế và thống kê mô tả** của chỉ số. Kiểm tra miền giá trị, chiều, tương quan với các thành phần.
6. **Tạo biến phân nhóm** với tiêu chí và năm tham chiếu: `references/phan-nhom.md`.
7. **Ghi lại** quy tắc và quyết định vào nhật ký dự án.

## Chọn phương pháp xây chỉ số

| Mục đích | Phương pháp | Lưu ý chính |
|---|---|---|
| Đo hiệu quả (đầu vào → đầu ra, có đầu ra xấu) | Super-SBM DEA | Ghi rõ đầu vào, đầu ra, giả định CRS/VRS, phần mềm |
| Rút gọn nhiều chỉ báo tương quan cao thành một | PCA, lấy PC1 | Cố định dấu; mẫu số dùng trị tuyệt đối trọng số |
| Gộp nhiều chiều về [0;1], đo khoảng cách tới lý tưởng | Sarma (2012) | Chuẩn hóa về [0;1] trước; 0 ≤ dᵢ ≤ wᵢ |
| Trọng số khách quan theo độ phân tán | CV = σ/μ | Chỉ dùng cho chỉ báo dương có thang tỷ lệ; không dùng khi μ gần 0 |
| Cân bằng các chiều có vai trò ngang nhau | Trọng số bằng nhau | Kiểm tra độ vững với cách gộp khác |

## Lỗi đã gặp (kiểm tra ở mọi bài)

1. **Trọng số CV sai khi trung bình gần 0.** Điểm PCA có trung bình xấp xỉ 0 nên CV phình rất lớn; bản AGINF cũ từng dồn khoảng 99,996% trọng số cho ICT. Chuẩn hóa min-max trước, hoặc dùng trọng số bằng nhau.
2. **Gộp khi chưa chuẩn hóa.** Một chỉ báo có thang đo lớn sẽ chi phối toàn bộ chỉ số.
3. **Lệch đơn vị.** ENS4 từng lấy phần trăm chia cho TWh; sửa thành REC/100.
4. **Biến tương tác tạo từ biến cũ.** Tạo lại từ đúng chỉ số đang dùng và kiểm tra bằng `summarize`, `corr`.
5. **Mẫu số PCA không lấy trị tuyệt đối.** Hệ số tải trái dấu triệt tiêu nhau, tổng còn khoảng 0,2, chỉ số bị phình hoặc đổi dấu.
6. **CB-SEM cho chỉ số bị Heywood case** (hệ số tải chuẩn hóa hoặc độ tin cậy lớn hơn 1). Chuyển sang PCA.
7. **Chỉ số chứa thành phần của biến phụ thuộc.** ESI ở Eureka từng chứa tỷ trọng xuất và nhập khẩu nhiên liệu trong khi biến phụ thuộc là cán cân thương mại.
8. **Điền thiếu riêng từng biến phá vỡ đẳng thức.** Ở khóa luận, 39 dòng có ln(X/M) không bằng ln X − ln M vì ln(X/M) được điền theo cách khác với ln X và ln M.

## Tài liệu kèm theo

| File | Đọc khi |
|---|---|
| `references/nguon-du-lieu.md` | Tìm nguồn và mã chỉ báo |
| `references/xu-ly-va-kiem-tra.md` | Xử lý thiếu, log, số 0, kiểm tra dữ liệu bảng |
| `references/chi-so-tong-hop.md` | Công thức chuẩn hóa, CV, Sarma, PCA; ví dụ ENS, AGINF; cách viết phần phương pháp |
| `references/super-sbm-dea.md` | Đo hiệu quả bằng Super-SBM có đầu ra không mong muốn |
| `references/phan-nhom.md` | Biến giả nhóm, nước đổi trạng thái, nhóm thu nhập |
| `scripts/kiem_tra_du_lieu_bang.py` | Kiểm tra một file .dta hoặc .csv |
| `scripts/chi_so_tong_hop.py` | Hàm Python: min-max, CV, Sarma, PCA có xử lý thiếu |
| `scripts/mau-chi-so.do` | Đoạn Stata tương ứng (lấy từ do-file khóa luận) |

## Liên kết skill khác

- Ước lượng sau khi có dữ liệu: `kinh-te-luong-panel-ardl`, `mo-hinh-hap-dan-ppml`, `phi-tuyen-nardl-pstr`.
- Chỉ số dùng làm biến điều tiết: `bien-dieu-tiet-tac-dong-bien`.
- Chỉ số đo bằng bảng hỏi (khái niệm tiềm ẩn): `khao-sat-sem-pls`.
