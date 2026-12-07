# Cleaning policy — V1

## 1. Các quy tắc đã chốt

| Tình huống | Quyết định | Lý do / giới hạn |
|---|---|---|
| Raw | Không sửa; giữ Excel row ID và checksum | Truy vết từng dòng |
| Kiểu dữ liệu | Trim chuỗi, InvoiceNo uppercase, ID khách thành nullable string | ID không dùng làm số đo; không sửa tên quốc gia bằng suy đoán |
| CustomerID sai định dạng | Dừng để kiểm tra, không biến thành khách ẩn danh | Tránh làm mất liên kết khách |
| Cancellation C | Tách riêng trước các bước loại khác | Chưa đối soát với hóa đơn mua gốc |
| Thiếu trường thiết yếu / số không hữu hạn | Loại khỏi tập mua và ghi lý do | Không đủ dữ liệu để tính hoặc gán giao dịch |
| Quantity ≤ 0, UnitPrice ≤ 0 | Loại khỏi positive sales | Không tự sửa dấu hay giá |
| M/m, B, BANK CHARGES, AMAZONFEE, CRUK, D, S | Tách điều chỉnh/phí tài chính/discount/samples | Theo mô tả thực tế; không coi là dòng mua hàng thông thường |
| POST, DOT, C2 | Giữ, gắn `shipping` | Là khoản phí gắn với mua hàng; không xếp top sản phẩm |
| gift_* | Giữ, gắn `gift_voucher` | Có thể ảnh hưởng tổng chi tiêu; không quy thành hàng hóa hay tự đối soát đổi voucher |
| StockCode có chữ khác | Giữ nếu thỏa quy tắc còn lại | DCGS, PADS... có thể là hàng thật; không xóa bằng regex tổng quát |
| Duplicate hoàn toàn 8 cột gốc | Giữ bản đầu theo thứ tự file, loại bản dư và lưu ledger | Là giả định phân tích, chưa chứng minh lỗi nhập; có sensitivity giữ/loại |
| Thiếu CustomerID | Giữ trong sales, loại khỏi customer scope | Theo quy ước đã chốt, không nội suy ID |
| Thiếu Description | Giữ nếu trường tính toán hợp lệ | Không tự gán mô tả từ một mapping mơ hồ |
| Outlier | Giữ, không cắt ngưỡng | Giao dịch lớn có thể là thật; gross có thể cao do mua rồi trả |
| Nhiều timestamp/hóa đơn | Giữ thời gian dòng; ngày hóa đơn = min | 43 trường hợp raw lệch đúng 1 phút, cùng ngày; dừng nếu vượt phạm vi đã kiểm tra |

Các reason trong audit có **thứ tự ưu tiên**. Một dòng bị loại đúng một lần. Bảng cờ raw thể hiện chồng lấp riêng. Duplicate được xác định trước chuẩn hóa để không nhầm các dòng chỉ giống sau trim với trùng hoàn toàn raw.

## Cách sử dụng dữ liệu đã lưu

Đọc data/processed/processed_schema.json và reports/data_cleaning/summary.md trước khi dùng CSV. File customer_sales_lines là tập con của sales_lines_clean, không cộng hai file với nhau. cancellations là tập con của excluded_lines, không cộng hai file này. Các reason trong audit được áp dụng theo thứ tự để mỗi dòng bị loại chỉ được tính một lần.
