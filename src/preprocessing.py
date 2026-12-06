"""Kiểm tra dữ liệu và dựng bộ tiền xử lý dùng lại trong Pipeline."""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy import sparse
from sklearn.compose import ColumnTransformer
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from .config import CATEGORICAL, CLASS_ORDER, NUMERIC, RAW_CSV, SEED, TARGET, VALIDATION_SIZES


def load_dataset(path: Path = RAW_CSV) -> pd.DataFrame:
    """Đọc CSV gốc và xác nhận kiểu cột, giá trị hữu hạn và tập nhãn."""
    data = pd.read_csv(path)
    expected = {*NUMERIC, *CATEGORICAL, TARGET}
    if set(data.columns) != expected:
        raise ValueError(f"Cột thiếu: {expected - set(data.columns)}. Cột thừa: {set(data.columns) - expected}.")
    if data.isna().any().any():
        raise ValueError("Dữ liệu có ô thiếu. Cần xác định cách xử lý trước khi chạy.")
    if any(not pd.api.types.is_numeric_dtype(data[col]) for col in NUMERIC):
        raise ValueError("Một hoặc nhiều cột số có kiểu dữ liệu không phù hợp.")
    if any(not pd.api.types.is_string_dtype(data[col]) for col in (*CATEGORICAL, TARGET)):
        raise ValueError("Các cột phân loại và nhãn cần chứa chuỗi.")
    if not np.isfinite(data[list(NUMERIC)].to_numpy()).all():
        raise ValueError("Cột số chứa giá trị vô hạn.")
    if set(data[TARGET]) != set(CLASS_ORDER):
        raise ValueError("Tập nhãn trong CSV khác tập nhãn của dự án.")
    return data


def split_dataset(data: pd.DataFrame, ratio: str):
    """Bỏ dòng trùng, tách nhãn rồi chia theo tỷ lệ phân tầng."""
    if ratio not in VALIDATION_SIZES:
        raise ValueError(f"Tỷ lệ cần thuộc {list(VALIDATION_SIZES)}.")
    # Loại trùng trước khi chia để cùng một bản ghi không xuất hiện ở cả hai tập.
    clean = data.drop_duplicates()
    features = clean.drop(columns=TARGET)
    labels = clean[TARGET]
    split = train_test_split(
        features, labels, test_size=VALIDATION_SIZES[ratio], stratify=labels, random_state=SEED,
    )
    if any(set(part) != set(CLASS_ORDER) for part in split[2:]):
        raise ValueError(f"Tỷ lệ {ratio} không giữ đủ bảy lớp ở mỗi tập.")
    return split


def make_preprocessor() -> ColumnTransformer:
    """Tạo một bộ tiền xử lý chưa học tham số."""
    return ColumnTransformer([
        ("numeric", StandardScaler(), list(NUMERIC)),
        ("categorical", OneHotEncoder(handle_unknown="ignore", sparse_output=False), list(CATEGORICAL)),
    ], verbose_feature_names_out=False)


def matrix_health(matrix) -> dict[str, int]:
    """Đếm NaN và vô hạn, kể cả khi ma trận được lưu ở dạng thưa."""
    values = matrix.data if sparse.issparse(matrix) else np.asarray(matrix)
    return {"nan": int(np.isnan(values).sum()), "infinite": int(np.isinf(values).sum())}


def preprocess_split(X_train: pd.DataFrame, X_val: pd.DataFrame):
    """Fit trên tập huấn luyện rồi dùng cùng bộ tham số cho tập kiểm định."""
    pipeline = Pipeline([("preprocess", make_preprocessor())])
    train = pipeline.fit_transform(X_train)
    validation = pipeline.transform(X_val)
    for matrix in (train, validation):
        if any(matrix_health(matrix).values()):
            raise ValueError("Ma trận sau tiền xử lý chứa NaN hoặc vô hạn.")
    return train, validation, pipeline
