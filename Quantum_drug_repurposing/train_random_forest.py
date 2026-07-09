from sklearn.ensemble import RandomForestClassifier

from utils.data_loader_tree import load_data
from utils.evaluation import evaluate_model
from utils.save_model import save_model

# ==================================================
# Load Dataset
# ==================================================

X_train, X_test, y_train, y_test = load_data()

# ==================================================
# Create Random Forest Model
# ==================================================

print("\nTraining Random Forest...\n")

rf_model = RandomForestClassifier(
    n_estimators=500,
    criterion="gini",
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=1,
    max_features="sqrt",
    bootstrap=True,
    class_weight="balanced",
    random_state=42,
    n_jobs=-1
)

# ==================================================
# Train Model
# ==================================================

rf_model.fit(X_train, y_train)

print("Random Forest Training Completed!")

# ==================================================
# Evaluate Model
# ==================================================

results = evaluate_model(
    model=rf_model,
    X_test=X_test,
    y_test=y_test,
    model_name="random_forest"
)

# ==================================================
# Save Model
# ==================================================

save_model(
    model=rf_model,
    filename="random_forest.pkl"
)

print("\nRandom Forest Pipeline Finished Successfully!")