# Kế hoạch project

## V1
1. Data understanding và quality audit.
2. Cleaning có log và giữ nguyên raw.
3. EDA theo 8 câu hỏi trong eda_scope.md.
4. RFM và baseline rule-based.
5. Transform/scale, K-Means K=2..8, so sánh metrics, seeds, độ nhạy ngoại lệ.
6. Profiling bằng RFM gốc, khuyến nghị có cách đo, báo cáo và README.

Roadmap tham khảo: 5 tuần; không phải lịch bắt buộc. Cohort, market basket và AI Analyst thuộc mở rộng sau V1.

## Việc tiếp theo
- Notebook 01 đã chạy trên file người dùng cung cấp; kết quả và checksum ở reports/data_understanding/.
- Notebook 02 đã hoàn thành và chạy: quy tắc ở docs/cleaning_rules.md, code ở src/preprocessing.py, audit ở reports/data_cleaning/.
- Notebook 03 đã chạy đầy đủ phần kỹ thuật bước 1–9 và phần kiểm tra/xuất kết quả của bước 10. Có 17 bảng bằng chứng và 8 file hình; bước tác động cleaning chỉ có bảng.
- Đầu ra hiện tại ở reports/eda/ và reports/figures/. reports/eda_step01_05/ là bản chụp giai đoạn trước.
- Phần insight đã có 5 phát hiện định lượng (01–05), kèm bảng số liệu, nguồn bằng chứng theo hàng/cột, giả thuyết và giới hạn. Các ô insight trống đã được bỏ; chỉ giữ 5 insight hoàn chỉnh.
- Module 1 đã hoàn thành data understanding, cleaning, EDA và 5 insight.
- Module 2 đã hoàn thành: notebook 04 dùng snapshot 10/12/2011 cho 4.334 khách; chỉ dùng baseline 3 mức, percentile midrank giữ ties và rule mô tả đã được người dùng duyệt.
- Feature chính: R theo ngày, log1p(F/M), StandardScaler; giữ mọi khách và cờ ngoại lệ. Log cả R và RobustScaler là đối chiếu khi làm Module 3, chưa kết luận chất lượng clustering.
- Đầu ra chính: data/processed/customer_rfm.csv, customer_rfm_baseline.csv, customer_rfm_features.csv; pipeline fitted ở models/rfm_feature_pipeline.joblib; báo cáo ở reports/rfm/ và cấu hình ở docs/rfm_methodology.md. Mô hình/CSV khách hàng được loại khỏi Git.
- Module 3: notebook 05 triển khai Phần 1–11: đối soát đầu vào, K-Means K=2–8 và metrics trên đủ 4.334 khách; phân tích ba ứng viên K=2, 3, 8, sau đó người dùng chốt K=3 làm mô hình chính.
- Stability dùng 5 seed (7, 21, 42, 84, 123), n_init=20; ARI đủ 10 cặp/K. Hungarian matching căn ID về seed 42 chỉ phục vụ trình bày. Profiling dùng RFM gốc, có tỷ trọng khách/giá trị, Q1/Q3, cờ huỷ/P99 và rà soát cụm dưới 5%; profile qua seed cũng được lưu. Bằng chứng ở reports/segmentation/; mô hình và nhãn khách lưu local.
- Sensitivity tại seed 42, n_init=20 gồm 8 kịch bản/K: mốc chính, raw StandardScaler, log R/F/M StandardScaler, log F/M RobustScaler, bỏ khách M>P99 với scaler cố định/refit và bỏ cờ huỷ đối ứng đã biết với scaler cố định/refit. ARI chỉ so trên cùng khách còn lại; metric nội bộ khác không gian không được dùng như cùng thang đánh giá. Dữ liệu/pipeline chính giữ nguyên.
- PCA fit một lần trên X chính, giữ 3 thành phần để kiểm tra và chỉ chiếu PC1/PC2 lên hình; K-Means và metrics vẫn trong 3D. Đối chiếu baseline giữ điểm 3 mức và 5 nhóm rule đã duyệt, xuất bảng số khách/% hàng/% cột cùng ARI/NMI; baseline không phải ground truth.
- Đã chốt K=3 theo quyết định người dùng ngày 08/12/2026; giữ seed 42, n_init=20, R gốc + log1p(F/M) + StandardScaler và toàn bộ khách. Xuất customer_segments.csv, final_cluster_profiles.csv và gói preprocessing/model rfm_kmeans_final.joblib; kiểm tra reload dự đoán khớp nhãn gốc.
- K=2 phục vụ phân tích tổng quát; K=8 phân tích chi tiết độc lập và đọc kèm độ nhạy; K=4–7 giữ làm bằng chứng thực nghiệm. Các nghiệm K không được coi là các tầng phân cấp. Quyết định ở reports/segmentation/final_model_selection.json, phân vai ở k_analysis_roles.csv.
- Phần 12 đã ghi nhận tên và 9 hành động được người dùng duyệt cho K=3: nhóm 0 là Nhóm khách hàng thỉnh thoảng mua hàng; nhóm 1 là Nhóm khách hàng lâu chưa quay lại; nhóm 2 là Khách có nhu cầu mua hàng thường xuyên và giá trị cao. Bảng khách/profile có segment_name; định nghĩa ở segment_definitions.json, hành động ở segment_actions.csv và mapping đi kèm gói mô hình. Nhãn khách và mô hình giữ nguyên.
- Hành động nhóm 0: gợi ý sản phẩm liên quan từ lịch sử mua, nhắc mua lại theo ngày hết hạn, quảng bá sản phẩm mới. Nhóm 1: quảng bá sản phẩm, offer cho khách quay lại sau lâu ngày, khảo sát lý do ngừng mua để cải thiện chất lượng. Nhóm 2: voucher theo giá trị đơn, chăm sóc ưu tiên, chương trình ưu đãi.
- Nhắc mua lại theo hạn dùng cần dữ liệu hạn dùng sản phẩm/lô và mốc tính hạn; nếu dùng chu kỳ sử dụng thì chỉ là ước tính ngày cần mua lại. Chưa tự suy ra ngày hết hạn từ ngày mua. Các hành động là đề xuất đã duyệt, chưa triển khai chiến dịch hoặc xác nhận hiệu quả; tham số voucher, ngân sách và thiết kế đo lường là công việc triển khai sau.
- Notebook 06 chưa được triển khai.
- Khi EDA, dùng đúng phạm vi sales/customer; phân tích top sản phẩm chỉ lấy line_type merchandise; tổng giá trị mua gồm shipping/voucher và chưa trừ hoàn trả.
- Ngày tải và lịch sử tải chưa được cung cấp; không tự suy diễn từ thời gian sửa file.

## Deliverables V1
6 notebooks; data dictionary; cleaning log; customer_rfm.csv; customer_segments.csv; bảng so sánh K; pipeline lưu kèm preprocessing; báo cáo có >= 5 insight; README tiếng Anh và biểu đồ.
