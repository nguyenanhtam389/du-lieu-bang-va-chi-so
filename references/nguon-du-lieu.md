# Nguồn dữ liệu

Ghi mã chỉ báo, năm giá cơ sở, đơn vị và ngày tải cho mọi biến. Nguồn có thể cập nhật lại số cũ, nên ngày tải giúp tái lập.

## Vĩ mô và thương mại

| Nguồn | Nội dung | Ghi chú |
|---|---|---|
| WDI (World Bank) | Xuất nhập khẩu, GDP, độ mở, hạ tầng (vận tải, ICT, năng lượng), dân số | Stata: `wbopendata`; Python: `wbgapi`. Ví dụ mã `EG.IMP.CONS.ZS` (nhập khẩu năng lượng ròng, % sử dụng) |
| IMF (IFS, DOTS, WEO) | Tỷ giá, cán cân thanh toán, thương mại song phương | Tham chiếu chuẩn cho vĩ mô |
| FRED (Fed St. Louis) | Giá dầu WTI, lãi suất, chuỗi Mỹ và toàn cầu | Có plugin Excel, Stata (`import fred`), R |
| Bruegel (Darvas, 2012) | REER cho khoảng 170 nước | Quy ước: tăng là lên giá thực |
| Caldara và cộng sự (2020) | Chỉ số bất định chính sách thương mại (TPU) | Chuỗi toàn cầu theo tháng, lấy trung bình năm |
| IMF World Uncertainty Index (WUI) | Bất định theo nước | |
| Our World in Data (OWD/OWID) | Năng lượng (sản lượng điện, cơ cấu nguồn), phát thải | Thống nhất một cách viết tắt trong bài |
| WGI (World Bank) | Chất lượng thể chế | |
| UNCTAD | Productive Capacities Index, thương mại, FDI | |
| World Bank LPI, ITU | Hiệu quả logistics, chỉ số ICT | LPI không có mọi năm |
| Phân loại thu nhập World Bank | Nhóm thu nhập theo năm tài khóa | Ghi năm tham chiếu |

## Thương mại song phương

| Nguồn | Nội dung |
|---|---|
| UN Comtrade, WITS | Thương mại theo cặp nước và mã hàng |
| CEPII BACI | Comtrade đã hòa hợp số liệu khai báo hai phía |
| CEPII Gravity | Khoảng cách (dist, distw), biên giới chung, ngôn ngữ, thuộc địa, FTA |
| USITC ITPD-E | Thương mại quốc tế và nội địa (dùng cho gravity cấu trúc) |
| WTO RTA database | Hiệp định thương mại khu vực, ngày hiệu lực |

## Việt Nam

Bắt đầu từ Tổng cục Thống kê (GSO) và Ngân hàng Nhà nước, rồi đối chiếu với IMF và World Bank. Văn bản chính sách (quyết định, quy hoạch) kiểm tra số hiệu và ngày ban hành trên cổng văn bản chính phủ.

## Tài liệu và working paper

RePEc/IDEAS, NBER, SSRN, Google Scholar.
