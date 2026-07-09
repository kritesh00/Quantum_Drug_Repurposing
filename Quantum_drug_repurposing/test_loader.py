from utils.data_loader import load_data

X_train, X_test, y_train, y_test, scaler, pca = load_data()

print()

print("Train Shape :", X_train.shape)
print("Test Shape  :", X_test.shape)