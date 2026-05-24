# =============================================================================
# utils/preprocessing.py
# Pure-Python preprocessing functions — no Streamlit calls.
# Keeping ML logic here makes it independently testable and reusable.
# =============================================================================

import numpy as np
import pandas as pd
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.model_selection import train_test_split


def handle_missing_values(X: pd.DataFrame) -> pd.DataFrame:
    """
    Fill missing values column by column:
      - Numerical columns  → median  (robust to outliers)
      - Categorical columns → mode   (most frequent category)

    Returns the imputed DataFrame (operates on a copy).
    """
    X = X.copy()
    num_cols = X.select_dtypes(include=np.number).columns
    cat_cols = X.select_dtypes(include="object").columns

    for col in num_cols:
        X[col].fillna(X[col].median(), inplace=True)

    for col in cat_cols:
        X[col].fillna(X[col].mode()[0], inplace=True)

    return X


def encode_features(X: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Label-encode every categorical (object) column.

    Returns:
        X_encoded     — DataFrame with integer-encoded categoricals
        label_encoders — {column_name: fitted LabelEncoder}
                         stored so the prediction page can reuse them.
    """
    X = X.copy()
    label_encoders = {}
    cat_cols = X.select_dtypes(include="object").columns

    for col in cat_cols:
        le = LabelEncoder()
        X[col] = le.fit_transform(X[col].astype(str))
        label_encoders[col] = le

    return X, label_encoders


def encode_target(y: pd.Series) -> tuple[np.ndarray, LabelEncoder | None]:
    """
    Encode the target column if it is categorical.

    Returns:
        y_encoded      — numpy array of integer class labels
        target_encoder — fitted LabelEncoder (None if target was already numeric)
    """
    if y.dtype == "object" or str(y.dtype) == "category":
        le = LabelEncoder()
        y_encoded = le.fit_transform(y.astype(str))
        return y_encoded, le

    return y.to_numpy(), None


def scale_features(X: pd.DataFrame) -> tuple[pd.DataFrame, StandardScaler]:
    """
    Fit a StandardScaler on X and return the scaled DataFrame plus the
    fitted scaler (needed to transform single-row prediction inputs later).
    """
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_scaled = pd.DataFrame(X_scaled, columns=X.columns)
    return X_scaled, scaler


def run_preprocessing_pipeline(
    df: pd.DataFrame,
    target_col: str,
    drop_cols: list[str],
) -> dict:
    """
    Orchestrates the full preprocessing sequence and returns a results dict
    that the preprocessing page stores into session state.

    Steps:
        1. Drop user-selected columns
        2. Separate features (X) and target (y)
        3. Impute missing values
        4. Encode categorical features
        5. Encode target (if categorical)
        6. Scale features
        7. Stratified 80/20 train/test split
    """
    # 1. Drop irrelevant columns
    df = df.drop(columns=drop_cols, errors="ignore").copy()

    # 2. Split into features and target
    X = df.drop(columns=[target_col])
    y = df[target_col].copy()

    # Handle missing values in target
    y.fillna(y.mode()[0], inplace=True)

    # 3. Impute missing values in features
    X = handle_missing_values(X)

    # 4. Encode categorical feature columns
    X, label_encoders = encode_features(X)

    # 5. Encode target column
    y_encoded, target_encoder = encode_target(y)
    target_classes = (
        target_encoder.classes_.tolist()
        if target_encoder
        else sorted(set(y_encoded.tolist()))
    )

    # 6. Scale all features to zero mean / unit variance
    X_scaled, scaler = scale_features(X)

    # 7. Stratified 80/20 split (stratify preserves class ratios in both sets)
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled, y_encoded, test_size=0.2, random_state=42, stratify=y_encoded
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
    }
