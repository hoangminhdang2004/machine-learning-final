# Báo cáo học máy – bản LaTeX

Thư mục này là dự án độc lập. Tệp chính là main.tex. Các chương nằm trong chapters/, nội dung đầu báo cáo trong frontmatter/ và ảnh trong figures/. Các tệp ảnh đã được đóng gói; cần tải lên nguyên cây thư mục.

## Biên dịch trên máy cá nhân

Dùng TeX Live hoặc MiKTeX có XeLaTeX, Biber và các gói KOMA-Script, fontspec, polyglossia, amsmath, unicode-math, biblatex, biblatex-ieee, graphicx, caption, booktabs, hyperref và xurl. TeX Gyre cung cấp phông dự phòng và phông toán. Nếu máy có Times New Roman, phần chữ dùng Times New Roman. Nếu máy không có phông này, dự án dùng TeX Gyre Termes và ghi cảnh báo trong nhật ký LaTeX.

Mở terminal tại thư mục chứa main.tex, sau đó chạy:

~~~sh
xelatex -interaction=nonstopmode -halt-on-error main.tex
biber main
xelatex -interaction=nonstopmode -halt-on-error main.tex
xelatex -interaction=nonstopmode -halt-on-error main.tex
~~~

Lượt đầu tạo dữ liệu trích dẫn cho Biber. Hai lượt sau cập nhật tài liệu tham khảo, mục lục, danh mục hình, danh mục bảng và tham chiếu chéo. Có thể dùng lệnh latexmk -xelatex main.tex nếu môi trường có latexmk.

## Biên dịch trên Overleaf

Tạo dự án mới từ tệp nén của toàn bộ nội dung thư mục latex/, hoặc tải lên các tệp cùng các thư mục con. Đặt tệp chính là main.tex, chọn **XeLaTeX** trong phần thiết lập và biên dịch. Overleaf thường gọi Biber theo cấu hình của biblatex. Nếu trích dẫn còn dấu hỏi, chọn biên dịch lại từ đầu.

## Cập nhật nội dung

- Thay thông tin trường, khoa, họ tên, mã sinh viên, giảng viên và năm học trong frontmatter/titlepage.tex. Đối với bản Word, sửa các trường tương ứng trên trang bìa và cập nhật danh mục tự động bằng **Update Field** khi mở Word.
- Đặt ảnh mới trong figures/, dùng đường dẫn tương đối và cập nhật chú thích trong chương thích hợp. Giữ nhãn tham chiếu và các chỗ gọi hình đồng nhất sau khi sửa.
- Sửa bảng trực tiếp trong tệp chương và giữ thứ tự cột khớp dữ liệu gốc. Kiểm tra lại số liệu với bảng kết quả trước khi biên dịch.
- Thêm nguồn vào references.bib với khóa trích dẫn duy nhất, rồi trích dẫn khóa đó trong chương. Chạy lại Biber và các lượt XeLaTeX sau khi đổi nguồn.
