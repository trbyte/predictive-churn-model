# =============================================================================
# app.py
# =============================================================================

import streamlit as st
from project_config import PROJECT
from utils.session import init_session_state, has_dataset
from utils.ui import apply_styles, sidebar_nav
from utils.icons import ANALYTICS

st.set_page_config(
    page_title=PROJECT["title"],
    page_icon=ANALYTICS,
    layout="wide",
    initial_sidebar_state="expanded",
)

init_session_state()
apply_styles()

page = sidebar_nav()

if not has_dataset() and page != "1. Upload Dataset":
    st.warning("Upload a dataset in Step 1 before continuing.", icon=":material/info:")
    page = "1. Upload Dataset"
    st.session_state["current_page"] = page

if page == "1. Upload Dataset":
    from views.dataset_overview import render
    render()

elif page == "2. Preprocessing":
    from views.preprocessing import render
    render()

elif page == "3. Model Training":
    from views.training import render
    render()

elif page == "4. Prediction":
    from views.prediction import render
    render()
