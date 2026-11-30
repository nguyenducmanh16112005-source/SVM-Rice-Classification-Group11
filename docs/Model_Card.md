# Thẻ mô hình — SVM Polynomial OvO (D.4)

- Định danh: học mô hình SMO NumPy + OvO, 10 bộ nhị phân; StandardScaler khớp trên train; 31 đặc trưng thủ công, năm nhãn. Chưa có mô hình cuối fit toàn bộ dữ liệu hoặc hiệu chuẩn xác suất trên gạo.
- Mục đích: nghiên cứu, sàng lọc sơ bộ với ảnh đã chuẩn hóa và năm lớp đã biết. Không xác minh giống pháp lý, không áp dụng cho gạo ngoài lớp, không có cơ chế từ chối đã kiểm chứng.
- Dữ liệu đánh giá: 8.522 vùng hạt, 89 ảnh, ba phiên, hai nguồn thiết bị. Nested CV theo phiên, tối ưu siêu tham số ở vòng trong. Không sử dụng test để chọn tham số.
- Accuracy trung bình 61,05% ± 17,86%; F1-macro 58,01% ± 20,75% (ba fold ngoài). Chọn họ mô hình để phân tích dựa trên kết quả D.4 chỉ mang tính khám phá, không phải đánh giá độc lập của quy trình chọn họ mô hình.
- F1 gộp Gạo Nhật 88,77%; Đài Thơm 8 48,17%. F1 đổi thiết bị M1→M2 40,98%, M2→M1 46,25%. Năm lần lấy mẫu ảnh train bổ sung dùng cùng ba phiên test.
- Giới hạn: ảnh cắt/nén, thiếu kiểm định giống độc lập, ít phiên, điều kiện chụp và thiết bị đồng thời thay đổi, ảnh trùng một phần cùng phiên, đặc trưng GLCM nhạy chất lượng ảnh. Không suy ra nguyên nhân riêng của phần cứng. Cần thêm dữ liệu được xác nhận nguồn, tập test độc lập và hiệu chuẩn trước khi triển khai.
- Tác giả/liên hệ: Nhóm 11, Đề tài 4, lớp CNTTVA1 – K64; liên hệ qua chủ repository. Mã nguồn và số liệu lưu trong hồ sơ kèm theo.

- Điều kiện thu nhận thực tế: cầm tay trong nhà, P1 dùng đèn điện, P2/P3 có chút nắng; M1 Redmi Note 12 Turbo, M2 Samsung Galaxy A26. Nhãn thương mại có ảnh bao bì nhưng chưa được kiểm định độc lập.
