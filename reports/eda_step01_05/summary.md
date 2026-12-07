# EDA — bước 1–5

Đã nạp và đối soát dữ liệu sạch. Không thay đổi dữ liệu nguồn.

## KPI
- Giá trị mua hợp lệ: £10,539,306.78; gồm shipping/voucher, chưa trừ hoàn trả.
- Số hóa đơn mua hợp lệ: 19,852.
- Khách xác định được: 4,334; không bao gồm khách ẩn danh chưa định danh.
- AOV cửa hàng: £530.89/đơn.
- Phần có CustomerID chiếm 83.82% giá trị mua.

## Tác động cleaning
Chỉ xuất bảng cleaning_impact.csv, không tạo biểu đồ. 541,909 dòng raw = 524,544 dòng giữ + 17,365 dòng loại/tách. Giá trị dòng loại trong bảng là giá trị raw có dấu, không phải doanh thu mất đi.

## Thời gian
- Giá trị mua cao nhất trong các tháng không bị cắt tại biên: 2011-11, £1,500,524.36.
- Số đơn cao nhất trong các tháng đó: 2011-11, 2,759 đơn.
- Tháng 12/2011 chỉ đến 09/12/2011; không so trực tiếp như một tháng đầy đủ. MoM tháng này không được diễn giải.
- Thứ có số đơn trung bình/lần xuất hiện cao nhất: Thursday, 78.28 đơn.
- Giờ nhiều đơn nhất toàn kỳ: 12:00–12:59, 3,210 đơn (timestamp nguồn).

## Giới hạn
Các quan sát không chứng minh mùa vụ, nguyên nhân hay tác động marketing. Không biết múi giờ và giờ mở cửa từ dữ liệu. Ngày không có giao dịch không đồng nghĩa mất dữ liệu/đóng cửa. Giá trị mua còn outlier và chưa đối soát hoàn trả; AOV là trung bình, có thể chịu tác động giao dịch lớn. Tháng không bị cắt tại biên vẫn chưa được xác nhận đầy đủ tất cả giao dịch.

## Phần chưa triển khai
Bước 6 sản phẩm, bước 7 quốc gia, bước 8 mua lại, bước 9 mức tập trung khách, bước 10 tổng hợp insight và hoàn thiện toàn bộ EDA. Notebook 04–06 chưa được triển khai.
