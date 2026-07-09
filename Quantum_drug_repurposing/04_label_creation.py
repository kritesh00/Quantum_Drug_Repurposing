import pandas as pd

# Load feature dataset
df = pd.read_csv("dataset/features_dataset.csv")

print("Dataset Loaded")
print(df.shape)

# ---------------------------------------
# Create Active / Inactive labels
# ---------------------------------------

df["Label"] = (df["Value"] >= 0.5).astype(int)

# ---------------------------------------
# Display class distribution
# ---------------------------------------

print("\nClass Distribution:")

print(df["Label"].value_counts())

# ---------------------------------------
# Save dataset
# ---------------------------------------

df.to_csv("dataset/final_dataset.csv", index=False)

print("\nFinal dataset saved successfully!")