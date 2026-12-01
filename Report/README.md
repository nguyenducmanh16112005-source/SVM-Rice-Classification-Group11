# Báo cáo LaTeX — Nhóm 11, Đề tài 4

Bản nguồn được chuyển trực tiếp từ `Bao_cao_De_tai_4_SVM_cap_nhat.docx` (bản Word đã chốt, 39 trang). Nội dung, công thức, bảng số liệu và phân công lấy theo bản Word này. Không chạy lại hay thay đổi thực nghiệm. Bố cục, kiểu chữ và cách sắp xếp một số hình được điều chỉnh để phù hợp với XeLaTeX.

## Tệp trong thư mục

- `main.tex`: nguồn LaTeX chỉnh sửa được, gồm cả nội dung, công thức, bảng và tài liệu tham khảo.
- `figures/`: 15 ảnh lấy từ bản Word (logo, biểu đồ, ảnh phân đoạn và ảnh bao bì).
- `main.pdf`: PDF 39 trang được biên dịch từ `main.tex`.
- `README.md`: hướng dẫn biên dịch.

## Biên dịch trên Overleaf

1. Tạo dự án bằng New Project → Upload Project, chọn ZIP nguồn này (hoặc tạo dự án trống và tải nội dung thư mục lên).
2. Trong thiết lập dự án, chọn compiler **XeLaTeX** và main document `main.tex` (nếu ZIP tạo thư mục con, chọn đúng tệp trong thư mục đó).
3. Nhấn Recompile; mục lục và số trang có thể cần thêm lần biên dịch.

Nguồn sử dụng Noto Serif, Noto Sans và DejaVu Sans Mono. Nếu môi trường thiếu các font này, cần cài font tương ứng hoặc thay bằng font có hỗ trợ tiếng Việt. Không dùng pdfLaTeX.

## Biên dịch tại máy

Cài TeX Live/MiKTeX có XeLaTeX, các gói trong phần đầu `main.tex` và các font nêu trên. Mở terminal tại thư mục chứa `main.tex`:

```sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
```

## Đưa lên GitHub

Giải nén ZIP; tải thư mục `Bao_cao_LaTeX_Nhom11` (gồm `main.tex`, `figures/`, `main.pdf`, `README.md`) vào repository, giữ nguyên cấu trúc tương đối. Có thể đổi tên thư mục thành `report/` trước khi tải. Không cần thay đổi các notebook, CSV hoặc module SVM.

## Lưu ý

- Bảng phân công chính thức: Sơn A.1, A.4, B.2, C.1, D.3, D.4; Mạnh A.2, B.1, B.4, B.6, C.5, D.1, D.2; Nhật A.3, B.3, B.5, C.2, C.3, C.4, D.5. Đối chiếu `docs/AI_Disclosure.md` nếu GitHub chưa khớp.
- Bản PDF giữ nguyên nội dung về hạn chế dữ liệu, khai báo AI và các công việc chưa xác minh ở mục 6.2; việc biên dịch PDF không thay thế kiểm tra khả năng tái lập trên Colab hoặc quyền truy cập dữ liệu Drive.
