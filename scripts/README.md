# Tái lập

Chạy từ thư mục gốc kho, dùng CPU. Tạo môi trường ảo Python, cài `requirements.txt` hoặc thử `requirements_audit.txt` với Python 3.13 (các phiên bản kiểm thử cục bộ, không phải freeze Colab; có thể phụ thuộc nền tảng). 

```sh
python scripts/verify_results.py
python scripts/reproduce.py --out ../replay_csv
python scripts/reproduce.py --out ../replay_images --raw-dir /path/to/raw
```

Lượt đầu kiểm tra CSV lưu sẵn; lượt thứ hai chạy A/C/D4/D5 từ CSV đặc trưng có sẵn; lượt thứ ba tái lập thêm từ ảnh. `--out` phải là thư mục chưa tồn tại. Có thể chọn `--stages A C` hoặc `--stages D4 D5`; D3 cần D2, D5 cần D4. Script đọc mã cell gốc theo thứ tự, thay đường dẫn và bỏ hai cell xem ảnh D2 (không ảnh hưởng tính toán), không chỉnh thuật toán. Phân đoạn và kiểm tra trùng lặp toàn bộ ảnh có thể tốn nhiều tài nguyên; giữ nguồn ảnh nguyên trạng. Kết quả mới ở thư mục --out: A ở gốc, C trong Phan_C_ket_qua, D trong du_lieu_gao/ket_qua. So sánh các chỉ số và dự đoán, không đòi hỏi thời gian fit trùng tuyệt đối. Không ghi đè results/ hoặc báo cáo.

Colab: chạy các notebook trực tiếp theo README gốc; lưu `!pip freeze > /content/drive/MyDrive/du_lieu_gao/requirements_colab.txt`. Không coi requirements_audit.txt là môi trường Colab.

Đối chiếu tự động 32 CSV kết quả: `python scripts/compare_replay.py --out ../replay_csv`. Nếu chạy các stage chọn lọc, script sẽ báo các bảng thiếu. Với CSV Colab, sắp xếp theo đường dẫn được mô tả trong help và README; giữ thứ tự hàng gốc.
