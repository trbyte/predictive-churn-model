# =============================================================================
# views/dataset_overview.py
# =============================================================================

import streamlit as st
import pandas as pd

from project_config import PROJECT
from utils.exceptions import DataLoadError
from utils.io import load_dataset_cached
from utils.ui import render_page_hero, render_step_header
from utils.session import reset_downstream, has_dataset
from utils.icons import UPLOAD


def render():
    render_page_hero(
        "Upload customer data (CSV or Excel), then follow the workflow in the sidebar."
    )
    render_step_header(
        1,
        "Upload Dataset",
        "Import data with one row per customer and a churn label column.",
        icon_key="dataset",
    )

    uploaded_file = st.file_uploader(
        "Dataset file",
        type=["csv", "xlsx", "xls"],
        help="Supported: .csv, .xlsx, .xls",
    )

    if uploaded_file is None:
        if has_dataset():
            _show_dataset_summary(st.session_state["df_raw"])
        return

    file_bytes = uploaded_file.getvalue()
    file_name = uploaded_file.name or "upload.csv"
    file_id = f"{file_name}:{len(file_bytes)}"

    if st.session_state.get("upload_file_id") != file_id:
        try:
            df = load_dataset_cached(file_bytes, file_name)
        except DataLoadError as exc:
            st.error(str(exc))
            return
        except Exception:
            st.error("Could not read the file. Check the format and try again.")
            return

        reset_downstream("upload")
        st.session_state["df_raw"] = df
        st.session_state["upload_file_id"] = file_id
        st.session_state["upload_filename"] = file_name
        st.rerun()

    _show_dataset_summary(st.session_state["df_raw"])


def _show_dataset_summary(df: pd.DataFrame):
    st.success(
        f"**{st.session_state.get('upload_filename', 'Dataset')}** — "
        f"{df.shape[0]:,} rows, {df.shape[1]} columns",
        icon=":material/check_circle:",
    )

    hint = PROJECT["target_column_hint"]
    matches = [c for c in df.columns if hint.lower() in c.lower()]
    if matches:
        st.caption(f"Suggested target column: `{matches[0]}`")

    tab_preview, tab_columns, tab_stats = st.tabs(
        ["Preview", "Columns", "Statistics"]
    )

    with tab_preview:
        st.dataframe(df.head(100), use_container_width=True, height=320)

    with tab_columns:
        col_info = pd.DataFrame({
            "Column":   df.columns,
            "Type":     df.dtypes.values.astype(str),
            "Non-null": df.notnull().sum().values,
            "Null %":   (df.isnull().mean() * 100).round(1),
            "Unique":   df.nunique().values,
        })
        st.dataframe(col_info, use_container_width=True, hide_index=True)

    with tab_stats:
        num_cols = df.select_dtypes(include="number").columns.tolist()
        if num_cols:
            st.dataframe(df[num_cols].describe().T, use_container_width=True)
        cat_cols = df.select_dtypes(include="object").columns.tolist()
        if cat_cols:
            selected = st.selectbox("Categorical column", cat_cols, key="cat_col")
            st.dataframe(df[selected].value_counts().reset_index(), use_container_width=True)

    if st.button("Go to Preprocessing", type="primary", icon=":material/arrow_forward:"):
        st.session_state["current_page"] = "2. Preprocessing"
        st.rerun()
