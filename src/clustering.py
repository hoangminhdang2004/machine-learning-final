"""Khởi tạo các mô hình phân cụm với hạt giống cố định."""

from sklearn.cluster import KMeans
from sklearn.mixture import GaussianMixture

from .config import SEED


def make_clusterer(name: str, k: int):
    """Dựng K-Means hoặc GMM; khi fit chỉ truyền thuộc tính đầu vào."""
    if k < 2:
        raise ValueError("Số cụm phải từ 2 trở lên.")
    if name == "K-Means":
        return KMeans(n_clusters=k, n_init=15, random_state=SEED)
    if name == "GMM":
        # Hiệp phương sai chéo giảm số tham số trên ma trận có nhiều cột one-hot.
        return GaussianMixture(
            n_components=k, covariance_type="diag", n_init=3, max_iter=300, random_state=SEED,
        )
    raise ValueError(f"Mô hình phân cụm chưa hỗ trợ: {name}.")
