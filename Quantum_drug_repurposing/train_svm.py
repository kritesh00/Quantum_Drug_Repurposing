from sklearn.svm import SVC

from utils.data_loader_linear import load_data
from utils.evaluation import evaluate_model
from utils.save_model import save_model

# --------------------------------------------------
# Load Dataset
# --------------------------------------------------

X_train, X_test, y_train, y_test, scaler, pca = load_data()

# --------------------------------------------------
# Create SVM Model
# --------------------------------------------------

print("\nTraining Support Vector Machine...")

svm_model = SVC(
    kernel="rbf",
    C=10,
    gamma="scale",
    class_weight="balanced",
    probability=True,
    random_state=42
)

# --------------------------------------------------
# Train Model
# --------------------------------------------------

svm_model.fit(X_train, y_train)

print("SVM Training Completed!")

# --------------------------------------------------
# Evaluate Model
# --------------------------------------------------

results = evaluate_model(
    svm_model,
    X_test,
    y_test,
    "svm"
)

# --------------------------------------------------
# Save Model
# --------------------------------------------------

save_model(
    svm_model,
    scaler,
    pca,
    "svm_model.pkl"
)

print("\nSVM Pipeline Finished Successfully!")