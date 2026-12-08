# RFM methodology — approved configuration

<a id="rfm-part-1"></a>

## Phần 1. Dữ liệu và định nghĩa

| Biến | Công thức | Đơn vị / chiều diễn giải |
|---|---|---|
| recency_days | snapshot − normalize(max(invoice_date)) | Ngày; thấp = mua gần hơn |
| frequency_orders | nunique(InvoiceNo) theo CustomerID | Đơn; cao = nhiều lần mua hơn |
| monetary_gbp | sum(line_amount) theo CustomerID | GBP; cao = tổng mua dương lớn hơn |

Mua ngày 09/12 có Recency 1 ngày. Các hóa đơn khác nhau trong cùng ngày vẫn tính riêng. `first_purchase_date`, `last_purchase_date`, `observed_history_days` là cột đối chiếu, không tự đưa vào vector clustering. Ngày đầu xuất hiện không chứng minh ngày khách được thu hút; thời gian có cơ hội tích lũy đơn khác nhau giữa khách.

<a id="rfm-part-8"></a>

## Phần 8. Kết quả và danh mục đầu ra

Baseline chỉ dùng điểm 1–3 cho từng R/F/M; năm nhóm là kết quả áp dụng rule mô tả, không phải năm mức điểm hay cụm K-Means. Bảng RFM gốc, baseline và feature có cùng tập khách. Ngoại lệ được giữ; bỏ M>P99 chỉ là phân tích độ nhạy.

| Đầu ra | Nội dung | Mục đích |
|---|---|---|
| `data/processed/customer_rfm.csv` | R/F/M theo ngày, số đơn, GBP; ngày đầu/cuối và snapshot | Profiling và đối soát |
| `data/processed/customer_rfm_baseline.csv` | RFM gốc + điểm + mã + nhóm rule | Baseline để so sánh với clustering |
| `data/processed/customer_rfm_features.csv` | recency_z, log1p_frequency_z, log1p_monetary_z | Đầu vào mô hình |
| `data/processed/customer_rfm_review_flags.csv` | Cờ ngoại lệ và cancellation | Kiểm tra độ nhạy |
| `reports/rfm/baseline_profile.csv` | Quy mô và R/F/M trung vị theo nhóm | Diễn giải baseline |
| `reports/rfm/baseline_score_boundaries.csv` | Min/max quan sát và số khách từng mức điểm | Giải thích scoring |
| `models/rfm_feature_pipeline.joblib` | Log F/M + StandardScaler đã fit | Tái tạo feature theo snapshot |
| `reports/rfm/run_manifest.json` | Cấu hình, phiên bản, checksum và kết quả kiểm tra | Tái lập |

Các file feature có `comparison` chỉ phục vụ đối chiếu log/scaler. Chúng không thay thế feature chính. CustomerID luôn là khóa đối chiếu, không phải đặc trưng mô hình. Pipeline được fit trên snapshot này; việc chấm lại điểm theo thứ hạng ở snapshot mới sẽ cần tính lại phân phối.

**Giới hạn:** lịch sử chỉ thuộc một doanh nghiệp và một kỳ, số lần có cơ hội mua lại khác nhau giữa khách; Monetary chưa trừ hoàn trả; điểm/nhóm rule không chứng minh churn, CLV hoặc tác động marketing.
