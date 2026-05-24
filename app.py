# =============================================================================
# app.py
# =============================================================================

import streamlit as st
from project_config import PROJECT
from utils.session import init_session_state, has_dataset
from utils.ui import apply_styles, step_progress_bar, render_nav_buttons
from utils.icons import ANALYTICS

st.set_page_config(
    page_title=PROJECT["title"],
    page_icon=ANALYTICS,
    layout="wide",
    initial_sidebar_state="collapsed",
)

init_session_state()
apply_styles()

# ── Guard: if no dataset yet, force back to step 1 ──────────────────────────
current_step = st.session_state["current_step"]
if not has_dataset() and current_step != 1:
    st.warning("Upload a dataset in Step 1 before continuing.", icon=":material/info:")
    st.session_state["current_step"] = 1
    current_step = 1
    st.rerun()

# ── Horizontal step progress bar ────────────────────────────────────────────
step_progress_bar()

# ── Route to the active step ────────────────────────────────────────────────
if current_step == 1:
    # Show the problem definition panel above the upload form on Step 1
    from views.problem_definition import render as render_problem
    with st.expander("Problem Definition — Read before uploading", expanded=False):
        render_problem()
    st.markdown("<br>", unsafe_allow_html=True)

    from views.dataset_overview import render
    render()

elif current_step == 2:
    from views.preprocessing import render
    render()

elif current_step == 3:
    from views.training import render
    render()

elif current_step == 4:
    from views.prediction import render
    render()

# ── Navigation buttons (Back / Next) ────────────────────────────────────────
render_nav_buttons()