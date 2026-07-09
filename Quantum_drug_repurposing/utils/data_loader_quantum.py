import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA


def load_data():

    print("=" * 60)
    print("Loading Dataset (Quantum Model)")
    print("=" * 60)

    df = pd.read_csv(
        "dataset/final_dataset.csv",
        low_memory=False
    )

    # -------------------------------------------------
    # Features
    # -------------------------------------------------

    descriptor_features = [
        "MolWt",
        "LogP",
        "TPSA",
        "HDonors",
        "HAcceptors",
        "RotatableBonds"
    ]

    fingerprint_features = [
        col
        for col in df.columns
        if col.startswith("FP_")
    ]

    feature_columns = descriptor_features + fingerprint_features

    X = df[feature_columns]

    y = df["Label"]

    print("Dataset Shape :", df.shape)
    print("Total Features:", X.shape[1])

    # -------------------------------------------------
    # Feature Scaling
    # -------------------------------------------------

    scaler = StandardScaler()

    X_scaled = scaler.fit_transform(X)

    print("Feature Scaling Completed")

    # -------------------------------------------------
    # PCA (Reduce to Fixed Number of Features)
    # -------------------------------------------------

    NUM_QUBITS = 6

    pca = PCA(
        n_components=NUM_QUBITS,
        random_state=42
    )

    X_processed = pca.fit_transform(X_scaled)

    print("Quantum PCA Completed")

    print("Original Features :", X.shape[1])
    print("Reduced Features  :", X_processed.shape[1])

    print(
        "Explained Variance:",
        round(
            pca.explained_variance_ratio_.sum() * 100,
            2
        ),
        "%"
    )

    # -------------------------------------------------
    # Train-Test Split
    # -------------------------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X_processed,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("Training Samples:", len(X_train))
    print("Testing Samples :", len(X_test))

    return (
        X_train,
        X_test,
        y_train,
        y_test,
    )