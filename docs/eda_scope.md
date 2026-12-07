# Phạm vi EDA đã thống nhất

Ngày chốt: 07/12/2026. Trạng thái: câu hỏi phân tích, chưa phải kết quả.

## 8 câu hỏi
1. Quy mô hoạt động bán hàng trong kỳ dữ liệu như thế nào? Tổng giá trị mua hợp lệ, số đơn, số khách xác định được, AOV.
2. Chất lượng dữ liệu và các quyết định làm sạch ảnh hưởng thế nào đến kết quả? Thiếu ID, cancellation, dòng không hợp lệ, lượng dữ liệu và giá trị mua bị ảnh hưởng.
3. Giá trị mua và số đơn thay đổi thế nào theo tháng? Xem thêm AOV và đánh dấu kỳ chưa đầy đủ.
4. Giao dịch tập trung vào những ngày trong tuần và khung giờ nào? Số đơn và giá trị mua.
5. Sản phẩm nào đóng góp nhiều nhất theo số lượng và giá trị mua? Top 10 SKU theo từng tiêu chí và tỷ trọng.
6. Giá trị mua phân bố giữa các quốc gia ra sao, đặc biệt là UK? Giá trị mua, số đơn, tỷ trọng.
7. Trong kỳ quan sát, bao nhiêu khách chỉ mua một lần và bao nhiêu khách mua lại? Phân phối số đơn/khách và repeat buyer rate.
8. Giá trị mua tập trung vào một nhóm nhỏ khách hàng đến mức nào? Tỷ trọng top 10%/20% khách và Pareto.

## 3 quy ước đã chốt
1. Giá trị mua = tổng Quantity × UnitPrice của giao dịch mua hợp lệ, chưa phải doanh thu ròng sau hoàn trả.
2. Phân tích khách hàng chỉ dùng giao dịch có CustomerID hợp lệ. Mọi tỷ trọng cấp khách hàng dùng mẫu số trong chính tập khách xác định được và phải ghi rõ phạm vi.
3. Khách mua lại = khách có ít nhất hai InvoiceNo hợp lệ duy nhất trong kỳ quan sát; chưa đồng nghĩa với khách trung thành.

## Định nghĩa và kiểm soát
- Đơn vị raw: dòng hàng trong hóa đơn. Số đơn = nunique(InvoiceNo), không phải số dòng.
- AOV = tổng giá trị mua hợp lệ / số hóa đơn hợp lệ trong cùng phạm vi.
- Repeat buyer rate = số khách có >= 2 đơn hợp lệ / số khách có >= 1 đơn hợp lệ.
- Giao dịch mua hợp lệ dự kiến: InvoiceNo không bắt đầu bằng C, Quantity > 0, UnitPrice > 0; xác nhận sau audit.
- Thiếu CustomerID chỉ loại khỏi phân tích khách hàng; không tự động loại khỏi KPI cấp cửa hàng.
- Tách cancellations; khảo sát duplicate và outlier trước khi quyết định. Không tự động xóa khách chi tiêu lớn.
- Các lý do loại bỏ có thể chồng lấp; ghi số lượng theo điều kiện và số lượng loại thực tế theo từng bước.
- Không giả định trước cụm, insight hoặc số liệu. Tên nhóm chỉ đặt sau profiling.
- Kiểm tra độ bao phủ từng tháng theo dữ liệu thật; không mặc định tháng 12/2010 thiếu ngày.

## Hoàn thành EDA
Notebook 01–03 chạy lại được, data dictionary, cleaning audit, bảng KPI, 8–12 biểu đồ có đơn vị và ít nhất 5 insight có bằng chứng, giới hạn và câu hỏi tiếp theo.
