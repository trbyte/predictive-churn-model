# =============================================================================
# views/preprocessing.py
# =============================================================================

import streamlit as st

from project_config import PROJECT
from utils.exceptions import PreprocessingError
from utils.ui import render_step_header, info_box, require_step
from utils.session import reset_downstream
from utils.preprocessing import run_preprocessing_pipeline
from utils.validation import validate_preprocessing_config
from utils.icons import PLAY


def render():
    render_step_header(
        2,
        "Preprocessing",
        "Select the churn target, choose features, and run the pipeline.",
        icon_key="preprocess",
    )

    if not require_step("upload"):
        st.stop()

    df = st.session_state["df_raw"]
    col_names = df.columns.tolist()
    hint = PROJECT["target_column_hint"]
    default_idx = next(
        (i for i, c in enumerate(col_names) if hint.lower() in c.lower()),
        0,
    )

    with st.container(border=True):
        st.markdown("**Target & features**")
        target_col = st.selectbox("Target column (churn label)", col_names, index=default_idx)

        candidate_features = [c for c in col_names if c != target_col]
        default_selected = st.session_state.get("selected_features") or candidate_features
        default_selected = [c for c in default_selected if c in candidate_features]

        selected_features = st.multiselect(
            "Features to include",
            options=candidate_features,
            default=default_selected or candidate_features,
        )

    drop_cols = [c for c in candidate_features if c not in selected_features]
    c1, c2 = st.columns(2)
    c1.metric("Selected", len(selected_features))
    c2.metric("Excluded", len(drop_cols))

    try:
        validate_preprocessing_config(df, target_col, drop_cols)
    except PreprocessingError as exc:
        st.warning(str(exc))

    if st.button("Run preprocessing", type="primary", icon=PLAY):
        if not selected_features:
            st.error("Select at least one feature.")
            st.stop()

        with st.spinner("Processing…"):
            try:
                results = run_preprocessing_pipeline(df, target_col, drop_cols)
            except PreprocessingError as exc:
                st.error(str(exc))
                st.stop()
            except Exception:
                st.error("Preprocessing failed.")
                st.stop()

        reset_downstream("preprocess")
        st.session_state["selected_features"] = selected_features
        for key, value in results.items():
            st.session_state[key] = value

        st.success("Preprocessing complete.", icon=":material/check_circle:")
        for msg in results.get("preprocess_warnings", []):
            st.warning(msg)

    if st.session_state["preprocessing_done"]:
        _show_summary()


def _show_summary():
    st.markdown("---")
    with st.container(border=True):
        st.markdown("**Summary**")
        m1, m2, m3, m4 = st.columns(4)
        m1.metric("Train rows", len(st.session_state["X_train"]))
        m2.metric("Test rows", len(st.session_state["X_test"]))
        m3.metric("Features", len(st.session_state["feature_cols"]))
        m4.metric("Classes", len(st.session_state["target_classes"]))
        st.caption("Features: " + ", ".join(st.session_state["feature_cols"]))

    info_box("Missing values handled · Encoded · Scaled · 80/20 train/test split")

    if st.button("Go to Model Training", type="primary", icon=":material/arrow_forward:"):
        st.session_state["current_page"] = "3. Model Training"
        st.rerun()
