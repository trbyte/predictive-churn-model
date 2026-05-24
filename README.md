# Customer Churn Prediction
### IS 108 — Intelligence System Final Project · SY 2025–2026
**Caraga State University — College of Computing and Information Sciences**

A dataset-agnostic Streamlit classification application that implements a complete Business Intelligence predictive modeling workflow using **KNN**, **SVM**, and **ANN** algorithms for customer churn prediction.

---

## Quick Start

```bash
pip install -r requirements.txt
streamlit run app.py
```

Open [http://localhost:8501](http://localhost:8501) in your browser.

---

## Project Structure

```
bi_app/
│
├── app.py                         ← Entry point: page config + step routing
│
├── views/                         ← One file per step (UI only — no ML logic)
│   ├── problem_definition.py      ← Step 0: business context panel
│   ├── dataset_overview.py        ← Step 1: upload, preview, statistics
│   ├── preprocessing.py           ← Step 2: configure & run preprocessing
│   ├── training.py                ← Step 3: select model, train, evaluate
│   └── prediction.py              ← Step 4: dynamic single-row prediction
│
├── utils/                         ← Reusable backend modules (no Streamlit UI)
│   ├── session.py                 ← All session_state keys & reset helpers
│   ├── ui.py                      ← CSS, sidebar, stepper, nav buttons
│   ├── icons.py                   ← Material Symbols icon constants
│   ├── preprocessing.py           ← Pure ML preprocessing pipeline functions
│   ├── models.py                  ← Model factory, train, evaluate, compare
│   ├── constants.py               ← Default hyperparameter configurations
│   ├── validation.py              ← Input validation helpers
│   ├── io.py                      ← Cached dataset loading
│   └── exceptions.py             ← Custom error types
│
├── dataset/                       ← Bundled sample CSV datasets
│   ├── Churn_Modelling.csv
│   ├── BankChurners.csv
│   ├── customer_churn_business_dataset.csv
│   ├── gym_churn_us.csv
│   ├── netflix_customer_churn.csv
│   ├── ecommerce_customer_features.csv
│   └── ecommerce_customer_targets.csv
│
├── project_config.py              ← App title, tagline, target column hint
└── requirements.txt               ← Python dependencies
```

---

## Architecture Principles

| Layer | Responsibility |
|---|---|
| `app.py` | Page config + routing only (~40 lines). No ML logic. |
| `views/` | UI layout for each step. Calls utils; contains no ML logic. |
| `utils/preprocessing.py` | Pure functions: imputation, encoding, scaling, splitting. |
| `utils/models.py` | Model factory + evaluation. Independently testable. |
| `utils/session.py` | Single source of truth for all session state keys. |
| `utils/ui.py` | Shared CSS, step progress bar, sidebar, nav buttons. |

---

## Implemented Algorithms

| Algorithm | Implementation | Default Config |
|---|---|---|
| **KNN** | `sklearn.neighbors.KNeighborsClassifier` | k=5, Euclidean distance |
| **SVM** | `sklearn.svm.SVC` | RBF kernel, C=1.0, probability=True |
| **ANN** | `sklearn.neural_network.MLPClassifier` | (100,50) hidden layers, max_iter=300, early_stopping=True |

---

## Application Workflow

```
Step 1 — Upload Dataset
  Upload CSV or Excel → preview data → view column statistics

Step 2 — Preprocessing
  Select target column → drop irrelevant columns
  → handle missing values → encode categoricals
  → scale features → train/test split

Step 3 — Model Training
  [Compare tab] Train KNN + SVM + ANN simultaneously → bar chart comparison
  [Train tab]   Train one model with custom hyperparameters
  [Results tab] View accuracy, precision, recall, F1, confusion matrix

Step 4 — Prediction
  Enter feature values → get predicted class + confidence score
```

## Dependencies

```
streamlit
scikit-learn
pandas
numpy
matplotlib
seaborn
openpyxl        # Excel support
```

Install all: `pip install -r requirements.txt`

---

## License

Academic project — Caraga State University · IS 108 · SY 2025–2026