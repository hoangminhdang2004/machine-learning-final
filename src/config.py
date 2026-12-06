"""Đường dẫn và thiết lập chung cho mọi thí nghiệm."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW_CSV = ROOT / "data" / "raw" / "ObesityDataSet_raw_and_data_sinthetic.csv"
FIGURES = ROOT / "results" / "figures"
TABLES = ROOT / "results" / "tables"
TARGET = "NObeyesdad"
SEED = 42
VALIDATION_SIZES = {"4:1": 0.2, "7:3": 0.3, "6:4": 0.4}
CLASS_ORDER = (
    "Insufficient_Weight", "Normal_Weight", "Overweight_Level_I",
    "Overweight_Level_II", "Obesity_Type_I", "Obesity_Type_II", "Obesity_Type_III",
)
NUMERIC = ("Age", "Height", "Weight", "FCVC", "NCP", "CH2O", "FAF", "TUE")
CATEGORICAL = (
    "Gender", "family_history_with_overweight", "FAVC", "CAEC",
    "SMOKE", "SCC", "CALC", "MTRANS",
)
