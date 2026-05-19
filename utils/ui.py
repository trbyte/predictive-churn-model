# =============================================================================
# utils/ui.py — Layout, navigation, and shared components
# =============================================================================

from __future__ import annotations

import streamlit as st

from project_config import PROJECT
from utils.constants import PAGES
from utils.session import has_dataset

NAV_ITEMS = [
    {
        "page": "1. Upload Dataset",
        "label": "Upload Dataset",
        "short": "Upload",
        "icon": ":material/upload_file:",
        "icon_html": "upload_file",
    },
    {
        "page": "2. Preprocessing",
        "label": "Preprocessing",
        "short": "Preprocess",
        "icon": ":material/tune:",
        "icon_html": "tune",
    },
    {
        "page": "3. Model Training",
        "label": "Model Training",
        "short": "Train",
        "icon": ":material/model_training:",
        "icon_html": "model_training",
    },
    {
        "page": "4. Prediction",
        "label": "Prediction",
        "short": "Predict",
        "icon": ":material/online_prediction:",
        "icon_html": "online_prediction",
    },
]


def apply_styles():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=IBM+Plex+Sans:wght@400;500;600;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&display=swap');

        :root {
            --brand: #0ea5e9;
            --brand-dark: #0284c7;
            --sidebar: #0f172a;
            --sidebar-border: #1e3a5f;
            --text-muted: #94a3b8;
        }

        html, body, [class*="css"] { font-family: 'IBM Plex Sans', sans-serif; }

        .material-symbols-outlined {
            font-family: 'Material Symbols Outlined';
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
            vertical-align: middle;
        }

        section[data-testid="stSidebar"] {
            background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
            border-right: 1px solid var(--sidebar-border);
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] small,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
            color: #e2e8f0 !important;
        }

        section[data-testid="stSidebar"] .sidebar-label {
            font-size: 0.7rem;
            font-weight: 600;
            letter-spacing: 0.08em;
            text-transform: uppercase;
            color: var(--text-muted) !important;
            margin: 0.5rem 0 0.35rem 0;
        }

        .sidebar-brand {
            padding: 0.25rem 0 0.5rem 0;
        }
        .sidebar-brand h2 {
            font-size: 1.05rem !important;
            font-weight: 700 !important;
            margin: 0 !important;
            color: #f8fafc !important;
        }
        .sidebar-brand p {
            font-size: 0.8rem !important;
            color: var(--text-muted) !important;
            margin: 0.2rem 0 0 !important;
        }

        .status-list { margin: 0.25rem 0 0.5rem 0; }
        .status-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.35rem 0;
            font-size: 0.82rem;
            color: #cbd5e1;
        }
        .status-item .material-symbols-outlined { font-size: 1.1rem; }
        .status-item.done { color: #e2e8f0; }
        .status-item.done .material-symbols-outlined { color: #34d399; }
        .status-item.pending .material-symbols-outlined { color: #64748b; }

        .main .block-container {
            padding-top: 1.25rem;
            max-width: 1080px;
        }

        .page-hero {
            background: linear-gradient(135deg, #f0f9ff 0%, #f8fafc 100%);
            border: 1px solid #e2e8f0;
            border-radius: 12px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1.25rem;
        }
        .page-hero h3 {
            margin: 0 0 0.35rem 0;
            font-size: 1.15rem;
            color: #0f172a;
        }
        .page-hero p {
            margin: 0;
            color: #475569;
            font-size: 0.92rem;
        }

        .section-header {
            display: flex;
            align-items: center;
            gap: 10px;
            background: linear-gradient(90deg, #1e3a5f 0%, #0f172a 100%);
            color: #7dd3fc !important;
            padding: 12px 18px;
            border-radius: 10px;
            font-size: 1rem;
            font-weight: 600;
            margin-bottom: 1.25rem;
        }
        .section-header .material-symbols-outlined {
            color: #7dd3fc;
            font-size: 1.25rem;
        }

        .info-box {
            background: #f0f9ff;
            border: 1px solid #bae6fd;
            border-left: 4px solid var(--brand);
            padding: 12px 16px;
            border-radius: 8px;
            font-size: 0.9rem;
            color: #0c4a6e;
            margin-bottom: 1rem;
        }

        [data-testid="stMetric"] {
            background: #f8fafc;
            border: 1px solid #e2e8f0;
            border-radius: 10px;
            padding: 0.65rem 0.85rem;
        }

        div[data-testid="stButton"] > button[kind="primary"] {
            background: var(--brand) !important;
            border-color: var(--brand-dark) !important;
        }
    </style>
    """, unsafe_allow_html=True)


def _init_nav_page():
    if "current_page" not in st.session_state:
        st.session_state["current_page"] = PAGES[0]


def sidebar_nav() -> str:
    _init_nav_page()
    current = st.session_state["current_page"]

    st.sidebar.markdown(
        f"""
        <div class="sidebar-brand">
            <h2>{PROJECT["title"]}</h2>
            <p>{PROJECT["tagline"]}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown('<p class="sidebar-label">Workflow</p>', unsafe_allow_html=True)

    for item in NAV_ITEMS:
        is_active = current == item["page"]
        if st.sidebar.button(
            item["label"],
            key=f"nav_{item['page']}",
            icon=item["icon"],
            use_container_width=True,
            type="primary" if is_active else "secondary",
        ):
            st.session_state["current_page"] = item["page"]
            st.rerun()

    st.sidebar.markdown("---")
    st.sidebar.markdown('<p class="sidebar-label">Progress</p>', unsafe_allow_html=True)
    _render_progress_checklist()
    _render_requirements_expander()

    return st.session_state["current_page"]


def _progress_items() -> list[tuple[str, str, bool]]:
    return [
        ("upload_file", "Dataset uploaded", has_dataset()),
        ("tune", "Data preprocessed", bool(st.session_state.get("preprocessing_done"))),
        ("model_training", "Model trained", st.session_state.get("model") is not None),
        ("online_prediction", "Ready to predict", st.session_state.get("model") is not None),
    ]


def _render_progress_checklist():
    rows = []
    for icon, label, done in _progress_items():
        state = "done" if done else "pending"
        sym = "check_circle" if done else "trip_origin"
        rows.append(
            f'<div class="status-item {state}">'
            f'<span class="material-symbols-outlined">{sym}</span>'
            f"<span>{label}</span></div>"
        )
    st.sidebar.markdown(f'<div class="status-list">{"".join(rows)}</div>', unsafe_allow_html=True)

    done = _count_steps_done()
    st.sidebar.progress(done / 3)
    st.sidebar.caption(f"{done} of 3 core steps complete")


def _project_requirement_status() -> list[tuple[str, bool]]:
    """Maps IS 108 PDF Section V requirements to app state."""
    uploaded = has_dataset()
    preprocessed = bool(st.session_state.get("preprocessing_done"))
    compared = bool(st.session_state.get("comparison_done"))
    has_model = st.session_state.get("model") is not None
    has_eval = st.session_state.get("eval_results") is not None

    return [
        ("CSV / Excel import", uploaded),
        ("Dataset preview & info", uploaded),
        ("Missing values handled", preprocessed),
        ("Encoding & scaling", preprocessed),
        ("Train / test split", preprocessed),
        ("KNN, SVM, ANN implemented", compared or has_model),
        ("Model comparison", compared),
        ("Accuracy, Precision, Recall, F1", has_eval),
        ("Confusion matrix", has_eval),
        ("Prediction output", has_model),
    ]


def _render_requirements_expander():
    with st.sidebar.expander("Project requirements", expanded=False):
        for label, met in _project_requirement_status():
            sym = "check_circle" if met else "radio_button_unchecked"
            color = "#34d399" if met else "#64748b"
            st.markdown(
                f'<div style="display:flex;align-items:center;gap:6px;margin:4px 0;font-size:0.78rem;color:#cbd5e1;">'
                f'<span class="material-symbols-outlined" style="font-size:1rem;color:{color};">{sym}</span>'
                f"<span>{label}</span></div>",
                unsafe_allow_html=True,
            )


def render_page_hero(description: str):
    st.markdown(
        f"""
        <div class="page-hero">
            <h3>{PROJECT["title"]}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_step_header(step: int, title: str, description: str, icon_key: str = "dataset"):
    from utils.icons import SYM
    sym = SYM.get(icon_key, "article")
    st.markdown(
        f"""
        <div class="section-header">
            <span class="material-symbols-outlined">{sym}</span>
            <span>Step {step} — {title}</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption(description)


def _count_steps_done() -> int:
    n = 0
    if has_dataset():
        n += 1
    if st.session_state.get("preprocessing_done"):
        n += 1
    if st.session_state.get("model") is not None:
        n += 1
    return n


def section_header(title: str, icon_key: str = "dataset"):
    from utils.icons import SYM
    sym = SYM.get(icon_key, "article")
    st.markdown(
        f'<div class="section-header">'
        f'<span class="material-symbols-outlined">{sym}</span>'
        f"<span>{title}</span></div>",
        unsafe_allow_html=True,
    )


def info_box(text: str):
    st.markdown(f'<div class="info-box">{text}</div>', unsafe_allow_html=True)


def require_step(step: str) -> bool:
    guards = {
        "upload": (has_dataset(), "Upload a dataset in **Step 1** first."),
        "preprocess": (
            st.session_state.get("preprocessing_done"),
            "Complete **Step 2 — Preprocessing** first.",
        ),
        "model": (
            st.session_state.get("model") is not None,
            "Train or compare models in **Step 3** first.",
        ),
    }
    ok, msg = guards[step]
    if not ok:
        st.warning(msg, icon=":material/info:")
    return ok
