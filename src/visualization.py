"""Lưu hình chuẩn PNG và vẽ các phép chiếu hai chiều."""

import matplotlib.pyplot as plt
import numpy as np
from IPython.display import Image, display
from matplotlib.figure import Figure

from .config import FIGURES


def save_figure(figure: Figure, filename: str) -> None:
    """Lưu hình và hiển thị ảnh vừa tạo trong notebook."""
    FIGURES.mkdir(parents=True, exist_ok=True)
    path = FIGURES / filename
    figure.savefig(path, dpi=130, bbox_inches="tight")
    plt.close(figure)
    display(Image(filename=str(path)))


def scatter_projection(ax, coordinates, labels, title: str, axis_prefix: str, order=None) -> None:
    """Mỗi màu biểu diễn một lớp hoặc cụm trên hai trục đầu tiên."""
    labels = np.asarray(labels)
    for label in (np.unique(labels) if order is None else order):
        mask = labels == label
        if mask.any():
            ax.scatter(*coordinates[mask, :2].T, s=12, alpha=0.6, label=str(label))
    ax.set(title=title, xlabel=f"{axis_prefix} 1", ylabel=f"{axis_prefix} 2")
    ax.legend(fontsize=7, markerscale=1.3)
