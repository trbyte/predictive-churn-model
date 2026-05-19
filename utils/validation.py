# =============================================================================
# utils/validation.py — Defensive checks before load / preprocess / train
# =============================================================================

from __future__ import annotations

import pandas as pd

from utils.exceptions import DataLoadError, PreprocessingError

# Columns with more than this fraction of missing values are dropped automatically.
SPARSE_COLUMN_THRESHOLD = 0.90
MIN_ROWS = 10
MIN_CLASSES = 2
MIN_SAMPLES_PER_CLASS = 2


def validate_upload_bytes(file_bytes: bytes | None, file_name: str | None) -> None:
    """Raise DataLoadError if the upload payload is unusable."""
    if not file_bytes:
        raise DataLoadError("The uploaded file is empty. Please choose a non-empty file.")

    if file_name:
        lower = file_name.lower()
        if not lower.endswith((".csv", ".xlsx", ".xls")):
            raise DataLoadError(
                f"**{file_name}** is not a supported format. "
                "Upload a `.csv`, `.xlsx`, or `.xls` file."
            )


# Backward-compatible alias
validate_csv_bytes = validate_upload_bytes


def validate_dataframe(df: pd.DataFrame) -> None:
    """Raise DataLoadError if the parsed frame is not suitable for modeling."""
    if df is None or df.empty:
        raise DataLoadError("The file has no rows. Please upload a dataset with data.")

    if len(df.columns) < 2:
        raise DataLoadError(
            "The dataset must have at least two columns "
            "(one target and at least one feature)."
        )



def drop_sparse_columns(
    df: pd.DataFrame,
    exclude_cols: list[str] | None = None,
    threshold: float = SPARSE_COLUMN_THRESHOLD,
) -> tuple[pd.DataFrame, list[str]]:
    """
    Drop feature columns where missing values exceed `threshold`.
    Target and user-excluded columns are never dropped here.
    """
    exclude = set(exclude_cols or [])
    dropped = []

    for col in df.columns:
        if col in exclude:
            continue
        null_rate = df[col].isna().mean()
        if null_rate >= threshold:
            dropped.append(col)

    if dropped:
        df = df.drop(columns=dropped)

    return df, dropped


def validate_preprocessing_config(
    df: pd.DataFrame,
    target_col: str,
    drop_cols: list[str],
) -> None:
    """Raise PreprocessingError before the pipeline runs."""
    if target_col not in df.columns:
        raise PreprocessingError(
            f"Target column **{target_col}** was not found. "
            "It may have been dropped or renamed — pick another target."
        )

    for col in drop_cols:
        if col not in df.columns:
            raise PreprocessingError(
                f"Column **{col}** is listed to drop but does not exist in the dataset."
            )

    if target_col in drop_cols:
        raise PreprocessingError(
            "The target column cannot also be in the drop list. "
            "Remove it from **Columns to Drop**."
        )

    feature_cols = [c for c in df.columns if c != target_col and c not in drop_cols]
    if not feature_cols:
        raise PreprocessingError(
            "No feature columns remain after dropping columns. "
            "Keep at least one predictor besides the target."
        )

    if len(df) < MIN_ROWS:
        raise PreprocessingError(
            f"The dataset has only {len(df)} rows. "
            f"At least {MIN_ROWS} rows are recommended for a stable train/test split."
        )

    y = df[target_col].dropna()
    if y.nunique() < MIN_CLASSES:
        raise PreprocessingError(
            f"Target **{target_col}** has fewer than {MIN_CLASSES} unique classes. "
            "Classification requires at least two classes."
        )

    class_counts = y.value_counts()
    tiny = class_counts[class_counts < MIN_SAMPLES_PER_CLASS]
    if not tiny.empty:
        labels = ", ".join(str(i) for i in tiny.index.tolist()[:5])
        raise PreprocessingError(
            f"Some target classes have too few samples (need ≥{MIN_SAMPLES_PER_CLASS} each). "
            f"Examples: {labels}. Collect more data or merge rare classes."
        )
