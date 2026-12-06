"""Các phép chiếu PCA và LDA cùng bảng phương sai của PCA."""

import numpy as np
import pandas as pd
from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis

from .config import SEED


def fit_pca(X_train, n_components: int | None = None) -> PCA:
    """Học các hướng có phương sai lớn từ tập huấn luyện."""
    return PCA(n_components=n_components, svd_solver="full", random_state=SEED).fit(X_train)


def fit_lda(X_train, y_train, n_components: int | None = None) -> LinearDiscriminantAnalysis:
    """Học các hướng phân biệt lớp bằng nhãn của tập huấn luyện."""
    maximum = min(X_train.shape[1], len(np.unique(y_train)) - 1)
    if maximum < 1 or (n_components is not None and not 1 <= n_components <= maximum):
        raise ValueError(f"LDA yêu cầu số thành phần từ 1 đến {maximum}.")
    return LinearDiscriminantAnalysis(n_components=maximum if n_components is None else n_components).fit(
        X_train, y_train,
    )


def explained_variance_table(pca: PCA) -> pd.DataFrame:
    """Tỷ lệ phương sai riêng và tích lũy do PCA giải thích."""
    variance = pca.explained_variance_ratio_
    return pd.DataFrame({
        "component": np.arange(1, len(variance) + 1),
        "explained_variance_ratio": variance,
        "cumulative_explained_variance": np.cumsum(variance),
    })
