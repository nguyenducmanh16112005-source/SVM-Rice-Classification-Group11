# Datasheet — Ảnh hạt gạo (Nhóm 11)

## Nguồn và nhãn
Gạo được mua tại cửa hàng bán gạo ở chợ; nhãn theo tên thương mại khi thu mua. Ảnh bao bì do nhóm cung cấp, không phải kiểm định giống độc lập; chưa có mã lô hoặc chứng nhận nguồn gốc.

| Nhãn | Số vùng hạt | Thông tin nhìn thấy trên bao bì | Minh chứng |
|---|---:|---|---|
| BACTHOM | 1800 | Bắc Thơm – Gạo Ngon Hải Hậu | [Ảnh](bao_bi/BACTHOM.jpg) |
| DAITHOM8 | 1504 | Gạo Đài Thơm (phần dưới bị cắt) | [Ảnh](bao_bi/DAITHOM8.jpg) |
| JAPONICA | 1749 | Long Phát – Gạo Nhật Japonica | [Ảnh](bao_bi/JAPONICA.jpg) |
| KHANGDAN | 1676 | Gạo Khang Dân | [Ảnh](bao_bi/KHANGDAN.jpg) |
| SENGCU | 1793 | Gạo Séng Cù Mường Khương – Đặc sản Lào Cai | [Ảnh](bao_bi/SENGCU.jpg) |

## Thu nhận
90 ảnh, 5 nhãn × 3 phiên × 2 máy × 3 lượt. M1 Redmi Note 12 Turbo, M2 Samsung Galaxy A26. Chụp trong nhà, cầm tay, nền tương phản tối và thước milimét. P1 tối 27/11/2026 dùng đèn điện; P2 sáng và P3 chiều 28/11/2026 có chút nắng. Điều kiện không đáp ứng hoàn toàn yêu cầu giá cố định/ánh sáng khuếch tán. P1 M1 ảnh cắt/xoay; P2–P3 M1 ảnh gốc 4624×2080; M2 ảnh nén Zalo 960×1280.

## Tiền xử lý và giới hạn
Đổi tên, hiệu chuẩn thước bằng FFT, Otsu, hình thái học, watershed, loại vùng nghi gãy/dính; 7 hình thái, 18 màu, 6 GLCM. Loại JAPONICA_P1_M1_02 do trùng một phần; giữ hai cặp Khang Dân trùng một phần cùng phiên/máy. 89 ảnh, 8.522 vùng hạt nguyên theo thuật toán, không chắc là 8.522 hạt vật lý độc lập. Không có ground truth mask. Chia theo phiên, không đưa cột định danh vào đặc trưng. Ánh sáng, nén ảnh, sai nhãn tiềm ẩn và ít phiên hạn chế tổng quát hóa.

## Quyền và sử dụng
Dùng cho học tập/nghiên cứu theo quyền của nhóm. Chưa có giấy phép công bố công khai; rà soát EXIF trước khi chia sẻ ảnh nguồn. Ảnh bao bì trong kho là bản JPEG giữ tỷ lệ, bỏ metadata ảnh; không dùng làm đầu vào huấn luyện. Liên hệ: qua chủ repository Nhóm 11. Không sử dụng dữ liệu để chứng nhận giống hay nguồn gốc pháp lý.
