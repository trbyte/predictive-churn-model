# =============================================================================
# utils/models.py
# Model factory + evaluation helpers — no Streamlit calls.
# Adding a new algorithm means adding one entry to MODELS and one builder fn.
# =============================================================================

import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st

from sklearn.neighbors import KNeighborsClassifier
from sklearn.svm import SVC
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, confusion_matrix,
)

from utils.constants import DEFAULT_COMPARE_CONFIGS


# =============================================================================
# MODEL FACTORY
# =============================================================================

def build_knn(k: int = 5) -> KNeighborsClassifier:
    """
    K-Nearest Neighbours.
    - Simple, non-parametric, instance-based learner.
    - Sensitive to feature scale → must be used after StandardScaler.
    """
    return KNeighborsClassifier(n_neighbors=k)


def build_svm(C: float = 1.0, kernel: str = "rbf") -> SVC:
    """
    Support Vector Machine.
    - probability=True enables predict_proba (needed for confidence charts).
    - Scales well with high-dimensional data after feature scaling.
    """
    return SVC(C=C, kernel=kernel, probability=True, random_state=42)


def build_ann(hidden_layer_sizes: tuple = (100, 50), max_iter: int = 300) -> MLPClassifier:
    """
    Multi-Layer Perceptron (Artificial Neural Network).
    - early_stopping=True monitors a held-out validation set to prevent
      overfitting; training stops when validation loss stops improving.
    - random_state for reproducibility.
    """
    return MLPClassifier(
        hidden_layer_sizes=hidden_layer_sizes,
        max_iter=max_iter,
        early_stopping=True,
        random_state=42,
    )


def get_model(name: str, **kwargs):
    """
    Dispatcher that maps a human-readable model name to a builder function.
    Extend this dict to add new models without touching any page code.
    """
    builders = {
        "KNN": build_knn,
        "SVM": build_svm,
        "ANN": build_ann,
    }
    if name not in builders:
        raise ValueError(f"Unknown model '{name}'. Choose from {list(builders.keys())}.")
    return builders[name](**kwargs)


@st.cache_resource(show_spinner=False)
def get_model_cached(name: str, params_key: tuple):
    """
    Cache untrained model instances by (name, hyperparameters).
    Fitted models are stored in session_state after training.
    """
    return get_model(name, **dict(params_key))


# =============================================================================
# TRAINING
# =============================================================================

def train_model(model, X_train, y_train):
    """Fit the model and return it (simple wrapper for clarity)."""
    model.fit(X_train, y_train)
    return model


# =============================================================================
# EVALUATION
# =============================================================================

def evaluate_model(model, X_test, y_test) -> dict:
    """
    Run inference on the test set and compute four core metrics.
    average='weighted' handles both binary and multiclass targets correctly
    by weighting each class's score by its support (number of true instances).

    Returns a dict with metrics and the raw confusion matrix.
    """
    y_pred = model.predict(X_test)

    return {
        "accuracy":         accuracy_score(y_test, y_pred),
        "precision":        precision_score(y_test, y_pred, average="weighted", zero_division=0),
        "recall":           recall_score(y_test, y_pred, average="weighted", zero_division=0),
        "f1":               f1_score(y_test, y_pred, average="weighted", zero_division=0),
        "confusion_matrix": confusion_matrix(y_test, y_pred),
        "y_pred":           y_pred,
    }


def compare_all_models(X_train, y_train, X_test, y_test, configs=None) -> tuple[dict, dict]:
    """
    Train and evaluate KNN, SVM, and ANN on the same split.
    Returns (metrics_by_model, fitted_models_by_model).
    """
    configs = configs or DEFAULT_COMPARE_CONFIGS
    metrics_by_model = {}
    fitted_models = {}

    for name, kwargs in configs.items():
        model = get_model(name, **kwargs)
        model = train_model(model, X_train, y_train)
        eval_result = evaluate_model(model, X_test, y_test)
        metrics_by_model[name] = {
            "accuracy":  eval_result["accuracy"],
            "precision": eval_result["precision"],
            "recall":    eval_result["recall"],
            "f1":        eval_result["f1"],
        }
        fitted_models[name] = {
            "model": model,
            "eval_results": eval_result,
        }

    return metrics_by_model, fitted_models


def best_model_by_f1(metrics_by_model: dict) -> str:
    """Return the model name with the highest F1-score."""
    return max(metrics_by_model, key=lambda m: metrics_by_model[m]["f1"])


def plot_metric_comparison(metrics_by_model: dict, metric: str = "f1") -> plt.Figure:
    """Bar chart comparing models on a single metric."""
    names = list(metrics_by_model.keys())
    values = [metrics_by_model[n][metric] for n in names]

    fig, ax = plt.subplots(figsize=(7, 4))
    colors = ["#0ea5e9" if v == max(values) else "#94a3b8" for v in values]
    bars = ax.bar(names, values, color=colors, edgecolor="#e2e8f0")
    ax.set_ylim(0, 1.05)
    ax.set_ylabel(metric.capitalize())
    ax.set_title(f"Model Comparison — {metric.capitalize()} (weighted)")
    for bar, val in zip(bars, values):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height() + 0.02,
            f"{val:.3f}",
            ha="center",
            fontsize=11,
        )
    plt.tight_layout()
    return fig


def plot_confusion_matrix(
    cm: np.ndarray,
    display_labels: list,
    model_name: str,
) -> plt.Figure:
    """
    Generate and return a Matplotlib figure of the confusion matrix.
    The figure is returned (not shown) so the page can pass it to st.pyplot().
    """
    n = len(display_labels)
    fig, ax = plt.subplots(figsize=(max(6, n), max(4, n - 1)))

    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=display_labels,
        yticklabels=display_labels,
        ax=ax,
        linewidths=0.5,
        linecolor="#e2e8f0",
    )
    ax.set_xlabel("Predicted Label", fontsize=12)
    ax.set_ylabel("True Label",      fontsize=12)
    ax.set_title(f"Confusion Matrix — {model_name}", fontsize=14, fontweight="bold")
    plt.tight_layout()
    return fig
