
# Quantum_Drug_Repurposing

A small project for drug repurposing using classical and quantum ML approaches.

**Prerequisites**:
- Python 3.8 or 3.9
- Git
- (Optional) Access to a Qiskit-compatible backend for `train_quantum.py`.

**Setup**:
1. Create a virtual environment and activate it:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

**Data**:
- Place input data files in the `dataset/` folder. The repo already contains example CSVs such as `cleaned_dataset.csv` and `final_dataset.csv`.

**Typical workflow / commands**:

- Run preprocessing (generates cleaned/converted dataset):

```bash
python 02_preprocessing.py
```

- Extract features (produces `dataset/features_dataset.csv`):

```bash
python 03_feature_extraction.py
```

- Create labels (produces `dataset/final_dataset.csv`):

```bash
python 04_label_creation.py
```

- Train classical models:

```bash
# Random Forest
python train_random_forest.py

# SVM
python train_svm.py

# XGBoost
python train_xgboost.py
```

- Train quantum model (VQC):

```bash
python train_quantum.py
```

Notes:
- Model files and scalers are saved under `models/` (see `utils/save_model.py`).
- Evaluation results for runs are written in the `results/` folder (e.g., `random_forest_results.txt`).
- To run unit or dataset checks, inspect `test_loader.py`.

**Utilities**:
- Data loaders: `utils/data_loader_linear.py`, `utils/data_loader_tree.py`, `utils/data_loader_quantum.py`.
- Evaluation helpers: `utils/evaluation.py`.

**Troubleshooting**:
- If a script fails due to missing packages, ensure you installed `requirements.txt` in the active environment.
- For quantum runs, configure Qiskit credentials and backend in `train_quantum.py` or set environment variables as required by your Qiskit provider.



