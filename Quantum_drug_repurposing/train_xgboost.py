from xgboost import XGBClassifier

from utils.data_loader_tree import load_data
from utils.evaluation import evaluate_model
from utils.save_model import save_model

# ==================================================
# Load Dataset
# ==================================================

X_train, X_test, y_train, y_test = load_data()

# ==================================================
# Create XGBoost Model
# ==================================================

print("\nTraining XGBoost...\n")

xgb_model = XGBClassifier(
    n_estimators=500,
    learning_rate=0.05,
    max_depth=6,
    min_child_weight=1,
    gamma=0,
    subsample=0.8,
    colsample_bytree=0.8,
    objective="binary:logistic",
    eval_metric="logloss",
    random_state=42,
    n_jobs=-1
)

# ==================================================
# Train Model
# ==================================================

xgb_model.fit(X_train, y_train)

print("XGBoost Training Completed!")

# ==================================================
# Evaluate Model
# ==================================================

results = evaluate_model(
    model=xgb_model,
    X_test=X_test,
    y_test=y_test,
    model_name="xgboost"
)

# ==================================================
# Save Model
# ==================================================

save_model(
    model=xgb_model,
    filename="xgboost.pkl"
)

print("\nXGBoost Pipeline Finished Successfully!")