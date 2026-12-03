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
| `scripts/` | Kiểm tra kết quả, chạy tái lập và ghi môi trường |
| `Report/` | [PDF chính thức](Report/main.pdf), XeLaTeX và hình ảnh |

## Tái lập bằng Google Colab (CPU)
1. Tải notebook cần chạy từ `notebooks/`, mở bằng Colab.
2. Phần A chạy độc lập: `Phan_A_SVM_SMO.ipynb`. Phần C chạy độc lập: `Phan_C_Bai_tap_SVM.ipynb` (cần kết nối Drive để lưu kết quả).
3. Để tái lập từ ảnh: xin quyền truy cập hai ZIP gốc từ nhóm (xem [data/README.md](data/README.md)). Giải nén thành `MyDrive/Ảnh gạo máy mạnh` và `MyDrive/Ảnh gạo máy bố`, giữ cấu trúc thư mục như ZIP; chạy `Buoc0_3_sap_xep_doc_thuoc_tach_hat.ipynb` từ đầu. Chỉnh đường dẫn nếu cần. Không bỏ qua cell khai báo hàm. Kiểm tra đủ 90 ảnh, 89 ảnh phân tích. Chạy `Buoc4_D3_trich_dac_trung.ipynb` để tạo CSV.
4. Nếu chỉ chạy D.4–D.5, không cần hai ZIP ảnh hoặc chạy D.2–D.3: sao chép `data/dac_trung_hat.csv` và `data/danh_sach_dac_trung.csv` vào `MyDrive/du_lieu_gao/ket_qua/`.
5. Chạy `Buoc5_D4_huan_luyen.ipynb` rồi `Buoc6_D5_danh_gia.ipynb`. D.4 lưu vào `ket_qua/D4/`, D.5 vào `ket_qua/D5/`; C lưu vào `ket_qua/Phan_C/` trên Drive.
6. So sánh với CSV trong `results/`. Giữ seed theo notebook; thời gian đo có thể khác giữa môi trường.

Các notebook A, C, D.4, D.5 đã chứa mã thuật toán cần dùng. Khi sửa module, phải đồng bộ các bản nhúng trong notebook. `requirements.txt` liệt kê các thư viện cần thiết.
`requirements_colab.txt` ghi nhận phiên bản thư viện
trên Google Colab tại thời điểm kiểm tra cuối cùng.
`requirements_audit.txt` ghi nhận phiên bản thư viện
trong môi trường kiểm thử tái lập cục bộ.

## Kiểm tra hồ sơ lưu sẵn (không huấn luyện lại)
```bash
python -m pip install -r requirements.txt
python scripts/verify_results.py
python scripts/ghi_moi_truong.py
```
Kết quả lưu sẵn là bản tham chiếu từ các lần thực nghiệm trước; đã kiểm tra tái lập cục bộ A/C/D4/D5, chưa thay bằng CSV từ Drive của nhóm. Kiểm tra này không thay thế kiểm chứng thuật toán, mask hay hội tụ khi chạy lại.

## Tài liệu và trách nhiệm
- [Datasheet](docs/Datasheet.md)
- [Model Card](docs/Model_Card.md)
- [Khai báo AI và phân công](docs/AI_Disclosure.md)

Báo cáo Word đã chốt, PDF XeLaTeX 39 trang ở [Report/main.pdf](Report/main.pdf). Dữ liệu ảnh gốc nộp riêng hoặc chia sẻ Drive theo quyền được nhóm xác nhận; không có giấy phép công bố công khai. Kho được để Private trong giai đoạn hoàn thiện và đã chuyển sang Public khi chuẩn bị nộp bài. Việc công khai kho không đồng nghĩa với cấp giấy phép phân phối ảnh gốc.

## Dữ liệu và chạy tái lập cục bộ
- [Dữ liệu ảnh nguồn trên Drive](https://drive.google.com/drive/folders/1WeOMEA50YjbC5U664Cpjxi6EaPbN8glY?usp=sharing) (cần quyền truy cập).
- Chạy lại A, C, D.4, D.5 từ CSV trong kho (CPU): `python scripts/reproduce.py --out ../replay_csv`.
- Chạy từ ảnh gốc: `python scripts/reproduce.py --out ../replay_images --raw-dir /duong/dan/thu_muc_chua_hai_zip` (đổi đường dẫn thực tế). Script chuyển đường dẫn Colab sang thư mục tạm/đích, không đổi thuật toán, không ghi đè CSV tham chiếu. Xem `scripts/README.md`.
- Phiên bản kiểm thử cục bộ: `requirements_audit.txt` (không phải phiên bản Colab thực tế).

Đối chiếu đầu ra mới: `python scripts/compare_replay.py --out ../replay_csv` (bỏ qua thời gian đo).


## Kết quả đối chiếu Google Colab

Đối chiếu ngày 01/12/2026:
- 8.522 mẫu và 31 đặc trưng khớp trong dung sai số học.
- Siêu tham số được chọn ở D.4 trùng khớp.
- 42.587/42.610 dự đoán ngoài mẫu trùng khớp (99,946%).
- SVM Polynomial trên Colab đạt Accuracy 61,06%
  và F1-macro 58,02%.
- Một số chỉ số D.5 có sai khác nhỏ.
- Thời gian huấn luyện C.5 thay đổi theo môi trường.

Giữ nguyên CSV tham chiếu đã sử dụng trong báo cáo.
Kết quả đối chiếu không làm thay đổi kết luận chính
của thực nghiệm.
