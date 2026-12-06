"""Đo ảnh hưởng của việc bỏ Height và Weight trên cùng phép chia 80:20."""

import json

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay, confusion_matrix

from .classification import make_classifier_search
from .config import CLASS_ORDER, FIGURES, NUMERIC, SEED, TABLES
from .evaluation import classification_metrics
from .preprocessing import load_dataset, split_dataset


def main() -> None:
    """Dùng tham số đã lưu, huấn luyện hai Pipeline và lưu kết quả riêng."""
    ratio = "4:1"
    removed = ["Height", "Weight"]
    results = pd.read_csv(TABLES / "classification_comparison.csv")
    baseline = results.sort_values(
        ["validation_macro_f1", "validation_accuracy"], ascending=False,
    ).iloc[0]
    if (baseline["ratio"], baseline["representation"], baseline["model"]) != (ratio, "Gốc", "SVM"):
        raise ValueError("Cấu hình dẫn đầu đã thay đổi. Kiểm tra lại thiết kế đối chứng.")
    params = json.loads(baseline["best_params"])
    X_train, X_val, y_train, y_val = split_dataset(load_dataset(), ratio)
    assert X_train.index.intersection(X_val.index).empty

    rows, matrices = [], []
    figure, axes = plt.subplots(1, 2, figsize=(15, 6), layout="constrained")
    # Hai nhánh học cùng số mẫu và thông số. Nhánh bỏ cột học lại scaler và encoder.
    for ax, columns in zip(axes, [[], removed]):
        label = "Bỏ Height và Weight" if columns else "Đủ biến"
        pipeline = make_classifier_search("SVM", "Gốc").estimator.set_params(**params)
        if columns:
            transformers = pipeline.named_steps["preprocess"].transformers
            transformers[0] = (
                "numeric", transformers[0][1], [column for column in NUMERIC if column not in columns],
            )
        train = X_train.drop(columns=columns)
        validation = X_val.drop(columns=columns)
        pipeline.fit(train, y_train)
        pred = pipeline.predict(validation)
        metrics = classification_metrics(y_val, pred)
        matrix = confusion_matrix(y_val, pred, labels=CLASS_ORDER)
        assert matrix.sum() == len(y_val)
        assert np.isclose(np.trace(matrix) / len(y_val), metrics["accuracy"])
        if not columns:
            for metric, value in metrics.items():
                np.testing.assert_allclose(value, baseline[f"validation_{metric}"], rtol=0, atol=1e-12)
        row = {
            "feature_set": label, "ratio": ratio, "seed": SEED, "train_rows": len(train),
            "validation_rows": len(validation), "raw_features": train.shape[1],
            "encoded_features": pipeline.named_steps["preprocess"].get_feature_names_out().size,
            "params": json.dumps(params, sort_keys=True), **metrics,
        }
        rows.append(row)
        matrices.extend(
            {"feature_set": label, "actual_class": actual, "predicted_class": predicted,
             "count": int(matrix[i, j])}
            for i, actual in enumerate(CLASS_ORDER)
            for j, predicted in enumerate(CLASS_ORDER)
        )
        names = ["Thiếu cân", "Bình thường", "Thừa cân I", "Thừa cân II",
                 "Béo phì I", "Béo phì II", "Béo phì III"]
        image = ConfusionMatrixDisplay(confusion_matrix=matrix, display_labels=names)
        image.plot(ax=ax, cmap="Blues", colorbar=False, xticks_rotation=35, values_format="d",
                   im_kw={"vmin": 0, "vmax": int(y_val.value_counts().max())})
        ax.set(title=label, xlabel="Lớp dự đoán", ylabel="Lớp thực tế")

    figure.suptitle("SVM RBF trên cùng tập validation 80:20")
    figure.savefig(FIGURES / "audit_svm_height_weight_confusion.png", dpi=150)
    plt.close(figure)
    pd.DataFrame(rows).to_csv(TABLES / "audit_svm_height_weight_metrics.csv", index=False)
    pd.DataFrame(matrices).to_csv(TABLES / "audit_svm_height_weight_confusion.csv", index=False)
    print(pd.DataFrame(rows).round(6).to_string(index=False))


if __name__ == "__main__":
    main()
