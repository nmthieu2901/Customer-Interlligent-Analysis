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
- Module 1 đã hoàn thành data understanding, cleaning, EDA và 5 insight; hướng tiếp theo là Module 2 — RFM & Feature Engineering khi người dùng yêu cầu.
- Notebook 04–06 chưa được triển khai.
- Khi EDA, dùng đúng phạm vi sales/customer; phân tích top sản phẩm chỉ lấy line_type merchandise; tổng giá trị mua gồm shipping/voucher và chưa trừ hoàn trả.
- Ngày tải và lịch sử tải chưa được cung cấp; không tự suy diễn từ thời gian sửa file.

## Deliverables V1
6 notebooks; data dictionary; cleaning log; customer_rfm.csv; customer_segments.csv; bảng so sánh K; pipeline lưu kèm preprocessing; báo cáo có >= 5 insight; README tiếng Anh và biểu đồ.
