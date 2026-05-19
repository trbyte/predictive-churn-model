# =============================================================================
# utils/io.py — Cached I/O helpers (CSV and Excel)
# =============================================================================

from __future__ import annotations

import io

import pandas as pd
import streamlit as st

from utils.exceptions import DataLoadError
from utils.validation import validate_upload_bytes, validate_dataframe


def _read_dataframe(file_bytes: bytes, file_name: str) -> pd.DataFrame:
    """Parse CSV or Excel bytes into a DataFrame."""
    lower = (file_name or "").lower()

    if lower.endswith((".xlsx", ".xls")):
        try:
            return pd.read_excel(io.BytesIO(file_bytes))
        except ImportError as exc:
            raise DataLoadError(
                "Excel support requires `openpyxl`. Run: `pip install openpyxl`"
            ) from exc
        except Exception as exc:
            raise DataLoadError(
                f"Could not read Excel file **{file_name}**. "
                "Ensure it is a valid `.xlsx` workbook with data in the first sheet."
            ) from exc

    try:
        return pd.read_csv(io.BytesIO(file_bytes))
    except pd.errors.EmptyDataError as exc:
        raise DataLoadError("The CSV file has no readable content.") from exc
    except pd.errors.ParserError as exc:
        raise DataLoadError(
            "Could not parse this CSV. Check for mismatched quotes, delimiters, "
            "or corrupted rows, then try again."
        ) from exc
    except UnicodeDecodeError as exc:
        raise DataLoadError(
            "Could not decode the file as UTF-8. Re-save the CSV as UTF-8 and upload again."
        ) from exc
    except Exception as exc:
        raise DataLoadError(
            f"Failed to read **{file_name}**. Ensure it is a valid comma-separated CSV."
        ) from exc


@st.cache_data(show_spinner="Loading dataset…")
def load_dataset_cached(file_bytes: bytes, file_name: str) -> pd.DataFrame:
    """Parse CSV/Excel once per upload; subsequent reruns read from cache."""
    validate_upload_bytes(file_bytes, file_name)
    df = _read_dataframe(file_bytes, file_name)
    validate_dataframe(df)
    return df


# Backward-compatible alias
load_csv_cached = load_dataset_cached
