# Data cleaning — kết quả

- Raw: 541,909 dòng. Giữ: **524,544** dòng; loại/tách: **17,365** dòng (phân hoạch không chồng lấp).
- Tập khách xác định được: **392,401** dòng, **4,334** khách.
- Tập khách ẩn danh: **132,143** dòng, giữ cho phân tích cấp cửa hàng.
- Hóa đơn mua hợp lệ: **19,852**.
- Tổng giá trị mua hợp lệ: **£10,539,306.78** (gồm shipping/voucher, loại điều chỉnh/samples, chưa trừ hoàn trả).
- Duplicate dư loại trong tập mua: **5,221** dòng, tương ứng **£24,213.74**.
- Hóa đơn nhiều timestamp raw: **43**; dùng min làm thời điểm hóa đơn, giữ thời gian gốc từng dòng.
- Không cắt outlier, không nội suy CustomerID, không sửa file raw.

## Quyết định cần nhớ khi EDA

Giá trị mua = tập sales_lines_clean; phân tích khách chỉ dùng customer_sales_lines. Mẫu số tỷ trọng khách phải thuộc tập có ID. Sản phẩm thông thường chỉ dùng line_type merchandise. orders.invoice_date là ngày đại diện hóa đơn. Không cộng số cờ raw để đếm số dòng bị loại. Không cộng các file sales/customer/anonymous vì chúng là các phạm vi lồng nhau.

## Giới hạn

Khử duplicate là giả định, không có line ID từ hệ thống để chứng minh từng bản dư là lỗi. Manual/điều chỉnh bị loại vì thiếu ý nghĩa mua hàng rõ ràng, có bảng đối chiếu tác động. Voucher được giữ nhưng chưa đối soát việc sử dụng/đổi. Không đối soát cancellation nên không gọi tổng mua là doanh thu ròng. Cancellation cũng không đồng nghĩa đã xác nhận hoàn tiền. Quy tắc nhiều timestamp được giới hạn ở chênh lệch tối đa 60 giây cùng ngày, không tự suy rộng sang dữ liệu khác.

## Bước tiếp theo

Đọc audit và kết quả cleaning trước khi triển khai notebook 03 — EDA. Chưa thực hiện EDA kinh doanh, RFM hay clustering.
