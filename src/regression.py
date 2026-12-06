"""Hồi quy điểm quyết định của một lớp trong SVM đa lớp."""

import numpy as np
from sklearn.decomposition import PCA
from sklearn.linear_model import LinearRegression
from sklearn.neighbors import KNeighborsRegressor
from sklearn.pipeline import Pipeline

from .config import SEED
from .preprocessing import make_preprocessor


def decision_scores(classifier: Pipeline, X, selected_class: str):
    """Lấy mảng điểm OVR, chỉ số cột và dãy điểm ứng với lớp đã chọn."""
    model = classifier.named_steps["model"]
    classes = list(model.classes_)
    if model.decision_function_shape != "ovr" or len(classes) < 3:
        raise ValueError("Cần SVM đa lớp trả về một cột điểm cho mỗi lớp (OVR).")
    if selected_class not in classes:
        raise ValueError(f"Lớp {selected_class} không có trong mô hình.")
    scores = np.asarray(classifier.decision_function(X))
    if scores.shape != (len(X), len(classes)):
        raise ValueError(f"Kích thước decision_function không hợp lệ: {scores.shape}.")
    column = classes.index(selected_class)
    return scores, column, scores[:, column]


def make_regressor(name: str, n_components: int | None = None) -> Pipeline:
    """Tạo Pipeline hồi quy trên đặc trưng gốc hoặc PCA."""
    if name == "Linear Regression":
        model = LinearRegression()
    elif name == "KNN Regressor":
        model = KNeighborsRegressor(n_neighbors=7, weights="distance")
    else:
        raise ValueError(f"Mô hình hồi quy chưa hỗ trợ: {name}.")
    reduction = "passthrough"
    if n_components is not None:
        if n_components < 1:
            raise ValueError("PCA cần ít nhất một thành phần.")
        reduction = PCA(n_components=n_components, svd_solver="full", random_state=SEED)
    return Pipeline([
        ("preprocess", make_preprocessor()), ("reduce", reduction), ("model", model),
    ])
