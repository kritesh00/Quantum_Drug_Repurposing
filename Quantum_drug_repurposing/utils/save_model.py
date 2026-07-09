import os
import joblib


def save_model(
    model,
    filename,
    scaler=None,
    pca=None
):

    os.makedirs("models", exist_ok=True)

    joblib.dump(
        model,
        f"models/{filename}"
    )

    if scaler is not None:
        joblib.dump(
            scaler,
            "models/scaler.pkl"
        )

    if pca is not None:
        joblib.dump(
            pca,
            "models/pca.pkl"
        )

    print("\nModel Saved Successfully!")