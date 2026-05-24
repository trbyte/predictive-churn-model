# =============================================================================
# views/training.py
# =============================================================================

import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt

from utils.ui import render_step_header, info_box, require_step
from utils.models import (
    get_model_cached,
    train_model,
    evaluate_model,
    plot_confusion_matrix,
    compare_all_models,
    best_model_by_f1,
    plot_metric_comparison,
)
from utils.constants import DEFAULT_COMPARE_CONFIGS
from utils.icons import COMPARE, PLAY


MODEL_OPTIONS = {
    "K-Nearest Neighbors (KNN)":          "KNN",
    "Support Vector Machine (SVM)":        "SVM",
    "Artificial Neural Network (ANN/MLP)": "ANN",
}


def render():
    render_step_header(
        3,
        "Model Training",
        "Compare KNN, SVM, and ANN, then review evaluation metrics.",
        icon_key="train",
    )

    if not require_step("preprocess"):
        st.stop()

    X_train, X_test = st.session_state["X_train"], st.session_state["X_test"]
    y_train, y_test = st.session_state["y_train"], st.session_state["y_test"]

    # ── Algorithm reference cards ────────────────────────────────────────────
    _render_algorithm_descriptions()

    tab_compare, tab_train, tab_results = st.tabs([
        "Compare models",
        "Train one model",
        "Results",
    ])

    with tab_compare:
        _render_comparison_tab(X_train, y_train, X_test, y_test)

    with tab_train:
        _render_individual_training(X_train, y_train, X_test, y_test)

    with tab_results:
        _render_results_tab()


def _render_comparison_tab(X_train, y_train, X_test, y_test):
    with st.container(border=True):
        st.markdown("**Compare KNN, SVM, and ANN**")
        st.caption("Required project algorithms on the same train/test split.")

        if st.button("Train and compare all", type="primary", icon=COMPARE):
            with st.spinner("Training…"):
                try:
                    metrics, fitted = compare_all_models(X_train, y_train, X_test, y_test)
                except Exception:
                    st.error("Training failed. Check your data and try again.")
                    st.stop()

            best = best_model_by_f1(metrics)
            st.session_state.update({
                "model_comparison": metrics,
                "trained_models": fitted,
                "comparison_done": True,
                "best_model_name": best,
            })
            _set_active_model(best, fitted[best])
            st.success(f"Best model by F1: **{best}**", icon=":material/emoji_events:")

    if st.session_state.get("comparison_done"):
        _show_comparison_results()


def _show_comparison_results():
    metrics = st.session_state["model_comparison"]
    fitted  = st.session_state["trained_models"]
    best    = st.session_state["best_model_name"]

    df = pd.DataFrame(metrics).T.round(4)
    df["Rank"] = df["f1"].rank(ascending=False).astype(int)
    st.dataframe(
        df.style.highlight_max(
            subset=["accuracy", "precision", "recall", "f1"], color="#dbeafe"
        ),
        use_container_width=True,
    )

    metric = st.selectbox("Comparison chart", ["f1", "accuracy", "precision", "recall"])
    fig = plot_metric_comparison(metrics, metric)
    st.pyplot(fig)
    plt.close(fig)

    chosen = st.selectbox(
        "Model for prediction",
        list(metrics.keys()),
        index=list(metrics.keys()).index(best),
    )
    if st.button("Use for prediction", icon=":material/arrow_forward:"):
        _set_active_model(chosen, fitted[chosen])
        st.session_state["current_step"] = 4
        st.rerun()

    info_box(f"Recommended: **{best}** (highest F1 on the test set).")


def _set_active_model(name: str, bundle: dict):
    st.session_state["model"]        = bundle["model"]
    st.session_state["model_name"]   = name
    st.session_state["eval_results"] = bundle["eval_results"]


def _render_individual_training(X_train, y_train, X_test, y_test):
    with st.container(border=True):
        choice = st.selectbox("Algorithm", list(MODEL_OPTIONS.keys()))
        model_key = MODEL_OPTIONS[choice]
        kwargs = _hyperparameter_ui(model_key)

        if st.button("Train", type="primary", icon=PLAY):
            with st.spinner("Training…"):
                try:
                    model = get_model_cached(model_key, tuple(sorted(kwargs.items())))
                    model = train_model(model, X_train, y_train)
                    results = evaluate_model(model, X_test, y_test)
                except Exception:
                    st.error("Training failed.")
                    st.stop()

            st.session_state["model"]        = model
            st.session_state["model_name"]   = model_key
            st.session_state["eval_results"] = results
            st.success("Model trained.", icon=":material/check_circle:")


def _render_results_tab():
    if not st.session_state.get("eval_results"):
        st.info("Train or compare models first.", icon=":material/info:")
        return
    _show_evaluation(st.session_state["eval_results"], st.session_state["model_name"])


def _hyperparameter_ui(model_key: str) -> dict:
    if model_key == "KNN":
        return {"k": st.slider("k", 1, 25, 5)}
    if model_key == "SVM":
        c1, c2 = st.columns(2)
        with c1:
            C = st.select_slider("C", [0.01, 0.1, 1, 10, 100], value=1)
        with c2:
            kernel = st.selectbox("Kernel", ["rbf", "linear", "poly", "sigmoid"])
        return {"C": C, "kernel": kernel}
    raw = st.text_input("Hidden layers", "100, 50")
    max_iter = st.slider("Max iterations", 100, 1000, 300, 50)
    hidden = tuple(int(x.strip()) for x in raw.split(","))
    return {"hidden_layer_sizes": hidden, "max_iter": max_iter}


def _show_evaluation(results: dict, model_name: str):
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Accuracy",  f"{results['accuracy']:.4f}")
    c2.metric("Precision", f"{results['precision']:.4f}")
    c3.metric("Recall",    f"{results['recall']:.4f}")
    c4.metric("F1",        f"{results['f1']:.4f}")

    target_enc = st.session_state["target_encoder"]
    labels = (
        target_enc.classes_.tolist()
        if target_enc is not None
        else [str(c) for c in sorted(set(st.session_state["y_test"]))]
    )
    fig = plot_confusion_matrix(results["confusion_matrix"], labels, model_name)
    st.pyplot(fig)
    plt.close(fig)


def _render_algorithm_descriptions():
    """
    Display plain-English descriptions of KNN, SVM, and ANN so evaluators
    can verify understanding without reading source code.
    """
    with st.expander("Algorithm Reference — KNN, SVM, and ANN", expanded=False):
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            <div style="border: 1px solid rgba(59,130,246,0.3); border-radius: 12px;
                        padding: 1.2rem; background: rgba(59,130,246,0.04); height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.75rem;">
                    <span class="material-symbols-outlined" style="color: #3b82f6;">scatter_plot</span>
                    <strong style="font-size: 1rem;">K-Nearest Neighbors</strong>
                </div>
                <div style="font-size: 0.83rem; line-height: 1.65;
                            color: var(--text-color); opacity: 0.85;">
                    <p style="margin: 0 0 0.5rem 0;">
                        KNN is a <strong>non-parametric, instance-based</strong> algorithm —
                        it stores all training examples and makes predictions by looking at
                        the <em>k</em> closest neighbors to a new data point (using Euclidean
                        distance), then takes a majority vote among those neighbors.
                    </p>
                    <p style="margin: 0 0 0.5rem 0;">
                        <strong>Key hyperparameter:</strong> <code>k</code> — smaller k makes
                        the model more sensitive to noise; larger k makes it smoother but may
                        underfit. Feature scaling (StandardScaler) is essential because KNN
                        relies on distance.
                    </p>
                    <p style="margin: 0; color: #3b82f6; font-size: 0.8rem;">
                        ✦ Simple · No training phase · Sensitive to scale
                    </p>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col2:
            st.markdown("""
            <div style="border: 1px solid rgba(139,92,246,0.3); border-radius: 12px;
                        padding: 1.2rem; background: rgba(139,92,246,0.04); height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.75rem;">
                    <span class="material-symbols-outlined" style="color: #8b5cf6;">space_dashboard</span>
                    <strong style="font-size: 1rem;">Support Vector Machine</strong>
                </div>
                <div style="font-size: 0.83rem; line-height: 1.65;
                            color: var(--text-color); opacity: 0.85;">
                    <p style="margin: 0 0 0.5rem 0;">
                        SVM finds the <strong>optimal hyperplane</strong> that best separates
                        classes by maximizing the margin between the nearest data points
                        (support vectors) of each class. The <strong>RBF kernel</strong>
                        maps data into a higher-dimensional space to handle non-linear
                        boundaries.
                    </p>
                    <p style="margin: 0 0 0.5rem 0;">
                        <strong>Key hyperparameters:</strong> <code>C</code> controls the
                        trade-off between a wide margin and misclassification penalty;
                        <code>kernel</code> determines the shape of the decision boundary.
                    </p>
                    <p style="margin: 0; color: #8b5cf6; font-size: 0.8rem;">
                        ✦ Effective in high dimensions · Robust · Slower on large data
                    </p>
                </div>
            </div>
            """, unsafe_allow_html=True)

        with col3:
            st.markdown("""
            <div style="border: 1px solid rgba(16,185,129,0.3); border-radius: 12px;
                        padding: 1.2rem; background: rgba(16,185,129,0.04); height: 100%;">
                <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.75rem;">
                    <span class="material-symbols-outlined" style="color: #10b981;">hub</span>
                    <strong style="font-size: 1rem;">Artificial Neural Network</strong>
                </div>
                <div style="font-size: 0.83rem; line-height: 1.65;
                            color: var(--text-color); opacity: 0.85;">
                    <p style="margin: 0 0 0.5rem 0;">
                        ANN (implemented as an MLP — Multi-Layer Perceptron) consists of an
                        input layer, one or more <strong>hidden layers</strong> of neurons with
                        activation functions, and an output layer. Each neuron applies a weighted
                        sum plus bias, passed through ReLU activation. The network learns by
                        backpropagating prediction errors and adjusting weights with Adam optimizer.
                    </p>
                    <p style="margin: 0 0 0.5rem 0;">
                        <strong>Key hyperparameters:</strong> <code>hidden_layer_sizes</code>
                        (e.g. 100, 50 means two layers) and <code>max_iter</code>. Early
                        stopping is enabled to prevent overfitting.
                    </p>
                    <p style="margin: 0; color: #10b981; font-size: 0.8rem;">
                        ✦ Learns complex patterns · Most flexible · Requires more data
                    </p>
                </div>
            </div>
            """, unsafe_allow_html=True)