# =============================================================================
# utils/preprocessing.py
# Pure-Python preprocessing functions — no Streamlit calls.
# Keeping ML logic here makes it independently testable and reusable.
# =============================================================================

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split

from utils.exceptions import PreprocessingError
from utils.validation import (
    drop_sparse_columns,
    validate_preprocessing_config,
)


def handle_missing_values(X: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing values column by column:
      - Numerical columns  → median  (robust to outliers)
      - Categorical columns → mode   (most frequent category)
    """
    X = X.copy()
    num_cols = X.select_dtypes(include=np.number).columns
    cat_cols = X.select_dtypes(include="object").columns

    for col in num_cols:
        if X[col].isna().any():
            X[col] = X[col].fillna(X[col].median())

    for col in cat_cols:
        if X[col].isna().any():
            mode = X[col].mode()
            if mode.empty:
                raise PreprocessingError(
                    f"Column **{col}** is entirely empty and cannot be imputed."
                )
            X[col] = X[col].fillna(mode.iloc[0])

    return X


def encode_features(X: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """Label-encode every categorical (object) column."""
    X = X.copy()
    label_encoders = {}
    cat_cols = X.select_dtypes(include="object").columns

    for col in cat_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        label_encoders[col] = le

    return X, label_encoders


def encode_target(y: pd.Series) -> tuple[np.ndarray, LabelEncoder | None]:
    """Encode the target column if it is categorical."""
    if y.dtype == "object" or str(y.dtype) == "category":
        le = LabelEncoder()
        y_encoded = le.fit_transform(y.astype(str))
        return y_encoded, le

    return y.to_numpy(), None


def scale_features(X: pd.DataFrame) -> tuple[pd.DataFrame, StandardScaler]:
    """Fit StandardScaler on X; return scaled frame and fitted scaler."""
    if X.empty or X.shape[1] == 0:
        raise PreprocessingError("No features available to scale after preprocessing.")

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    return pd.DataFrame(X_scaled, columns=X.columns), scaler


def run_preprocessing_pipeline(
    df: pd.DataFrame,
    target_col: str,
    drop_cols: list[str],
) -> dict:
    """
    Orchestrates preprocessing and returns artefacts for session state.
    Raises PreprocessingError with a user-friendly message on failure.
    """
    validate_preprocessing_config(df, target_col, drop_cols)

    warnings: list[str] = []

    # 1. Drop user-selected columns
    df = df.drop(columns=drop_cols, errors="ignore").copy()

    if target_col not in df.columns:
        raise PreprocessingError(f"Target column **{target_col}** is missing after dropping columns.")

    # 2. Drop extremely sparse feature columns (never drop target)
    df, sparse_dropped = drop_sparse_columns(df, exclude_cols=[target_col])
    if sparse_dropped:
        warnings.append(
            "Dropped sparse columns (>90% missing): "
            + ", ".join(f"`{c}`" for c in sparse_dropped)
        )

    validate_preprocessing_config(df, target_col, drop_cols=[])

    # 3. Separate features and target
    X = df.drop(columns=[target_col])
    y = df[target_col].copy()

    if y.isna().all():
        raise PreprocessingError(f"Target **{target_col}** has no valid values.")

    if y.isna().any():
        mode = y.mode()
        fill = mode.iloc[0] if not mode.empty else 0
        y = y.fillna(fill)
        warnings.append(f"Imputed missing values in target **{target_col}**.")

    # 4. Impute feature missing values
    X = handle_missing_values(X)

    # 5. Encode categoricals
    X, label_encoders = encode_features(X)

    # 6. Encode target
    y_encoded, target_encoder = encode_target(y)
    target_classes = (
        target_encoder.classes_.tolist()
        if target_encoder
        else sorted(set(y_encoded.tolist()))
    )

    # 7. Scale features
    X_scaled, scaler = scale_features(X)

    # 8. Train/test split (stratified when possible)
    try:
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
        )
    except ValueError:
        warnings.append(
            "Stratified split was not possible (class imbalance). Using a random 80/20 split."
        )
        X_train, X_test, y_train, y_test = train_test_split(
            X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=None
        )

    return {
        "X_train":            X_train,
        "X_test":             X_test,
        "y_train":            y_train,
        "y_test":             y_test,
        "scaler":             scaler,
        "label_encoders":     label_encoders,
        "target_encoder":     target_encoder,
        "feature_cols":       X.columns.tolist(),
        "target_col":         target_col,
        "target_classes":     target_classes,
        "preprocessing_done": True,
        "dropped_sparse_cols": sparse_dropped,
        "preprocess_warnings": warnings,
    }
