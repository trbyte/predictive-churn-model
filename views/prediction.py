# =============================================================================
# views/prediction.py
# =============================================================================

import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

from utils.ui import render_step_header, require_step
from utils.icons import PREDICT


def render():
    render_step_header(
        4,
        "Prediction",
        "Enter customer attributes and get a churn prediction.",
        icon_key="predict",
    )

    if not require_step("model"):
        st.stop()

    model        = st.session_state["model"]
    scaler       = st.session_state["scaler"]
    le_map       = st.session_state["label_encoders"]
    target_enc   = st.session_state["target_encoder"]
    feature_cols = st.session_state["feature_cols"]
    model_name   = st.session_state["model_name"]
    df_raw       = st.session_state["df_raw"]

    st.caption(f"Active model: **{model_name}**")

    with st.container(border=True):
        input_values = _build_input_form(feature_cols, le_map, df_raw)

    if st.button("Predict", type="primary", icon=PREDICT, use_container_width=True):
        try:
            row_df = _build_row_dataframe(input_values, feature_cols, le_map)
            row_scaled = scaler.transform(row_df)
            pred = model.predict(row_scaled)[0]
            label = _decode(pred, target_enc)
            conf = ""
            if hasattr(model, "predict_proba"):
                conf = f" (confidence: {model.predict_proba(row_scaled)[0].max() * 100:.1f}%)"

            st.success(f"**Prediction:** {label}{conf}", icon=":material/flag:")

            if hasattr(model, "predict_proba"):
                _proba_chart(model, row_scaled, label, target_enc)

            with st.expander("Encoded input"):
                st.dataframe(row_df, use_container_width=True)

        except Exception:
            st.error("Prediction failed. Check your inputs.")

    if st.button("Upload a new file", icon=":material/upload_file:", use_container_width=True, type="secondary"):
        st.session_state.clear()
        st.rerun()


def _build_input_form(feature_cols, le_map, df_raw) -> dict:
    values = {}
    for i in range(0, len(feature_cols), 3):
        cols = st.columns(min(3, len(feature_cols) - i))
        for col_widget, name in zip(cols, feature_cols[i : i + 3]):
            with col_widget:
                if name in le_map:
                    values[name] = st.selectbox(name, le_map[name].classes_.tolist(), key=f"p_{name}")
                else:
                    default = float(df_raw[name].median()) if name in df_raw.columns else 0.0
                    values[name] = st.number_input(name, value=default, key=f"p_{name}")
    return values


def _build_row_dataframe(values, feature_cols, le_map) -> pd.DataFrame:
    row = {}
    for col in feature_cols:
        val = values[col]
        row[col] = le_map[col].transform([str(val)])[0] if col in le_map else float(val)
    return pd.DataFrame([row], columns=feature_cols)


def _decode(encoded, target_enc) -> str:
    if target_enc is not None:
        return str(target_enc.inverse_transform([encoded])[0])
    return str(encoded)


def _proba_chart(model, row_scaled, pred_label, target_enc):
    labels = target_enc.classes_.tolist() if target_enc else [str(c) for c in model.classes_]
    probs = model.predict_proba(row_scaled)[0] * 100
    pdf = pd.DataFrame({"Class": labels, "Probability (%)": probs}).sort_values("Probability (%)")

    fig, ax = plt.subplots(figsize=(7, max(2, len(labels) * 0.5)))
    colors = ["#0ea5e9" if c == str(pred_label) else "#cbd5e1" for c in pdf["Class"]]
    ax.barh(pdf["Class"], pdf["Probability (%)"], color=colors)
    ax.set_xlabel("Probability (%)")
    ax.invert_yaxis()
    plt.tight_layout()
    st.pyplot(fig)
    plt.close(fig)
