"""Các thước đo dùng thống nhất giữa các thí nghiệm."""

import numpy as np
from sklearn.metrics import (
    accuracy_score, adjusted_rand_score, calinski_harabasz_score,
    davies_bouldin_score, f1_score, mean_absolute_error, normalized_mutual_info_score,
    precision_score, r2_score, recall_score, root_mean_squared_error, silhouette_score,
)


def classification_metrics(y_true, y_pred) -> dict[str, float]:
    """Macro cho mỗi lớp cùng trọng số, weighted lấy trọng số theo số mẫu."""
    return {
        "accuracy": accuracy_score(y_true, y_pred),
        "macro_precision": precision_score(y_true, y_pred, average="macro", zero_division=0),
        "macro_recall": recall_score(y_true, y_pred, average="macro", zero_division=0),
        "macro_f1": f1_score(y_true, y_pred, average="macro", zero_division=0),
        "weighted_f1": f1_score(y_true, y_pred, average="weighted", zero_division=0),
    }


def clustering_metrics(X, clusters, y_true) -> dict[str, float]:
    """Đo hình học của cụm và mức tương đồng với nhãn sau khi dự đoán."""
    # Ba chỉ số nội bộ chỉ xác định khi có từ 2 đến n_mẫu - 1 cụm thực tế.
    valid = 2 <= len(np.unique(clusters)) < len(clusters)
    return {
        "silhouette": silhouette_score(X, clusters) if valid else np.nan,
        "davies_bouldin": davies_bouldin_score(X, clusters) if valid else np.nan,
        "calinski_harabasz": calinski_harabasz_score(X, clusters) if valid else np.nan,
        "ari": adjusted_rand_score(y_true, clusters),
        "nmi": normalized_mutual_info_score(y_true, clusters),
    }


def regression_metrics(y_true, y_pred) -> dict[str, float]:
    """Tính sai số và tỷ lệ biến thiên được giải thích."""
    return {
        "mae": mean_absolute_error(y_true, y_pred),
        "rmse": root_mean_squared_error(y_true, y_pred),
        "r_squared": r2_score(y_true, y_pred),
    }
