# SVM — Phân loại giống gạo Việt Nam từ ảnh hạt

**Đề tài 4 | Nhóm 11 | Học máy cơ bản | Đại học Giao thông Vận tải**  
Lớp CNTTVA1 – K64 · Giảng viên: TS. Phạm Văn Khánh

## Mục tiêu
Cài đặt SVM/SMO bằng NumPy với ba hàm nhân (Linear, Polynomial, RBF), kiểm chứng thuật toán, giải các bài tập lý thuyết/thực nghiệm và phân loại năm nhãn gạo từ ảnh hạt. So sánh với k-NN và Logistic Regression; đánh giá theo phiên và thiết bị, tránh chia ngẫu nhiên các hạt cùng ảnh.

## Kết quả chính
- 90 ảnh thu thập, 89 ảnh dùng phân tích; 8.522 vùng hạt được xác định là hạt nguyên; 31 đặc trưng (7 hình thái, 18 màu sắc, 6 GLCM).
- A.4: 15/15 phép đối chiếu tập vector hỗ trợ với LIBSVM trùng khớp trên dữ liệu thử.
- D.4: kiểm định chéo lồng nhau theo phiên; 3 fold ngoài × 5 mô hình, 102 fit vòng trong. SVM Polynomial: Accuracy 61,05% ± 17,86%; F1-macro 58,01% ± 20,75% (trung bình ± độ lệch chuẩn mẫu theo phiên).
- D.5: 5 ma trận nhầm lẫn, 12 phép thử thiết bị, 12 fold khảo sát đặc trưng và 75 fold-lần chạy bổ sung. F1-macro khi đổi thiết bị M1→M2: 40,98%; M2→M1: 46,25%.

![So sánh F1-macro D.4](results/D4/D4_so_sanh_F1.png)

Kết quả không chứng minh mô hình có thể xác thực giống gạo thương mại. Chênh lệch giữa các mô hình nhỏ, biến động giữa phiên lớn; dữ liệu cầm tay, ánh sáng không đồng nhất và ảnh nén/cắt là các hạn chế. Năm lần lấy mẫu bổ sung vẫn dùng cùng ba phiên kiểm tra.

## Cấu trúc kho
| Thư mục | Nội dung |
|---|---|
| `src/` | Module SVM tự cài đặt |
| `notebooks/` | Sáu notebook A, C, D.1–D.5 |
| `data/` | Metadata, danh sách đặc trưng, CSV đặc trưng, đối chiếu D.2 |
| `results/` | CSV và biểu đồ thực nghiệm lưu sẵn |
| `docs/` | Datasheet, Model Card, khai báo AI, ảnh bao bì |
| `scripts/` | Kiểm tra kết quả và ghi phiên bản môi trường |

## Tái lập bằng Google Colab (CPU)
1. Tải notebook cần chạy từ `notebooks/`, mở bằng Colab.
2. Phần A chạy độc lập: `Phan_A_SVM_SMO.ipynb`. Phần C chạy độc lập: `Phan_C_Bai_tap_SVM.ipynb` (cần kết nối Drive để lưu kết quả).
3. Để tái lập từ ảnh: xin quyền truy cập hai ZIP gốc từ nhóm (xem [data/README.md](data/README.md)). Giải nén thành `MyDrive/Ảnh gạo máy mạnh` và `MyDrive/Ảnh gạo máy bố`, giữ cấu trúc thư mục như ZIP; chạy `Buoc0_3_sap_xep_doc_thuoc_tach_hat.ipynb` từ đầu. Chỉnh đường dẫn nếu cần. Không bỏ qua cell khai báo hàm. Kiểm tra đủ 90 ảnh, 89 ảnh phân tích. Chạy `Buoc4_D3_trich_dac_trung.ipynb` để tạo CSV.
4. Nếu chỉ chạy D.4–D.5, không cần hai ZIP ảnh hoặc chạy D.2–D.3: sao chép `data/dac_trung_hat.csv` và `data/danh_sach_dac_trung.csv` vào `MyDrive/du_lieu_gao/ket_qua/`.
5. Chạy `Buoc5_D4_huan_luyen.ipynb` rồi `Buoc6_D5_danh_gia.ipynb`. D.4 lưu vào `ket_qua/D4/`, D.5 vào `ket_qua/D5/`; C lưu vào `ket_qua/Phan_C/` trên Drive.
6. So sánh với CSV trong `results/`. Giữ seed theo notebook; thời gian đo có thể khác giữa môi trường.

Các notebook A, C, D.4, D.5 đã chứa mã thuật toán cần dùng. Khi sửa module, phải đồng bộ các bản nhúng trong notebook. `requirements.txt` liệt kê phụ thuộc, chưa khóa phiên bản phiên Colab thực tế. Lưu môi trường Colab bằng `!pip freeze > /content/drive/MyDrive/du_lieu_gao/requirements_colab.txt`.

## Kiểm tra hồ sơ lưu sẵn (không huấn luyện lại)
```bash
python -m pip install -r requirements.txt
python scripts/verify_results.py
python scripts/ghi_moi_truong.py
```
Kết quả lưu sẵn là bản tham chiếu từ các lần thực nghiệm trước; chưa thay bằng CSV từ Drive của nhóm. Kiểm tra này không thay thế kiểm chứng thuật toán, mask hay hội tụ khi chạy lại.

## Tài liệu và trách nhiệm
- [Datasheet](docs/Datasheet.md)
- [Model Card](docs/Model_Card.md)
- [Khai báo AI và phân công](docs/AI_Disclosure.md)

## Bộ dữ liệu ảnh gốc

Bộ dữ liệu được lưu trữ trên Google Drive:

[Download Dataset_Gao_Nhom11](https://drive.google.com/drive/folders/1WeOMEA50YjbC5U664Cpjxi6EaPbN8glY?usp=sharing)

Thông tin bộ dữ liệu:
- 90 ảnh thu thập từ 5 giống gạo.
- 45 ảnh từ Redmi Note 12 Turbo (M1).
- 45 ảnh từ Samsung Galaxy A26 (M2).
- 3 phiên chụp: sáng, chiều và tối.
- 5 ảnh bao bì minh chứng nhãn thương mại.
- 89 ảnh được giữ lại sau bước kiểm tra trùng lặp.
- 8.522 mẫu hạt sau phân đoạn, mỗi mẫu gồm 31 đặc trưng.

Dữ liệu phục vụ mục đích học tập và nghiên cứu.
Người sử dụng cần được nhóm cấp quyền truy cập.

Sau khi tải dữ liệu, thực hiện theo hướng dẫn tái lập
và cấu hình đường dẫn trong các notebook.
