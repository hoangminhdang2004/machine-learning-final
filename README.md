# Obesity Level Classification Using Machine Learning Methods

**Phân loại mức độ béo phì dựa trên thói quen ăn uống và tình trạng hoạt động thể chất bằng các phương pháp học máy.**

Dự án thực hành khám phá dữ liệu, kiểm soát rò rỉ dữ liệu, giảm chiều, phân cụm và phân loại. Thí nghiệm bổ sung dùng hồi quy để xấp xỉ điểm quyết định của một SVM đa lớp.

## Dữ liệu

Bộ dữ liệu *Estimation of Obesity Levels Based on Eating Habits and Physical Condition* được đọc từ `data/raw/ObesityDataSet_raw_and_data_sinthetic.csv`. Tệp `ObesityDataSet.csv` trong cùng thư mục có nội dung giống từng byte. Giữ nguyên các bản gốc trong `data/raw/`.

| Thành phần | Cột hoặc kết quả |
| --- | --- |
| Kích thước gốc | 2.111 dòng × 17 cột |
| Chất lượng dữ liệu | 0 ô thiếu, 24 dòng trùng hoàn toàn, còn 2.087 dòng sau khử trùng |
| 8 biến số | `Age`, `Height`, `Weight`, `FCVC`, `NCP`, `CH2O`, `FAF`, `TUE` |
| 8 biến phân loại | `Gender`, `family_history_with_overweight`, `FAVC`, `CAEC`, `SMOKE`, `SCC`, `CALC`, `MTRANS` |
| Nhãn `NObeyesdad` | `Insufficient_Weight`, `Normal_Weight`, `Overweight_Level_I`, `Overweight_Level_II`, `Obesity_Type_I`, `Obesity_Type_II`, `Obesity_Type_III` |

## Cấu trúc

```text
data/
  raw/                    # CSV và tệp nén gốc
  processed/              # Dành cho dữ liệu đã xử lý nếu cần lưu
notebooks/
  01_data_exploration.ipynb
  02_preprocessing.ipynb
  03_dimensionality_reduction.ipynb
  04_clustering.ipynb
  05_classification.ipynb
  06_regression_from_scores.ipynb
src/
  __init__.py
  config.py
  preprocessing.py
  dimensionality_reduction.py
  clustering.py
  classification.py
  regression.py
  evaluation.py
  visualization.py
results/
  figures/
  tables/
requirements.txt
README.md
.gitignore
```

Các notebook tái tạo ma trận xử lý trong bộ nhớ để tránh giữ nhiều bản của cùng dữ liệu trên đĩa.

## Cài đặt và chạy lại

Chạy các lệnh sau từ thư mục gốc của dự án. Môi trường kiểm chứng dùng Python 3.14.7 trên macOS. Trên Windows PowerShell, dùng `.\.venv\Scripts\Activate.ps1` để kích hoạt môi trường.

```bash
python3.14 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pip check
```

Mở JupyterLab bằng `jupyter lab`, chọn kernel **Python 3 (ipykernel)** của môi trường vừa kích hoạt và dùng **Restart Kernel and Run All Cells** theo thứ tự 01 đến 06. Để chạy tự động và ghi đầu ra vào từng notebook, dùng lệnh sau trong Bash hoặc Zsh.

```bash
export MPLBACKEND=Agg
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
jupyter nbconvert --to notebook --execute --inplace --ExecutePreprocessor.timeout=900 notebooks/0[1-6]_*.ipynb
```

| Notebook | Nội dung |
| --- | --- |
| 01 · Khám phá | Kiểu dữ liệu, thống kê mô tả, ô thiếu và dòng trùng, phân bố lớp, phân bố biến và Pearson. |
| 02 · Tiền xử lý | Khử trùng, chia phân tầng 4:1, 7:3, 6:4, chuẩn hóa, one-hot, kiểm tra số chiều và lớp. |
| 03 · Giảm chiều | So sánh số thành phần PCA, chọn ngưỡng 90% phương sai trên train, dùng LDA với tối đa sáu chiều và vẽ các hình chiếu validation. |
| 04 · Phân cụm | So sánh K-Means và GMM tại k = 3, 5, 7, 9 bằng Silhouette, Davies–Bouldin, Calinski–Harabasz, ARI và NMI. |
| 05 · Phân loại | So sánh KNN, Logistic Regression và SVM trên Gốc, PCA, LDA qua cả ba tỷ lệ chia. |
| 06 · Hồi quy | Xấp xỉ điểm OVR của lớp `Obesity_Type_III` bằng Linear Regression và KNN Regressor, trên đặc trưng gốc và PCA khoảng một phần ba số chiều. |

## Gọi lại mã nguồn

Các mô-đun được import trong notebook. Ví dụ dưới đây chạy phép chia 6:4, chọn tham số SVM với PCA qua cross-validation trên train và đo trên validation.

```bash
python - <<'PY'
from src.classification import make_classifier_search
from src.evaluation import classification_metrics
from src.preprocessing import load_dataset, split_dataset

X_train, X_val, y_train, y_val = split_dataset(load_dataset(), "6:4")
search = make_classifier_search("SVM", "PCA")
search.fit(X_train, y_train)
print(search.best_params_)
print(classification_metrics(y_val, search.predict(X_val)))
PY
```

## Phương pháp thực nghiệm

- **Chia dữ liệu.** Bỏ dòng trùng trước khi chia, giữ tỷ lệ lớp với `stratify=y` và đặt `random_state=42`. Tiền xử lý học tham số trên train. Validation dùng lại các tham số đó.
- **Giảm chiều.** PCA học từ X train. LDA học từ X và y train. Nhãn validation dùng để tô màu trong notebook 03. Phân cụm fit trên X train, còn ARI và NMI dùng nhãn validation sau dự đoán.
- **Phân loại.** GridSearchCV dùng 3 fold phân tầng và Macro F1. Fit chuẩn hóa, mã hóa, giảm chiều và ước lượng mô hình được thực hiện chung trong từng fold. Sau khi chọn tham số, quy trình được fit lại trên toàn bộ train. Báo cáo Accuracy, Macro Precision, Macro Recall, Macro F1 và Weighted F1 trên hai tập. Cấu hình dẫn đầu được xác định theo Macro F1 validation, sau đó theo Accuracy.
- **Hồi quy.** Tách riêng dữ liệu fit SVM và dữ liệu fit mô hình hồi quy trong phần train 6:4. Dùng cùng một SVM để sinh mục tiêu cho mô hình hồi quy trên cả tập học lẫn validation. Báo cáo MAE, RMSE và R².

## Kết quả kiểm chứng

- Sau mã hóa, mỗi tập có 31 cột. Với các tỷ lệ 4:1, 7:3, 6:4, số mẫu train/validation lần lượt là 1.669/418, 1.460/627 và 1.252/835. Tất cả các tập giữ đủ bảy lớp và có ma trận hữu hạn.
- Ở tỷ lệ 6:4, PCA giữ 10 thành phần, giải thích 91,00% phương sai train. LDA cho 6 thành phần. Trên hình chiếu LDA, lớp Obesity_Type_III tách rõ ở phía giá trị LD1 cao.
- Trong tám cấu hình phân cụm, K-Means với k = 7 có Silhouette cao nhất (0,1442). GMM với k = 9 có ARI cao nhất (0,2794).
- Trong 27 cấu hình phân loại, SVM · Gốc · 4:1 dẫn đầu về Macro F1 validation (0,9471) và đạt Accuracy 94,98%.
- Trong bốn cấu hình hồi quy điểm SVM, KNN Regressor · PCA đạt RMSE nhỏ nhất (0,4234), MAE 0,1391 và R² 0,9685. PCA dùng 10/31 chiều.

Các bảng đầy đủ nằm trong `results/tables/`. Bảng chính gồm `preprocessing_splits.csv`, `pca_explained_variance.csv`, `clustering_validation_metrics.csv`, `classification_comparison.csv`, `classification_reports.csv`, `classification_cv_candidates.csv` và `regression_score_comparison.csv`. Các PNG trong `results/figures/` gồm phân bố, hình chiếu, ma trận nhầm lẫn cho toàn bộ cấu hình và so sánh dự đoán hồi quy.

## Giới hạn

- Cân nặng và chiều cao có quan hệ trực tiếp với BMI. Hiệu năng từ các cột này chưa cho biết mô hình dự đoán tốt đến đâu khi chỉ dùng thói quen và vận động.
- Dữ liệu chứa mẫu tổng hợp. Phép chia theo dòng và khử trùng hoàn toàn chưa đánh giá được ảnh hưởng của các mẫu gần trùng hoặc khả năng khái quát sang dữ liệu thu thập độc lập.
- Các tỷ lệ chia tạo tập validation khác nhau. So sánh giữa các tỷ lệ chỉ mang tính mô tả. Thí nghiệm chưa có tập kiểm thử độc lập để ước lượng hiệu năng sau khi chọn cấu hình dẫn đầu.
- Hình chiếu hai chiều chỉ giữ một phần thông tin. Điểm hồi quy mô tả hành vi của SVM và không phải chỉ số sức khỏe.
- Seed và phiên bản thư viện giúp tái lập. Khác biệt nền tảng hoặc thư viện tính toán tuyến tính có thể làm thay đổi nhẹ kết quả số hoặc hình vẽ.
