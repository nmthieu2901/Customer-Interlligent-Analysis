**Độ nhạy ngoại lệ:**
- `exclude_p99` bỏ 44 khách (1.02%), tương ứng 32.16% giá trị mua ban đầu. Sau refit pipeline cùng loại, ARI so với nhãn mốc trên khách còn lại: K=2: 0.9205; K=3: 0.9336; K=8: 0.6457. Xem cặp fixed/refit để tách ảnh hưởng scaler.
- `exclude_known_candidate` bỏ 1 khách (0.02%), tương ứng 1.91% giá trị mua ban đầu. Sau refit pipeline cùng loại, ARI so với nhãn mốc trên khách còn lại: K=2: 1.0000; K=3: 1.0000; K=8: 0.9805. Xem cặp fixed/refit để tách ảnh hưởng scaler.

**Độ nhạy tiền xử lý (toàn bộ khách):**
- `raw_standard` — ARI với phương án chính: K=2: 0.0047; K=3: 0.4299; K=8: 0.3894. Không so silhouette của hai hệ khoảng cách như cùng một thang đánh giá.
- `log_all_standard` — ARI với phương án chính: K=2: 0.7741; K=3: 0.3106; K=8: 0.4066. Không so silhouette của hai hệ khoảng cách như cùng một thang đánh giá.
- `log_fm_robust` — ARI với phương án chính: K=2: 0.7494; K=3: 0.9449; K=8: 0.8068. Không so silhouette của hai hệ khoảng cách như cùng một thang đánh giá.
- **Đọc kỹ silhouette cao của raw K=2:** 0.8959 đi cùng cách chia 26 / 4,308 khách (cụm nhỏ chỉ 0.60%). Vì vậy giá trị này không tự chứng minh nhóm phù hợp mục tiêu kinh doanh. Log F/M vẫn là phương án chính để duyệt; xem profile trước khi đổi.

**PCA:** PC1 giữ 72.05%, PC2 giữ 21.60%; hình 2D giữ tổng 93.65% và bỏ 6.35% phương sai ở PC3. Metric phân cụm vẫn lấy trong không gian 3D chính.
- PC1 có hệ số R=-0.4831, log F=0.6241, log M=0.6141: phía PC1 lớn kết hợp mua gần đây hơn, thường xuyên và giá trị cao hơn theo chiều trục hiện tại. PC2 chịu hệ số R=0.8741; đây là tổ hợp feature chuẩn hoá, không phải số ngày hay GBP.

**Đối chiếu baseline rule (không phải nhãn đúng):**
- K=2: ARI=0.2313, NMI=0.3295; xem bảng hàng/cột để biết nhóm nào được tách/gộp.
- K=3: ARI=0.3990, NMI=0.4500; xem bảng hàng/cột để biết nhóm nào được tách/gộp.
- K=8: ARI=0.2572, NMI=0.4381; xem bảng hàng/cột để biết nhóm nào được tách/gộp.
- K=2, nhóm `Recent, high frequency` (889 khách) phân bổ: C0: 2 khách (0.22% nhóm rule; 0.08% cụm); C1: 887 khách (99.78% nhóm rule; 48.68% cụm).
- K=3, nhóm `Recent, high frequency` (889 khách) phân bổ: C0: 91 khách (10.24% nhóm rule; 4.49% cụm); C2: 798 khách (89.76% nhóm rule; 60.23% cụm).
- K=8, nhóm `Recent, high frequency` (889 khách) phân bổ: C1: 347 khách (39.03% nhóm rule; 39.57% cụm); C3: 14 khách (1.57% nhóm rule; 1.70% cụm); C4: 153 khách (17.21% nhóm rule; 93.29% cụm); C5: 375 khách (42.18% nhóm rule; 66.96% cụm).

**Quyết định đã duyệt:** người dùng chốt K=3 làm mô hình chính, giữ log1p(F/M) + StandardScaler, seed 42 và đầy đủ khách. K=2 phục vụ phân tích tổng quát; K=8 phục vụ phân tích chi tiết độc lập. K=4–7 giữ làm bằng chứng đối chiếu. Xem Phần 11 để lấy mô hình và bảng khách đã xuất. Việc diễn giải/đặt tên nhóm kinh doanh sẽ thực hiện ở phần tiếp theo.