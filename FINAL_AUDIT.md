# Kiểm toán cuối kỳ dự án phân loại mức độ béo phì

## Kết luận

**Sẵn sàng viết báo cáo học phần.** Các thí nghiệm bao phủ yêu cầu được cung cấp. Báo cáo cần trình bày độ chính xác của cấu hình dẫn đầu như kết quả validation trên bộ dữ liệu UCI đã cân bằng bằng SMOTE. Kết quả của thí nghiệm bỏ biến cho thấy mức độ phụ thuộc vào hai đầu vào tham gia cách xây dựng nhãn.

## Danh sách kiểm tra

| Hạng mục | Kết quả kiểm toán | Bằng chứng |
| --- | --- | --- |
| Khám phá dữ liệu và tiền xử lý | Đạt | Notebook 01–02, SHA-256 dữ liệu gốc, thống kê ô thiếu, dòng trùng và phân bố lớp |
| Hai phương pháp giảm chiều | Đạt | PCA và LDA trong notebook 03; phương sai PCA và hình chiếu validation |
| Phân cụm và đánh giá | Đạt | K-Means và GMM ở k = 3, 5, 7, 9; Silhouette, Davies–Bouldin, Calinski–Harabasz, ARI và NMI |
| Ba họ phương pháp phân loại | Đạt theo yêu cầu đã cung cấp | KNN dựa vào láng giềng, Logistic Regression là mô hình tuyến tính, SVM RBF là mô hình biên với kernel |
| So sánh đặc trưng gốc, PCA và LDA trên ba tỷ lệ | Đạt | 27 cấu hình, 27 ma trận nhầm lẫn và báo cáo theo lớp trong notebook 05 |
| Hai phương pháp hồi quy và so sánh số chiều | Đạt | Linear Regression và KNN Regressor, mỗi mô hình dùng 31 chiều gốc và 10 chiều PCA |
| Hình giá trị đích và giá trị dự đoán | Đạt | Bốn ô scatter, cùng đường tham chiếu y = x, trong notebook 06 |
| Quá khớp và điều chuẩn | Đạt | So sánh Macro F1 train–validation; CV thử C, gamma và thông số láng giềng |
| Thí nghiệm bỏ Height và Weight | Đạt | Ba tệp đầu ra bổ sung và lệnh tái lập bên dưới |

Không phát hiện mục thực nghiệm bắt buộc nào còn thiếu trong danh sách được cung cấp. Nếu đề cương của giảng viên quy định mã nhóm riêng, cần đối chiếu tên nhóm với ba họ thuật toán trong bảng.

## Kiểm tra kỹ thuật và tái lập

- Đã đọc 6 notebook, 9 tệp Python ban đầu, README và danh sách phụ thuộc. Đã kiểm tra cú pháp và cấu trúc notebook, số lần chạy ô mã, cùng đầu ra nhúng. Phiên bản thư viện trong môi trường kiểm toán khớp 9 mục đã ghim trong `requirements.txt`. `pip check` không phát hiện xung đột trong môi trường này.
- Đã chạy lại mã của sáu notebook trong thư mục tạm. Cả 17 CSV được đối chiếu với kết quả lưu trong dự án với sai số tuyệt đối 10⁻¹⁰ và sai số tương đối 10⁻⁷. Cả 13 PNG khớp từng pixel với ảnh tái tạo và khớp dữ liệu ảnh nhúng trong notebook.
- Đường dẫn dữ liệu và đầu ra được suy ra từ vị trí dự án. Notebook hỗ trợ thư mục làm việc là thư mục gốc hoặc `notebooks/`. Seed 42 được dùng cho phép chia phân tầng ngoài, CV phân tầng, phép chia hồi quy và các bộ ước lượng có tham số seed. README ghi môi trường Python 3.14.7 và lệnh chạy. Kiểm toán dùng môi trường sẵn có.
- SHA-256 của dữ liệu gốc, notebook, mã nguồn ban đầu, README, danh sách phụ thuộc, ảnh và bảng thí nghiệm cũ khớp trước và sau lượt kiểm toán.

## Kết quả đã đối chiếu

### Dữ liệu và giảm chiều

CSV có 2.111 dòng × 17 cột, 0 ô thiếu và 24 dòng trùng hoàn toàn. Sau khi khử trùng còn 2.087 dòng. Kích thước dưới đây tính theo các tập đầu vào sau khi chia và mã hóa.

| Tỷ lệ train–validation | Mẫu train | Mẫu validation | Cột sau mã hóa | Số lớp ở mỗi tập |
| --- | ---: | ---: | ---: | ---: |
| 80:20 | 1.669 | 418 | 31 | 7 |
| 70:30 | 1.460 | 627 | 31 | 7 |
| 60:40 | 1.252 | 835 | 31 | 7 |

Kích thước validation được làm tròn lên theo `test_size`; do đó tỷ lệ thực tế có sai khác nhỏ so với tỷ lệ danh nghĩa. Hai tập trong mỗi phép chia rời nhau theo chỉ số dòng và đều có đủ bảy lớp. Các ma trận sau tiền xử lý đều hữu hạn. [Tóm tắt phép chia](results/tables/preprocessing_splits.csv)

Với tỷ lệ 60:40, PCA dùng 2, 6, 10 và 15 thành phần lần lượt giải thích 35,12%, 73,73%, 91,00% và 98,11% phương sai trên train. Mười thành phần là mức đầu tiên đạt ngưỡng 90%. LDA có 6 chiều, phù hợp giới hạn số lớp trừ một trong trường hợp này. [Bảng phương sai tích lũy](results/tables/pca_explained_variance.csv) · [Hình chiếu PCA và LDA](results/figures/reduction_validation_projections.png)

### Phân cụm

| Mô hình | k | Silhouette | Davies–Bouldin | Calinski–Harabasz | ARI | NMI |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| K-Means | 3 | 0,1233 | 2,1980 | 111,19 | 0,0838 | 0,1464 |
| K-Means | 5 | 0,1322 | 2,0627 | 98,14 | 0,2080 | 0,2948 |
| K-Means | 7 | 0,1442 | 1,9361 | 91,20 | 0,2759 | 0,3408 |
| K-Means | 9 | 0,1346 | 1,9151 | 79,36 | 0,1765 | 0,2966 |
| GMM | 3 | 0,0973 | 5,9671 | 35,80 | 0,1043 | 0,1924 |
| GMM | 5 | 0,0530 | 4,6300 | 36,11 | 0,2407 | 0,3891 |
| GMM | 7 | 0,0597 | 4,0950 | 33,56 | 0,2334 | 0,3475 |
| GMM | 9 | 0,0367 | 3,8164 | 25,39 | 0,2794 | 0,3750 |

Silhouette nằm trong khoảng 0,0367–0,1442 và ARI trong khoảng 0,0838–0,2794. Các điểm này cho thấy cụm tách yếu theo đặc trưng đã mã hóa và mức đồng thuận theo cặp với các nhãn béo phì còn thấp. K-Means k = 7 dẫn đầu theo Silhouette, GMM k = 9 theo ARI và GMM k = 5 theo NMI. Kết quả giữa các tiêu chí khác nhau vì chúng đo cấu trúc cụm và mức tương đồng với nhãn từ các góc độ khác nhau. [Bảng đầy đủ](results/tables/clustering_validation_metrics.csv) · [Hình chiếu các cụm k = 7](results/figures/clustering_pca_k7.png)

### Phân loại

Bảng liệt kê cấu hình có Macro F1 validation cao nhất trong từng tỷ lệ. So sánh giữa biểu diễn hoặc mô hình nên ưu tiên trong cùng tỷ lệ, nơi các cấu hình dùng chung các dòng validation.

| Tỷ lệ | Cấu hình dẫn đầu | Accuracy | Macro Precision | Macro Recall | Macro F1 | Weighted F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| 80:20 | SVM · Gốc | 0,9498 | 0,9478 | 0,9476 | 0,9471 | 0,9493 |
| 70:30 | Logistic Regression · Gốc | 0,9426 | 0,9416 | 0,9415 | 0,9413 | 0,9424 |
| 60:40 | SVM · Gốc | 0,9461 | 0,9437 | 0,9439 | 0,9438 | 0,9462 |

Trên 80:20, SVM RBF gốc dùng `C=30` và `gamma="scale"`. Macro F1 CV là 0,9293, Macro F1 train là 1,0000 và chênh lệch train–validation là 0,0529. Chênh lệch lớn nhất là 0,1923 ở KNN–PCA trên 60:40, với `k=3` và trọng số theo khoảng cách. Đây là bằng chứng về mức phù hợp với dữ liệu huấn luyện cao hơn dữ liệu giữ lại. Các thí nghiệm đã thử C cho Logistic Regression và SVM, gamma cho SVM và số láng giềng cùng trọng số cho KNN. Với cùng kiểu mô hình, C nhỏ tăng mức điều chuẩn và gamma lớn thu hẹp phạm vi ảnh hưởng của kernel RBF. [Bảng 27 cấu hình](results/tables/classification_comparison.csv) · [Kết quả CV](results/tables/classification_cv_candidates.csv) · [Báo cáo theo lớp](results/tables/classification_reports.csv)

### Hồi quy điểm quyết định

| Mô hình · biểu diễn | Số chiều | MAE | RMSE | R² |
| --- | ---: | ---: | ---: | ---: |
| KNN Regressor · PCA | 10 | 0,1391 | 0,4234 | 0,9685 |
| KNN Regressor · Gốc | 31 | 0,1540 | 0,4647 | 0,9620 |
| Linear Regression · Gốc | 31 | 1,0197 | 1,1985 | 0,7475 |
| Linear Regression · PCA | 10 | 1,0391 | 1,2166 | 0,7398 |

KNN Regressor với PCA gồm 10/31 chiều cho RMSE nhỏ nhất. Bốn hình giá trị đích–dự đoán dùng điểm SVM làm trục hoành và điểm do hồi quy xấp xỉ làm trục tung. [Kết quả hồi quy](results/tables/regression_score_comparison.csv) · [Biểu đồ điểm đích và điểm dự đoán](results/figures/regression_svm_score_predictions.png)

## Kiểm toán rò rỉ dữ liệu

| Công đoạn | Dữ liệu dùng để học | Vai trò của validation |
| --- | --- | --- |
| Chuẩn hóa và one-hot | `preprocess_split()` học từ train. Trong phân loại, từng fold học lại hai phép biến đổi từ phần train của fold. | Chỉ gọi `transform` qua bộ biến đổi đã fit. Hạng mục mới được encoder bỏ qua. |
| PCA và LDA | Notebook 03 học PCA từ X train và LDA từ X, y train. Notebook 05 đặt phép giảm chiều trong Pipeline của CV. | Chỉ chiếu bằng phép biến đổi đã fit. Nhãn validation trong notebook 03 dùng để tô màu. |
| Chọn siêu tham số phân loại | `GridSearchCV` dùng 3 fold phân tầng trên train, tối ưu Macro F1 và refit trên train. | Chấm điểm sau khi fit. Validation còn được dùng để xếp hạng các cấu hình tổng thể, nên điểm của cấu hình dẫn đầu có thể lạc quan. |
| Phân cụm | `model.fit(train)` nhận X đã biến đổi. Phép chia dữ liệu được phân tầng theo nhãn để giữ phân bố đánh giá. | Ba chỉ số nội bộ dùng X và cụm dự đoán. Nhãn thật được dùng cho ARI, NMI và hình tham chiếu sau khi gán cụm. |
| Hồi quy điểm SVM | Tập train ngoài chia thành 751 dòng học SVM và 501 dòng học hồi quy. SVM và mô hình hồi quy học các biến đổi từ phần dữ liệu tương ứng. Ba tập 751, 501 và 835 dòng rời nhau theo chỉ số. | SVM đã cố định tạo điểm đích cho 835 dòng validation. Điểm này chỉ dùng tính sai số khi so với dự đoán hồi quy. |

**Ánh xạ điểm OVR.** SVC huấn luyện bộ phân loại theo từng cặp lớp và tổng hợp điểm theo định dạng OVR. `classes_` cho thứ tự cột `Insufficient_Weight`, `Normal_Weight`, `Obesity_Type_I`, `Obesity_Type_II`, `Obesity_Type_III`, `Overweight_Level_I`, `Overweight_Level_II`. Điểm đích lấy cột số 4 khi đánh số từ 0, tức cột thứ năm, của các ma trận (501, 7) và (835, 7). Đây là điểm quyết định do SVM sinh ra. Diễn giải của MAE, RMSE và R² giới hạn ở mức độ tái tạo điểm mô hình. [Định nghĩa điểm trong thí nghiệm](results/tables/regression_score_definition.csv) · [Tài liệu SVC của scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.svm.SVC.html#sklearn.svm.SVC.decision_function)

**Điểm cần siết chặt trong CV hồi quy.** Notebook 06 xác định số chiều PCA của SVM từ số cột mã hóa trên toàn bộ 751 dòng trước khi chạy CV nội bộ. Như vậy tập validation ngoài được giữ riêng, còn tại mức fold đã có bước nhìn trước vào danh mục của phần chấm điểm CV để xác định kích thước. Kiểm tra riêng từng phần train của ba fold cho 30 cột mã hóa ở cả ba, nên theo quy tắc một phần ba, cả ba đều cho 10 thành phần như thiết kế hiện tại. Có thể định trước số chiều PCA của SVM hoặc để số chiều được suy ra bên trong Pipeline của từng fold trong một lượt thí nghiệm sau.

## Thí nghiệm bổ sung bỏ Height và Weight

Hai nhánh tái dùng đúng seed 42, phép chia 80:20 gồm 1.669/418 dòng và cấu hình SVM RBF gốc `C=30`, `gamma="scale"`. Mỗi nhánh huấn luyện lại scaler, encoder và SVM từ train. Nhánh bỏ biến loại hai cột trước khi chuẩn hóa. `gamma="scale"` cùng quy tắc ở hai nhánh; giá trị gamma số học có thể thay đổi theo kích thước và phương sai của ma trận đầu vào. Toàn bộ chỉ số của nhánh đủ biến khớp cấu hình đã lưu.

| Tập biến | Biến gốc | Cột mã hóa | Accuracy | Macro Precision | Macro Recall | Macro F1 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Đủ biến | 16 | 31 | 0,9498 | 0,9478 | 0,9476 | 0,9471 |
| Bỏ Height và Weight | 14 | 29 | 0,7847 | 0,7836 | 0,7812 | 0,7798 |
| Chênh lệch khi bỏ biến (điểm %) | −2 | −2 | -16,51 | -16,41 | -16,64 | -16,73 |

Accuracy giảm 16,51 điểm phần trăm và Macro F1 giảm 16,73 điểm phần trăm. Số dự đoán đúng giảm từ 397/418 xuống 328/418. Lớp Overweight_Level_II mất nhiều dự đoán đúng nhất, từ 57 xuống 37. Sau khi bỏ hai cột, một trong 418 dòng validation có bộ 14 giá trị giống hẳn một dòng train; phép chia và khử trùng theo bộ cột gốc vẫn giống thí nghiệm đối chứng. Các biến còn lại gồm cả tuổi, giới tính và tiền sử gia đình. Phép so sánh đo ảnh hưởng của việc bỏ đồng thời hai biến đối với SVM cố định trên một phép chia. Thiết kế này chưa đo mức tốt nhất nếu tối ưu lại cho bộ 14 biến, chưa tách ảnh hưởng riêng của từng biến và chưa kiểm định quan hệ nhân quả.

Hàng ma trận là nhãn thật và cột là nhãn dự đoán. Mỗi ma trận có 418 mẫu theo cùng thứ tự 7 lớp và dùng chung thang màu. [Chỉ số bổ sung](results/tables/audit_svm_height_weight_metrics.csv) · [Hai ma trận dạng CSV](results/tables/audit_svm_height_weight_confusion.csv) · [Hình ma trận nhầm lẫn](results/figures/audit_svm_height_weight_confusion.png)

Từ thư mục gốc, dùng môi trường `.venv` đã cài thư viện theo README. Chạy lại thí nghiệm bổ sung bằng lệnh sau.

```bash
source .venv/bin/activate
export MPLBACKEND=Agg
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
python -B -m src.ablation
```

## Giới hạn nghiên cứu

1. **Nguồn mẫu và SMOTE.** UCI công bố **77%** mẫu tổng hợp bằng SMOTE trong Weka và **23%** thu trực tiếp qua web. Bài mô tả ghi 485 dòng sau xử lý trước SMOTE và 2.111 dòng sau cân bằng. Chênh lệch 1.626 dòng tương đương **77,025%** của bộ phát hành trước khử trùng, phù hợp tỷ lệ đã làm tròn của UCI. CSV không có cờ nguồn gốc theo dòng để kiểm chứng tỷ lệ trong từng phép chia hoặc tách riêng mẫu khảo sát. Các mẫu tổng hợp có thể gần với mẫu gốc dùng để sinh ra chúng và các dòng có liên hệ có thể rơi vào hai tập. Khử trùng tuyệt đối không loại được nguy cơ đó. [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/544) · [Bài mô tả bộ dữ liệu, DOI 10.1016/j.dib.2019.104344](https://pubmed.ncbi.nlm.nih.gov/31467953/)
2. **Quan hệ giữa biến và nhãn.** Theo nhóm tác giả, nhãn gốc được xây dựng từ BMI theo quy tắc phân loại họ áp dụng. BMI được tính bằng cân nặng theo kg chia cho bình phương chiều cao theo m. Hai cột này vì vậy là nguồn thông tin trực tiếp về quy tắc gán nhãn. Hiệu năng mô hình đủ biến có thể phản ánh khả năng tái tạo quy tắc này; thí nghiệm bỏ biến mô tả hiệu năng khi thiếu hai đầu vào đó. [Bài mô tả bộ dữ liệu, mục 2 và phương trình 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC6710633/pdf/#page=3)
3. **Lựa chọn cấu hình trên validation.** Điều chỉnh tham số bằng CV nội bộ giúp giữ validation ngoài khỏi bước fit. Việc lấy cấu hình cao điểm nhất trong 27 cấu hình vẫn dùng validation để ra quyết định. Các tỷ lệ khác nhau thay đổi cả kích thước lẫn thành phần tập. Chênh lệch nhỏ giữa chúng chưa đủ để kết luận tỷ lệ nào tốt hơn nói chung.
4. **Thiếu tập kiểm thử độc lập.** Dự án chưa đo hiệu năng sau chọn mô hình trên một tập dữ liệu độc lập. Kết quả ablation cũng dùng lại validation đã góp phần xác định cấu hình SVM đối chứng.
5. **Khả năng khái quát.** Dữ liệu khảo sát web đến từ Colombia, Peru và Mexico, rồi được xử lý để cân bằng lớp. Thiết kế này chưa cung cấp bằng chứng về hiệu năng ở dân số, địa điểm hoặc thời điểm khác, hay trong môi trường sử dụng thực tế. [Bài mô tả bộ dữ liệu](https://pubmed.ncbi.nlm.nih.gov/31467953/)
6. **Chất lượng phân cụm.** Silhouette cao nhất 0,1442, ARI cao nhất 0,2794 và NMI cao nhất 0,3891. Với biểu diễn và số cụm đã thử, đây là bằng chứng hạn chế về ranh giới giữa các cụm hoặc sự tương ứng với lớp UCI.
7. **Phạm vi bài toán hồi quy.** Điểm đích do SVM sinh trực tiếp từ cùng bộ đặc trưng. R² cao cho biết mô hình hồi quy học được hành vi đó trên validation, với thang đo phụ thuộc vào SVM tạo điểm.

## Hiệu chỉnh đề xuất trước khi viết báo cáo

- Ghi rõ ba tầng của quy trình phân loại gồm CV trên train, chấm điểm validation và xếp hạng mô tả giữa các cấu hình. Dùng cụm “cấu hình dẫn đầu trên validation” khi báo cáo 94,98% Accuracy.
- Trình bày kết quả đủ biến và bỏ biến cạnh nhau. Nêu công thức BMI, tỷ lệ mẫu tổng hợp và mức giảm Macro F1. Giới hạn kết luận ở bộ dữ liệu và phép chia đã dùng.
- Gọi bài toán hồi quy là “xấp xỉ điểm quyết định của SVM cho lớp Obesity_Type_III”. Ghi rõ cột thứ năm tương ứng chỉ số 4 và giữ hình giá trị đích–dự đoán.
- Với đánh giá mở rộng, ưu tiên tập kiểm thử thực và độc lập có thông tin nguồn mẫu. Nếu chỉ dùng dữ liệu hiện tại, có thể đánh giá lồng nhau để ước lượng ảnh hưởng lựa chọn mô hình, đồng thời vẫn phải ghi nhận giới hạn của dữ liệu tổng hợp và thiếu thông tin nguồn gốc từng dòng.
- Khi cần một kết luận mạnh hơn về ablation, lặp lại phép so sánh theo cặp qua nhiều phép chia hoặc mốc đánh giá đã định trước. Một thí nghiệm riêng có thể điều chỉnh lại mô hình 14 biến chỉ trên train để phân biệt ảnh hưởng của việc bỏ biến với ảnh hưởng của cấu hình cố định.

Các kết quả hiện có đủ để viết báo cáo thực nghiệm học phần với phạm vi và giới hạn trên. Việc đánh giá khái quát hoặc làm chặt quy trình CV của thí nghiệm hồi quy thuộc các lượt nghiên cứu tiếp theo.
