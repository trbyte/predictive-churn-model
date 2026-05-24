# =============================================================================
# views/problem_definition.py
# Step 0 — Problem Definition panel.
# Demonstrates "problem identification" and "data collection" from the rubric.
# =============================================================================

import streamlit as st

from utils.ui import render_step_header


def render():
    render_step_header(
        0,
        "Problem Definition",
        "Business context, dataset description, and project objectives.",
        icon_key="problem",
    )

    # ── Business Problem ─────────────────────────────────────────────────────
    st.markdown("""
    <div style="background: linear-gradient(135deg, #0d1b2e 0%, #1e3a8a 100%);
                border-radius: 16px; padding: 2rem 2.5rem; color: white; margin-bottom: 1.5rem;">
        <div style="display: flex; align-items: center; gap: 1rem; margin-bottom: 1rem;">
            <span class="material-symbols-outlined" style="font-size: 2rem; color: #60a5fa;">business_center</span>
            <h3 style="margin: 0; font-size: 1.4rem; font-weight: 700; color: white;">Business Problem</h3>
        </div>
        <p style="margin: 0; color: #cbd5e1; font-size: 1rem; line-height: 1.7;">
            Customer churn — when a customer stops using a company's product or service — is one of the
            most costly problems in subscription-based businesses. Acquiring a new customer costs
            <strong style="color: #93c5fd;">5 to 7 times more</strong> than retaining an existing one.
            Being able to predict <em>which customers are likely to churn</em> before they leave allows
            a business to act proactively: offer targeted discounts, improve service quality, or reach
            out personally to high-risk accounts.
        </p>
        <p style="margin: 1rem 0 0 0; color: #cbd5e1; font-size: 1rem; line-height: 1.7;">
            This project builds a machine learning application that classifies customers as
            <strong style="color: #86efac;">Retained</strong> or
            <strong style="color: #fca5a5;">Churned</strong> based on their demographic and
            behavioral attributes, enabling data-driven retention decisions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    # ── Three key cards ──────────────────────────────────────────────────────
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div style="border: 1px solid rgba(128,128,128,0.2); border-radius: 14px;
                    padding: 1.5rem; height: 100%;">
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 0.75rem;">
                <span class="material-symbols-outlined" style="color: #3b82f6; font-size: 1.6rem;">target</span>
                <strong style="font-size: 1rem;">Prediction Goal</strong>
            </div>
            <p style="margin: 0; font-size: 0.9rem; color: var(--text-color); opacity: 0.8; line-height: 1.6;">
                Predict whether a customer will churn (binary classification: <code>0 = Retained</code>,
                <code>1 = Churned</code>) using supervised machine learning.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div style="border: 1px solid rgba(128,128,128,0.2); border-radius: 14px;
                    padding: 1.5rem; height: 100%;">
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 0.75rem;">
                <span class="material-symbols-outlined" style="color: #10b981; font-size: 1.6rem;">database</span>
                <strong style="font-size: 1rem;">Dataset Source</strong>
            </div>
            <p style="margin: 0; font-size: 0.9rem; color: var(--text-color); opacity: 0.8; line-height: 1.6;">
                Telco Customer Churn dataset — a widely used benchmark dataset containing customer
                account information, service subscriptions, and a binary churn label.
                Source: <strong>IBM Sample Data / Kaggle</strong>.
            </p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div style="border: 1px solid rgba(128,128,128,0.2); border-radius: 14px;
                    padding: 1.5rem; height: 100%;">
            <div style="display: flex; align-items: center; gap: 10px; margin-bottom: 0.75rem;">
                <span class="material-symbols-outlined" style="color: #f59e0b; font-size: 1.6rem;">emoji_objects</span>
                <strong style="font-size: 1rem;">Expected Outcome</strong>
            </div>
            <p style="margin: 0; font-size: 0.9rem; color: var(--text-color); opacity: 0.8; line-height: 1.6;">
                A trained model that flags high-risk customers so the business can intervene early —
                reducing churn rate and increasing customer lifetime value.
            </p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Predictive Modeling Workflow ─────────────────────────────────────────
    with st.expander("Predictive Modeling Workflow (IS 108 Requirements)", expanded=True):
        steps = [
            ("1", "problem", "Problem Identification",
             "Define the business question: which customers are at risk of churning?"),
            ("2", "database", "Data Collection",
             "Gather customer records including demographics, services used, tenure, and churn status."),
            ("3", "tune", "Data Preprocessing",
             "Handle missing values, encode categoricals, scale features, and split into train/test sets."),
            ("4", "view_column", "Feature Selection",
             "Choose the most relevant predictor columns and exclude irrelevant identifiers."),
            ("5", "model_training", "Model Training",
             "Train KNN, SVM, and ANN classifiers on the training set."),
            ("6", "science", "Model Testing",
             "Evaluate each trained model on the held-out test set."),
            ("7", "speed", "Performance Evaluation",
             "Compare models using Accuracy, Precision, Recall, F1-score, and Confusion Matrix."),
            ("8", "online_prediction", "Prediction Output",
             "Use the best model to predict churn for individual customers in real time."),
        ]

        for num, icon, title, desc in steps:
            st.markdown(f"""
            <div style="display: flex; align-items: flex-start; gap: 14px;
                        padding: 10px 0; border-bottom: 1px solid rgba(128,128,128,0.15);">
                <div style="background: rgba(37,99,235,0.1); border: 1px solid rgba(37,99,235,0.3);
                            border-radius: 8px; width: 36px; height: 36px; display: flex;
                            align-items: center; justify-content: center; flex-shrink: 0;">
                    <span class="material-symbols-outlined" style="color: #3b82f6; font-size: 1.1rem;">{icon}</span>
                </div>
                <div>
                    <div style="font-weight: 600; font-size: 0.9rem;">Step {num} — {title}</div>
                    <div style="font-size: 0.85rem; color: var(--text-color); opacity: 0.7; margin-top: 2px;">{desc}</div>
                </div>
            </div>
            """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Algorithms overview ──────────────────────────────────────────────────
    with st.expander("Algorithms Used in This Project", expanded=False):
        st.markdown("""
        <div style="padding: 0.5rem 0; font-size: 0.9rem; line-height: 1.7;
                    color: var(--text-color); opacity: 0.85;">
            This project implements and compares three supervised classification algorithms
            required by IS 108:
            <ul style="margin-top: 0.5rem;">
                <li><strong>K-Nearest Neighbors (KNN)</strong> — classifies each customer by looking at
                    the k most similar customers in the training set and taking a majority vote.</li>
                <li><strong>Support Vector Machine (SVM)</strong> — finds the optimal decision boundary
                    (hyperplane) that best separates churned from retained customers in feature space.</li>
                <li><strong>Artificial Neural Network (ANN)</strong> — learns complex non-linear
                    patterns through multiple layers of weighted connections, similar to how neurons
                    fire in the brain.</li>
            </ul>
            Detailed descriptions and hyperparameter controls are available in <strong>Step 3 — Model Training</strong>.
        </div>
        """, unsafe_allow_html=True)