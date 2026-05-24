# =============================================================================
# utils/ui.py — Layout, navigation, and shared components
# =============================================================================

from __future__ import annotations

import streamlit as st

from project_config import PROJECT
from utils.session import has_dataset

# Removed NAV_ITEMS as navigation is now handled via top step bar


def apply_styles():
    st.markdown("""
    <style>
        @import url('https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;500;600;700&family=DM+Mono:wght@400;500;700&display=swap');
        @import url('https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:opsz,wght,FILL,GRAD@24,400,0,0&display=swap');

        :root {
            --brand: #2563eb;
            --brand-dark: #1d4ed8;
            --brand-light: #eff6ff;
            --teal: #14b8a6;
            --sidebar: #0f172a;
            --sidebar-text: #94a3b8;
            --sidebar-border: #1e293b;
        }

        html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
        
        /* Force Streamlit app background */
        .stApp, [data-testid="stAppViewContainer"], [data-testid="stHeader"] {
            background-color: var(--secondary-background-color) !important;
        }

        .material-symbols-outlined {
            font-family: 'Material Symbols Outlined';
            font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24;
            vertical-align: middle;
        }

        section[data-testid="stSidebar"] {
<<<<<<< HEAD
            background: linear-gradient(180deg, #0f172a 0%, #111827 100%);
            border-right: 1px solid var(--sidebar-border);
=======
            background-color: var(--sidebar);
            border-right: 1px solid var(--sidebar-border);
            width: 360px !important;
            min-width: 360px !important;
            max-width: 360px !important;
        }

        /* Hide the sidebar collapse button, resizer, and pull content to top */
        [data-testid="stSidebarCollapseButton"],
        [data-testid="collapsedControl"],
        [data-testid="stSidebarResizer"],
        [class*="resizer"] {
            display: none !important;
            opacity: 0 !important;
            pointer-events: none !important;
            width: 0px !important;
        }
        
        [data-testid="stSidebarContent"],
        [data-testid="stSidebarUserContent"],
        section[data-testid="stSidebar"] > div {
            padding-top: 0rem !important;
            margin-top: 0rem !important;
>>>>>>> fd0abe0bce41a53b518f3fe087e3e92d9b02d02c
        }

        section[data-testid="stSidebar"] h1,
        section[data-testid="stSidebar"] h2,
        section[data-testid="stSidebar"] h3,
        section[data-testid="stSidebar"] p,
        section[data-testid="stSidebar"] label,
        section[data-testid="stSidebar"] small,
        section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
            color: #f8fafc !important;
        }

        section[data-testid="stSidebar"] .sidebar-label {
            font-size: 0.75rem;
            font-weight: 600;
            letter-spacing: 0.05em;
            text-transform: uppercase;
            color: var(--sidebar-text) !important;
            margin: 0.5rem 0 0.35rem 0;
        }

        .sidebar-brand {
            position: relative;
            padding: 0;
            margin-top: -3.5rem;
            margin-bottom: 1rem;
            z-index: 1;
        }
        .sidebar-brand-glow {
            position: absolute;
            top: -20px;
            left: -20px;
            width: 100px;
            height: 100px;
            background: radial-gradient(circle, rgba(20,184,166,0.15) 0%, rgba(13,27,46,0) 70%);
            z-index: -1;
            border-radius: 50%;
        }
        .sidebar-brand h2 {
            font-family: 'DM Mono', monospace !important;
            font-size: 1.2rem !important;
            font-weight: 700 !important;
            margin: 0 !important;
            color: #ffffff !important;
            display: flex;
            align-items: center;
            gap: 8px;
        }
        .sidebar-brand p {
            font-size: 0.8rem !important;
            color: var(--sidebar-text) !important;
            margin: 0.2rem 0 0 !important;
        }

        .status-list { margin: 0.25rem 0 0.5rem 0; }
        .status-item {
            display: flex;
            align-items: center;
            gap: 0.5rem;
            padding: 0.35rem 0;
            font-size: 0.85rem;
            color: #cbd5e1;
        }
        .status-item .material-symbols-outlined { font-size: 1.1rem; }
        .status-item.done { color: #e2e8f0; }
        .status-item.done .material-symbols-outlined { color: #14b8a6; }
        .status-item.pending .material-symbols-outlined { color: #475569; }

        .main .block-container {
            padding-top: 1.25rem;
            max-width: 1200px;
        }

        /* File Uploader override to dashed style */
        [data-testid="stFileUploaderDropzone"] {
            border: 2px dashed rgba(128, 128, 128, 0.4) !important;
            border-radius: 22px !important;
            background-color: var(--background-color) !important;
            padding: 4.5rem 3rem !important;
            transition: all 0.3s ease;
        }
        [data-testid="stFileUploaderDropzone"]:hover,
        [data-testid="stFileUploaderDropzone"]:focus-within {
            border-color: var(--brand) !important;
            background-color: rgba(20, 184, 166, 0.03) !important;
        }
        
        div[data-testid="stVerticalBlock"] > div {
            border-radius: 22px;
        }
        
        .white-surface-card {
            background-color: var(--background-color) !important;
            border-radius: 16px;
            padding: 2rem 2.5rem;
            box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05), 0 4px 6px -4px rgba(0, 0, 0, 0.05);
            border: 1px solid rgba(128, 128, 128, 0.2);
            margin-bottom: 1.5rem;
            color: var(--text-color) !important;
        }
        
        .tip-box {
            background: var(--background-color);
            border: 1px solid rgba(128, 128, 128, 0.2);
            border-radius: 16px;
            padding: 1.75rem 1.5rem;
            display: flex;
            gap: 14px;
            align-items: flex-start;
        }
        .tip-title {
            font-weight: 600;
            font-size: 0.95rem;
            color: var(--text-color);
        }
        .tip-text {
            font-size: 0.85rem;
            color: var(--text-color);
            opacity: 0.8;
            margin-top: 6px;
        }

        .section-header {
            display: flex;
            align-items: center;
            gap: 10px;
            background: linear-gradient(90deg, #1e3a5f 0%, #0d1b2e 100%);
            color: #7dd3fc !important;
            padding: 12px 18px;
            border-radius: 10px;
            font-size: 1rem;
            font-weight: 600;
            margin-bottom: 1.25rem;
        }

        div[data-testid="stButton"] > button[kind="secondary"] {
            background: var(--background-color) !important;
            border: 1px solid rgba(128, 128, 128, 0.3) !important;
            color: var(--text-color) !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 0.6rem 1.5rem !important;
            font-size: 1.05rem !important;
            box-shadow: 0 2px 5px rgba(0, 0, 0, 0.05) !important;
            transition: all 0.2s ease;
        }
        div[data-testid="stButton"] > button[kind="secondary"]:hover {
            border-color: var(--brand) !important;
            color: var(--brand) !important;
        }
        div[data-testid="stButton"] > button[kind="primary"] {
            background: var(--brand) !important;
            border-color: var(--brand-dark) !important;
            color: white !important;
            border-radius: 12px !important;
            font-weight: 600 !important;
            padding: 0.6rem 1.5rem !important;
            font-size: 1.05rem !important;
        }
        
        /* Flowing Light Animation for Stepper */
        @keyframes flowingLight {
            0% { background-position: -200% 0; }
            100% { background-position: 200% 0; }
        }
        .flowing-connector {
            background: linear-gradient(90deg, #e2e8f0 25%, var(--brand) 50%, #e2e8f0 75%);
            background-size: 200% 100%;
            animation: flowingLight 2s infinite linear;
        }
    </style>
    """, unsafe_allow_html=True)



def sidebar():
    st.sidebar.markdown(
        f"""
        <div class="sidebar-brand">
            <div class="sidebar-brand-glow"></div>
            <h2>
                <div style="background:var(--teal);color:white;width:28px;height:28px;border-radius:6px;display:flex;align-items:center;justify-content:center;font-size:0.95rem;">cp</div>
                {PROJECT["title"]}
            </h2>
            <p>{PROJECT["tagline"]}</p>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.sidebar.markdown("---")
    st.sidebar.markdown('<p class="sidebar-label">Progress</p>', unsafe_allow_html=True)
    _render_progress_checklist()
    _render_requirements_expander()



def _progress_items() -> list[tuple[str, str, bool]]:
    return [
        ("upload_file", "Upload Dataset", has_dataset()),
        ("tune", "Preprocessing", bool(st.session_state.get("preprocessing_done"))),
        ("model_training", "Model Training", st.session_state.get("model") is not None),
        ("online_prediction", "Prediction", st.session_state.get("model") is not None),
    ]


def _render_progress_checklist():
    items = _progress_items()
    current_step = st.session_state.get("current_step", 1)
    html_parts = []
    
    for i, (icon, label, done) in enumerate(items):
        step_num = i + 1
        is_active = step_num == current_step
        
        if is_active:
            bg_color = "rgba(37, 99, 235, 0.15)"
            text_color = "#ffffff"
            circle_bg = "#3b82f6"
            circle_border = "#3b82f6"
            circle_text = "#ffffff"
        else:
            bg_color = "transparent"
            text_color = "#94a3b8"
            circle_bg = "transparent"
            circle_border = "#1e3a5f"
            circle_text = "#64748b"

        html_parts.append(
            f'<div style="background: {bg_color}; border-radius: 12px; padding: 10px; margin: 0;">'
            f'<div style="display: flex; align-items: center; gap: 14px;">'
            f'<div style="width: 24px; height: 24px; border-radius: 50%; background: {circle_bg}; border: 1px solid {circle_border}; display: flex; align-items: center; justify-content: center; font-size: 0.75rem; font-weight: 600; color: {circle_text}; flex-shrink: 0;">{step_num}</div>'
            f'<span style="color: {text_color}; font-size: 0.85rem; font-weight: 500;">{label}</span>'
            f'</div></div>'
        )

        # Connector line below circle (except for the last item)
        if i < len(items) - 1:
            html_parts.append(
                f'<div style="width: 2px; height: 16px; background: #1e3a5f; margin-left: 21px; margin-top: 2px; margin-bottom: 2px;"></div>'
            )

    inner_html = "".join(html_parts)
    st.sidebar.markdown(f'<div style="margin: 0.5rem 0 1.5rem 0;">{inner_html}</div>', unsafe_allow_html=True)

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
    ok, msg = guards.get(step, (True, ""))
    if not ok:
        st.warning(msg, icon=":material/info:")
    return ok


def step_progress_bar():
    steps = [
        ("Upload Dataset", "Import your data"),
        ("Preprocessing", "Clean & transform"),
        ("Model Training", "Fit your model"),
        ("Prediction", "Generate insights")
    ]
    current_step = st.session_state.get("current_step", 1)

    # Determine state for each step
    step_states = []
    for i in range(4):
        step_num = i + 1
        is_active = step_num == current_step
        is_completed = False
        if step_num == 1 and has_dataset():
            is_completed = True
        elif step_num == 2 and st.session_state.get("preprocessing_done"):
            is_completed = True
        elif step_num == 3 and st.session_state.get("model") is not None:
            is_completed = True
        step_states.append((step_num, steps[i][0], steps[i][1], is_active, is_completed))

    # Build HTML elements cleanly
    html_parts = []
    for i, (num, label, subhint, is_active, is_completed) in enumerate(step_states):
        # Circle styling
        if is_active:
            circle_bg = "var(--brand)"
            circle_border = "var(--brand)"
            circle_color = "#ffffff"
            label_color = "var(--brand)"
            font_weight = "600"
            shadow = "box-shadow: 0 0 0 4px rgba(37, 99, 235, 0.2);"
        elif is_completed:
            circle_bg = "transparent"
            circle_border = "#10b981"
            circle_color = "#10b981"
            label_color = "#10b981"
            font_weight = "500"
            shadow = ""
        else:
            circle_bg = "transparent"
            circle_border = "rgba(128,128,128,0.3)"
            circle_color = "var(--text-color)"
            label_color = "var(--text-color)"
            font_weight = "400"
            shadow = ""

        circle_content = "&#10003;" if is_completed else str(num)

        # Connector line before this step (except first)
        if i > 0:
            prev_done = step_states[i-1][4] or step_states[i-1][3]
            if is_active:
                html_parts.append(
                    f'<div class="flowing-connector" style="flex: 1; height: 2px; margin-top: -20px; align-self: center; font-size: 0; color: transparent;">&nbsp;</div>'
                )
            else:
                line_color = "var(--brand)" if prev_done else "rgba(128,128,128,0.2)"
                html_parts.append(
                    f'<div style="flex: 1; height: 2px; background: {line_color}; margin-top: -20px; align-self: center; font-size: 0; color: transparent;">&nbsp;</div>'
                )

        html_parts.append(
            f'<div style="display: flex; flex-direction: column; align-items: center; gap: 8px; flex-shrink: 0; width: 140px;">'
            f'<div style="width: 40px; height: 40px; border-radius: 50%; background: {circle_bg}; border: 2px solid {circle_border}; '
            f'display: flex; align-items: center; justify-content: center; font-size: 0.95rem; font-weight: 600; color: {circle_color}; {shadow} '
            f'transition: all 0.2s ease; z-index: 1;">{circle_content}</div>'
            f'<div style="display: flex; flex-direction: column; align-items: center;">'
            f'<div style="font-size: 0.95rem; font-weight: {font_weight}; color: {label_color}; margin-top: 10px; white-space: nowrap;">{label}</div>'
            f'<span style="font-size: 0.72rem; font-weight: 400; color: var(--text-color); opacity: 0.6; white-space: nowrap; margin-top: 2px;">{subhint}</span>'
            f'</div></div>'
        )

    # Join and wrap in container
    inner_html = "".join(html_parts)
    stepper_html = (
        f'<div class="white-surface-card" style="display: flex; align-items: flex-start; justify-content: space-between; '
        f'padding: 1.5rem 3rem 1.75rem 3rem; margin-bottom: 1.5rem; max-width: 100%; margin-left: auto; margin-right: auto;">'
        f'{inner_html}'
        f'</div>'
    )

    # Output fully flattened minified HTML
    st.markdown(stepper_html, unsafe_allow_html=True)



def render_nav_buttons():
    st.markdown("<br>", unsafe_allow_html=True)
    current_step = st.session_state.get("current_step", 1)

    # Show persistent warning if user tried to advance without completing the step
    if st.session_state.get("_show_step_warning"):
        st.toast("Complete this step before proceeding.", icon="⚠️")
        st.session_state["_show_step_warning"] = False

    col1, col2, col3 = st.columns([1, 4, 1])
    back_clicked = False
    next_clicked = False

    with col1:
        if current_step > 1:
            back_clicked = st.button("← Back", key="nav_back", use_container_width=True)

    with col3:
        if current_step < 4:
            next_clicked = st.button("Continue →", key="nav_next", use_container_width=True, type="primary")

    if back_clicked:
        st.session_state["current_step"] = current_step - 1
        st.session_state["_show_step_warning"] = False
        st.rerun()

    if next_clicked:
        can_advance = False
        if current_step == 1:
            can_advance = has_dataset()
        elif current_step == 2:
            can_advance = bool(st.session_state.get("preprocessing_done"))
        elif current_step == 3:
            can_advance = st.session_state.get("model") is not None

        if can_advance:
            st.session_state["current_step"] = current_step + 1
            st.session_state["_show_step_warning"] = False
            st.rerun()
        else:
            st.session_state["_show_step_warning"] = True
            st.rerun()
