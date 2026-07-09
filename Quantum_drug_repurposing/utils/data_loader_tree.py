import pandas as pd

from sklearn.model_selection import train_test_split


def load_data():

    print("=" * 60)
    print("Loading Dataset (Tree Models)")
    print("=" * 60)

    df = pd.read_csv(
        "dataset/final_dataset.csv",
        low_memory=False
    )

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

    print("Dataset Shape:", df.shape)

    print("Total Features:", X.shape[1])

    # -----------------------------------
    # Train Test Split
    # -----------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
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
        y_test
    )