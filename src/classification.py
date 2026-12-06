"""Tìm siêu tham số với toàn bộ quy trình nằm trong từng fold."""

from sklearn.decomposition import PCA
from sklearn.discriminant_analysis import LinearDiscriminantAnalysis
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GridSearchCV, StratifiedKFold
from sklearn.neighbors import KNeighborsClassifier
from sklearn.pipeline import Pipeline
from sklearn.svm import SVC

from .config import SEED
from .preprocessing import make_preprocessor

MODEL_NAMES = ("KNN", "Logistic Regression", "SVM")
REPRESENTATIONS = ("Gốc", "PCA", "LDA")


def make_classifier_search(
    name: str, representation: str, pca_components: int | float = 0.90,
) -> GridSearchCV:
    """Dùng chung fold phân tầng và Macro F1 để chọn siêu tham số."""
    if name == "KNN":
        model = KNeighborsClassifier()
        grid = {"model__n_neighbors": [3, 7, 15], "model__weights": ["uniform", "distance"]}
    elif name == "Logistic Regression":
        model = LogisticRegression(max_iter=2500, random_state=SEED)
        grid = {"model__C": [0.1, 1, 10]}
    elif name == "SVM":
        model = SVC(kernel="rbf", decision_function_shape="ovr", random_state=SEED)
        grid = {"model__C": [1, 10, 30], "model__gamma": ["scale", 0.1]}
    else:
        raise ValueError(f"Mô hình phân loại chưa hỗ trợ: {name}.")

    if representation == "Gốc":
        reduction = "passthrough"
    elif representation == "PCA":
        reduction = PCA(n_components=pca_components, svd_solver="full", random_state=SEED)
    elif representation == "LDA":
        reduction = LinearDiscriminantAnalysis()
    else:
        raise ValueError(f"Biểu diễn chưa hỗ trợ: {representation}.")

    # GridSearchCV clone và fit cả Pipeline trên phần huấn luyện của mỗi fold.
    pipeline = Pipeline([
        ("preprocess", make_preprocessor()), ("reduce", reduction), ("model", model),
    ])
    folds = StratifiedKFold(n_splits=3, shuffle=True, random_state=SEED)
    return GridSearchCV(pipeline, grid, cv=folds, scoring="f1_macro", error_score="raise")
