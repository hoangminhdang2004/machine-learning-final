# Trình bày đồ án Học máy

`main.tex` là tệp nguồn Beamer, `main.pdf` là bản trình chiếu. Bộ 24 slide được thiết kế cho khoảng 15–20 phút. Tệp mẫu gốc `Cuoikitinhtoansongsong.tex` được giữ nguyên.

## Biên dịch

Dùng pdfLaTeX từ TeX Live hoặc MacTeX cùng các gói Beamer, VnTeX (gói `vntex`), PGF/TikZ, tcolorbox (thư viện skins), tikzfill, booktabs, amsmath và colortbl. Mở terminal trong thư mục `presentation/` và chạy:

~~~sh
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
~~~

Khi thiếu latexmk, chạy pdfLaTeX hai lượt:

~~~sh
pdflatex -interaction=nonstopmode -halt-on-error main.tex
pdflatex -interaction=nonstopmode -halt-on-error main.tex
~~~

Tài liệu tham khảo dùng môi trường thư mục nội bộ của LaTeX. Các lượt biên dịch cập nhật trích dẫn, mục lục và tổng số khung. Dự án biên dịch với tài nguyên cục bộ trong `figures/`, không cần Python hoặc shell escape.

## VS Code và Overleaf

Trong VS Code mở `main.tex` và chọn công thức dựng **latexmk (pdfLaTeX)** của LaTeX Workshop. Tệp có chỉ thị động cơ pdfLaTeX ở đầu. Trên Overleaf, tải `main.tex` cùng nguyên thư mục `figures/`, đặt tệp chính là `main.tex` và chọn **pdfLaTeX**. Tệp mẫu về tính toán song song là bản tham chiếu, không thuộc cây nhập của bản trình chiếu mới.

## Mẫu, thông tin bìa và số liệu

- Bản trình chiếu giữ Madrid mặc định 4:3, tông nền kem và tiêu đề xanh navy, khối bo góc, bảng tiêu đề xanh, thanh điều hướng và chân trang ba ô có số khung. Hộp thông tin xanh lá trên bìa được điều chỉnh cho đồ án cá nhân. Chữ tiếng Việt dùng gói `vietnam` UTF-8 của mẫu, thuộc VnTeX. Kiểu nghiêng T5 của chữ sans dùng biến thể slanted có sẵn. Tùy chọn bảng của xcolor được truyền trước khi Beamer nạp gói để tránh xung đột. Những cấu hình mã minh họa của mẫu không được nạp vào bản mới.
- Tên trường, sinh viên, mã sinh viên, giảng viên, năm học và logo lấy từ bìa LaTeX đã điền trong báo cáo. Bản Word còn các chỗ điền thông tin. Danh sách ba người trong mẫu gốc là thông tin của bài nhóm khác. Bìa trình chiếu còn một chỗ điền `[Khoa hoặc bộ môn]`. Có thể sửa tại phần khai báo đầu `main.tex`.
- Sáu tệp hình thực nghiệm được chép nguyên từ `results/figures/`. Bản đồ nhiệt phân loại dùng toàn bộ 27 giá trị Macro F1 xác thực từ `classification_comparison.csv`. Ma trận SVM gốc và biểu đồ bỏ biến được dựng từ hai bảng bổ sung `audit_svm_height_weight_*.csv`. Slide hồi quy phóng vùng KNN–PCA trong hình gốc. Logo được chép từ báo cáo LaTeX. Các sơ đồ TikZ mô tả quy trình đã thực hiện.
- Các bảng đối chiếu với CSV trong `results/tables/`, diễn giải dựa trên báo cáo và `FINAL_AUDIT.md`. Chữ “xác thực” chỉ tập giữ lại đã dùng để báo cáo kết quả, chưa phải kiểm thử độc lập.
