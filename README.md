# BI Predictive Modeling App

A dataset-agnostic Streamlit classification app built for a university BI final project.

---

## Project Structure

```
bi_app/
│
├── app.py                      ← Entry point: page config, routing only
│
├── pages/                      ← One file per page/step
│   ├── __init__.py
│   ├── dataset_overview.py     ← Step 1: upload, preview, statistics
│   ├── preprocessing.py        ← Step 2: configure & run preprocessing
│   ├── training.py             ← Step 3: select model, train, evaluate
│   └── prediction.py           ← Step 4: dynamic single-row prediction
│
├── utils/                      ← Reusable backend modules (no Streamlit UI)
│   ├── __init__.py
│   ├── session.py              ← All session_state keys & reset helpers
│   ├── ui.py                   ← CSS, sidebar, reusable components
│   ├── preprocessing.py        ← Pure ML preprocessing pipeline functions
│   └── models.py               ← Model factory, train & evaluate functions
│
└── requirements.txt
```

---

## Architecture Principles

| Layer | Responsibility |
|---|---|
| `app.py` | Page config + routing only. ~30 lines. |
| `pages/` | UI layout for each step. Calls utils; contains no ML logic. |
| `utils/preprocessing.py` | Pure functions: imputation, encoding, scaling, splitting. |
| `utils/models.py` | Model factory + evaluation. Independently testable. |
| `utils/session.py` | Single source of truth for all session state keys. |
| `utils/ui.py` | Shared CSS, sidebar, guard helpers. Write once, use everywhere. |

---

## How to Run

```bash
pip install -r requirements.txt
streamlit run app.py
```

---

## Adding a New Model

1. Add a builder function in `utils/models.py`:
   ```python
   def build_rf(**kwargs):
       return RandomForestClassifier(**kwargs)
   ```
2. Register it in the `builders` dict inside `get_model()`.
3. Add its label to `MODEL_OPTIONS` in `pages/training.py`.
4. Add its hyperparameter UI block to `_hyperparameter_ui()` in `pages/training.py`.

No other files need to change.

---

## Workflow

```
Upload CSV → Select target & columns to drop → Run preprocessing
    → Select model & hyperparameters → Train → View metrics & confusion matrix
    → Enter feature values → Get prediction + confidence
```
