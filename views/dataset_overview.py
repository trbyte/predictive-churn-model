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
    # Custom Hero Banner and Stats Strip
    st.markdown("""
    <div class="white-surface-card" style="padding: 0; overflow: hidden; margin-bottom: 2rem; border-radius: 22px;">
        <div style="background: linear-gradient(135deg, #0d1b2e 0%, #1e3a8a 100%); padding: 2.5rem; color: white;">
            <div style="display: flex; justify-content: space-between; align-items: flex-start;">
                <div style="display: flex; align-items: center; gap: 1.2rem;">
                    <div style="background: rgba(59, 130, 246, 0.2); border: 1px solid rgba(59, 130, 246, 0.5); width: 56px; height: 56px; border-radius: 16px; display: flex; align-items: center; justify-content: center;">
                        <span class="material-symbols-outlined" style="color: #60a5fa; font-size: 28px;">dataset</span>
                    </div>
                    <div>
                        <h2 style="margin: 0 0 0.2rem 0; font-size: 1.6rem; font-weight: 700; color: white;">Customer Churn Prediction</h2>
                        <p style="margin: 0; color: #94a3b8; font-size: 1rem;">ML-powered churn modeling workflow</p>
                    </div>
                </div>
                <div style="background: rgba(255, 255, 255, 0.1); border: 1px solid rgba(255, 255, 255, 0.2); padding: 0.4rem 1.2rem; border-radius: 20px; font-size: 0.85rem; font-weight: 600; color: #e2e8f0;">
                    Step 1 of 4
                </div>
            </div>
            <p style="margin-top: 1.8rem; margin-bottom: 0; color: #cbd5e1; font-size: 1rem; line-height: 1.6;">
                Upload your customer dataset to begin. The workflow will guide you through preprocessing, model training, and generating churn predictions. Your data should include one row per customer with a binary churn label column.
            </p>
        </div>
        <div style="display: flex; align-items: stretch; width: 100%; padding: 1.5rem 0;">
            <div style="display: flex; gap: 18px; align-items: center; flex: 1; justify-content: center;">
                <span class="material-symbols-outlined" style="color: #94a3b8; font-size: 32px;">table_chart</span>
                <div>
                    <div style="font-weight: 700; font-size: 1.15rem; color: var(--text-color);">CSV / XLSX</div>
                    <div style="font-size: 0.9rem; color: var(--text-color); opacity: 0.6;">Supported formats</div>
                </div>
            </div>
            <div style="width: 1px; background: rgba(128,128,128,0.2);"></div>
            <div style="display: flex; gap: 18px; align-items: center; flex: 1; justify-content: center;">
                <span class="material-symbols-outlined" style="color: #f59e0b; font-size: 32px;">bolt</span>
                <div>
                    <div style="font-weight: 700; font-size: 1.15rem; color: var(--text-color);">200 MB</div>
                    <div style="font-size: 0.9rem; color: var(--text-color); opacity: 0.6;">Max file size</div>
                </div>
            </div>
            <div style="width: 1px; background: rgba(128,128,128,0.2);"></div>
            <div style="display: flex; gap: 18px; align-items: center; flex: 1; justify-content: center;">
                <span class="material-symbols-outlined" style="color: #ef4444; font-size: 32px;">lock</span>
                <div>
                    <div style="font-weight: 700; font-size: 1.15rem; color: var(--text-color);">Encrypted</div>
                    <div style="font-size: 0.9rem; color: var(--text-color); opacity: 0.6;">Data transfer</div>
                </div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="margin-top: 1rem; margin-bottom: 1.5rem;">
        <span style="background: rgba(14, 165, 233, 0.1); color: #0ea5e9; padding: 0.35rem 0.85rem; border-radius: 12px; font-size: 1.25rem; font-weight: 700; letter-spacing: 0.20em;">STEP 01</span>
        <h3 style="margin: 0.85rem 0 0.25rem 0; font-size: 1.5rem; font-weight: 700; color: var(--text-color);">Upload Dataset</h3>
        <p style="margin: 0; color: var(--text-color); opacity: 0.7; font-size: 0.95rem;">Import data with one row per customer and a churn label column.</p>
    </div>
    """, unsafe_allow_html=True)

    uploaded_file = st.file_uploader(
        "Dataset file",
        type=["csv", "xlsx", "xls"],
        label_visibility="collapsed"
    )

    st.markdown("<br>", unsafe_allow_html=True)
    tip1, tip2, tip3 = st.columns(3)
    with tip1:
        st.markdown("""
        <div class="tip-box">
            <span class="material-symbols-outlined" style="color: #10b981; font-size: 26px;">table_rows</span>
            <div>
                <div class="tip-title">Row format</div>
                <div class="tip-text">One row per unique customer with consistent identifiers</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with tip2:
        st.markdown("""
        <div class="tip-box">
            <span class="material-symbols-outlined" style="color: #f59e0b; font-size: 26px;">label</span>
            <div>
                <div class="tip-title">Label column</div>
                <div class="tip-text">Include a binary churn label (0 = retained, 1 = churned)</div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    with tip3:
        st.markdown("""
        <div class="tip-box">
            <span class="material-symbols-outlined" style="color: #ef4444; font-size: 26px;">format_list_numbered</span>
            <div>
                <div class="tip-title">Min. rows</div>
                <div class="tip-text">At least 500 rows recommended for reliable model training</div>
            </div>
        </div>
        """, unsafe_allow_html=True)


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
