# =============================================================================
# utils/constants.py
# =============================================================================

ALLOWED_UPLOAD_EXTENSIONS = (".csv", ".xlsx", ".xls")

PAGES = [
    "1. Upload Dataset",
    "2. Preprocessing",
    "3. Model Training",
    "4. Prediction",
]

DEFAULT_COMPARE_CONFIGS = {
    "KNN": {"k": 5},
    "SVM": {"C": 1.0, "kernel": "rbf"},
    "ANN": {"hidden_layer_sizes": (100, 50), "max_iter": 300},
}
