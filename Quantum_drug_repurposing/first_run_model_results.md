
  # First Run Results

## Random Forest

**Model:** `random_forest`

| Metric | Value |
|--------|------:|
| Accuracy | **0.5063** |
| Precision | **0.4433** |
| Recall | **0.4845** |
| F1 Score | **0.4630** |
| ROC AUC | **0.5159** |

### Confusion Matrix

| Actual \ Predicted | 0 | 1 |
|--------------------|---:|---:|
| **0** | 1850 | 1685 |
| **1** | 1428 | 1342 |

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|------:|----------:|-------:|---------:|--------:|
| 0 | 0.5644 | 0.5233 | 0.5431 | 3535 |
| 1 | 0.4433 | 0.4845 | 0.4630 | 2770 |
| **Accuracy** | | | **0.5063** | **6305** |
| Macro Avg | 0.5039 | 0.5039 | 0.5030 | 6305 |
| Weighted Avg | 0.5112 | 0.5063 | 0.5079 | 6305 |

---

## Support Vector Machine (SVM)

**Model:** `svm`

| Metric | Value |
|--------|------:|
| Accuracy | **0.5197** |
| Precision | **0.4562** |
| Recall | **0.4856** |
| F1 Score | **0.4704** |
| ROC AUC | **0.5172** |

### Confusion Matrix

| Actual \ Predicted | 0 | 1 |
|--------------------|---:|---:|
| **0** | 1932 | 1603 |
| **1** | 1425 | 1345 |

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|------:|----------:|-------:|---------:|--------:|
| 0 | 0.5755 | 0.5465 | 0.5607 | 3535 |
| 1 | 0.4562 | 0.4856 | 0.4704 | 2770 |
| **Accuracy** | | | **0.5197** | **6305** |
| Macro Avg | 0.5159 | 0.5160 | 0.5155 | 6305 |
| Weighted Avg | 0.5231 | 0.5197 | 0.5210 | 6305 |

---

## XGBoost

**Model:** `xgboost`

| Metric | Value |
|--------|------:|
| Accuracy | **0.6270** |
| Precision | **0.6166** |
| Recall | **0.3989** |
| F1 Score | **0.4844** |
| ROC AUC | **0.5914** |

### Confusion Matrix

| Actual \ Predicted | 0 | 1 |
|--------------------|---:|---:|
| **0** | 2848 | 687 |
| **1** | 1665 | 1105 |

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|------:|----------:|-------:|---------:|--------:|
| 0 | 0.6311 | 0.8057 | 0.7078 | 3535 |
| 1 | 0.6166 | 0.3989 | 0.4844 | 2770 |
| **Accuracy** | | | **0.6270** | **6305** |
| Macro Avg | 0.6238 | 0.6023 | 0.5961 | 6305 |
| Weighted Avg | 0.6247 | 0.6270 | 0.6096 | 6305 |

---

## Quantum Variational Quantum Classifier (VQC)

> **Note:** Trained using **1,000 samples only**.

**Model:** `quantum_vqc`

| Metric | Value |
|--------|------:|
| Accuracy | **0.5063** |
| Precision | **0.4433** |
| Recall | **0.4841** |
| F1 Score | **0.4628** |
| ROC AUC | **0.5047** |

### Confusion Matrix

| Actual \ Predicted | 0 | 1 |
|--------------------|---:|---:|
| **0** | 1851 | 1684 |
| **1** | 1429 | 1341 |

### Classification Report

| Class | Precision | Recall | F1-Score | Support |
|------:|----------:|-------:|---------:|--------:|
| 0 | 0.5643 | 0.5236 | 0.5432 | 3535 |
| 1 | 0.4433 | 0.4841 | 0.4628 | 2770 |
| **Accuracy** | | | **0.5063** | **6305** |
| Macro Avg | 0.5038 | 0.5039 | 0.5030 | 6305 |
| Weighted Avg | 0.5112 | 0.5063 | 0.5079 | 6305 |

---

# Summary

| Model | Accuracy | Precision | Recall | F1 Score | ROC AUC |
|------|---------:|----------:|--------:|---------:|--------:|
| Random Forest | 0.5063 | 0.4433 | 0.4845 | 0.4630 | 0.5159 |
| SVM | 0.5197 | 0.4562 | 0.4856 | 0.4704 | 0.5172 |
| XGBoost | **0.6270** | **0.6166** | 0.3989 | **0.4844** | **0.5914** |
| Quantum VQC (1000 samples) | 0.5063 | 0.4433 | 0.4841 | 0.4628 | 0.5047 |



