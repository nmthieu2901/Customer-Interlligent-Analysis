# Data understanding — kết quả khảo sát

- Dữ liệu raw: **541,909 dòng × 8 cột**.
- Khoảng thời gian: **2010-12-01 08:26:00 đến 2011-12-09 12:50:00**.
- Có **25,900 mã hóa đơn raw** và **4,372 CustomerID không thiếu**. Chưa phải số đơn/khách sau cleaning.
- Thiếu CustomerID: **135,080 dòng (24.93%)**.
- Thiếu Description: **1,454 dòng**.
- Cancellation theo tiền tố C: **9,288 dòng**.
- Quantity <= 0: **10,624 dòng**; UnitPrice <= 0: **2,517 dòng**. Các điều kiện có thể chồng lấp.
- Duplicate dư nếu giữ bản đầu: **5,268 dòng**; mọi dòng thuộc nhóm trùng: **10,147**.
- Hóa đơn có nhiều timestamp: **43**; nhiều CustomerID không thiếu: **0**.

## Đề xuất cho notebook 02 (chưa áp dụng)

1. Giữ raw, tách cancellation và báo cáo cả số dòng chồng lấp lẫn audit theo từng bước.
2. Tạo riêng phạm vi sales-level và customer-level theo 3 quy ước đã chốt.
3. Xem mẫu duplicate trước khi chọn giữ hay loại; nếu loại, so sánh tác động lên giá trị mua và số đơn.
4. Điều tra giá âm/zero, quantity âm không có tiền tố C và mã phi sản phẩm; không tự động xóa mọi StockCode chứa chữ.
5. Giữ extreme values để điều tra. Chưa cắt outlier hay gọi khách chi tiêu lớn là lỗi.
6. Xác minh nguyên nhân hóa đơn có nhiều thời điểm trước khi chọn ngày đại diện cho hóa đơn.
7. Chưa khẳng định ngày thiếu giao dịch là mất dữ liệu. Tháng 12/2011 bị cắt theo ngày kết thúc quan sát.

## Hạn chế

File do người dùng cung cấp, chưa xác minh lịch sử tải. Ý nghĩa trường và nguồn tham chiếu theo overview. Chưa đối soát hoàn trả với hóa đơn gốc, chưa tính net revenue hay KPI mua hợp lệ. Chưa triển khai notebook 02–06.
