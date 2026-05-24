# =============================================================================
# utils/session.py
# =============================================================================

import streamlit as st

from utils.constants import PAGES


def init_session_state():
    defaults = {
        "current_step":         1,
        "df_raw":               None,
        "upload_file_id":       None,
        "upload_filename":      None,
        "selected_features":    [],
        "df_processed":         None,
        "X_train":              None,
        "X_test":               None,
        "y_train":              None,
        "y_test":               None,
        "scaler":               None,
        "label_encoders":       {},
        "target_encoder":       None,
        "feature_cols":         [],
        "target_col":           None,
        "target_classes":       None,
        "preprocessing_done":   False,
        "dropped_sparse_cols":  [],
        "preprocess_warnings":  [],
        "model":                None,
        "model_name":           None,
        "eval_results":         None,
        "model_comparison":     None,
        "trained_models":       {},
        "comparison_done":      False,
        "best_model_name":      None,
        "_show_step_warning":   False,
    }

    for key, default_value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = default_value


def has_dataset() -> bool:
    return st.session_state.get("df_raw") is not None


def reset_downstream(from_step: str):
    if from_step == "upload":
        keys = [
            "selected_features",
            "preprocessing_done", "df_processed",
            "X_train", "X_test", "y_train", "y_test",
            "scaler", "label_encoders", "target_encoder",
            "feature_cols", "target_col", "target_classes",
            "dropped_sparse_cols", "preprocess_warnings",
            "model", "model_name", "eval_results",
            "model_comparison", "trained_models",
            "comparison_done", "best_model_name",
        ]
        for k in keys:
            st.session_state[k] = {} if k in ("label_encoders", "trained_models") else (
                [] if k in ("feature_cols", "dropped_sparse_cols", "preprocess_warnings", "selected_features") else (
                    False if k in ("preprocessing_done", "comparison_done") else None
                )
            )

    elif from_step == "preprocess":
        st.session_state["model"]            = None
        st.session_state["model_name"]       = None
        st.session_state["eval_results"]     = None
        st.session_state["model_comparison"] = None
        st.session_state["trained_models"]   = {}
        st.session_state["comparison_done"]  = False
        st.session_state["best_model_name"]  = None
