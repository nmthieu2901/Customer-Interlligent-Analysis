# RFM methodology — approved configuration

## Phần 1. Dữ liệu và định nghĩa

| Biến | Công thức | Đơn vị / chiều diễn giải |
|---|---|---|
| recency_days | snapshot − normalize(max(invoice_date)) | Ngày; thấp = mua gần hơn |
| frequency_orders | nunique(InvoiceNo) theo CustomerID | Đơn; cao = nhiều lần mua hơn |
| monetary_gbp | sum(line_amount) theo CustomerID | GBP; cao = tổng mua dương lớn hơn |

Mua ngày 09/12 có Recency 1 ngày. Các hóa đơn khác nhau trong cùng ngày vẫn tính riêng. `first_purchase_date`, `last_purchase_date`, `observed_history_days` là cột đối chiếu, không tự đưa vào vector clustering. Ngày đầu xuất hiện không chứng minh ngày khách được thu hút; thời gian có cơ hội tích lũy đơn khác nhau giữa khách.

## Phần 8. Quyết định đã chốt và bàn giao Module 3

| Nội dung | Phương án chính | Đối chiếu / giới hạn |
|---|---|---|
| Snapshot / công thức | 10/12/2011; ngày lịch; hóa đơn duy nhất; gross GBP | Không trừ returns hoặc dùng ngày hiện tại |
| Baseline | 3 mức percentile midrank, ties cùng điểm | Cùng giá trị cùng điểm; không ép nhóm bằng nhau |
| Nhóm mô tả | 5 rule ưu tiên ở Phần 6 | Không phải nhãn chuẩn hoặc cụm ML |
| Feature chính | R gốc, log1p(F), log1p(M), sau đó StandardScaler | Log cả R và RobustScaler là đối chiếu |
| Ngoại lệ | Giữ toàn bộ 4.334 khách, gắn cờ | Bỏ P99 chỉ dùng sensitivity; không áp dụng xóa/cắt ngưỡng |
| Profiling | Luôn dùng R/F/M gốc | Không diễn giải mean chuẩn hóa thành tiền/ngày |

Đầu ra chính: `customer_rfm.csv`, `customer_rfm_baseline.csv`, `customer_rfm_features.csv`, bảng profiling baseline và pipeline tiền xử lý đã fit. Các feature có chữ candidate/comparison chỉ dùng đối chiếu log/scaler, không phải baseline scoring khác.

Module 2 hoàn thành phần RFM, baseline và chuẩn bị feature. Module 3 sẽ thử K, đánh giá stability/sensitivity và so sánh kết quả với baseline; chưa chạy clustering tại đây.
