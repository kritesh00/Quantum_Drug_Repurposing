import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("dataset/converted.csv", low_memory=False)

print("=" * 60)
print("Original Dataset Shape:")
print(df.shape)

# ----------------------------------------------------
# Remove columns that contain all missing values
# ----------------------------------------------------
df = df.drop(columns=[
    "Ligand Efficiency BEI",
    "Ligand Efficiency LE",
    "Ligand Efficiency LLE",
    "Ligand Efficiency SEI",
    "Assay Subcellular Fraction",
    "Assay Variant Accession",
    "Assay Variant Mutation",
    "Action Type"
])

print("\nColumns after removing empty columns:")
print(df.shape)

# ----------------------------------------------------
# Remove duplicate rows
# ----------------------------------------------------
duplicates = df.duplicated().sum()
print("\nDuplicate Rows:", duplicates)

df = df.drop_duplicates()

print("Shape after removing duplicates:")
print(df.shape)

# ----------------------------------------------------
# Remove rows with missing important values
# ----------------------------------------------------
df = df.dropna(subset=[
    "Smiles",
    "Molecular Weight",
    "AlogP",
    "Value"
])

print("\nShape after removing missing values:")
print(df.shape)

# ----------------------------------------------------
# Save cleaned dataset
# ----------------------------------------------------
df.to_csv("dataset/cleaned_dataset.csv", index=False)

print("\nCleaned dataset saved as:")
print("dataset/cleaned_dataset.csv")


missing = df.isnull().sum()
missing = missing[missing > 0].sort_values(ascending=False)

plt.figure(figsize=(12,6))
plt.bar(missing.index, missing.values)
plt.xticks(rotation=90)
plt.title("Missing Values Before Cleaning")
plt.ylabel("Count")
plt.tight_layout()
plt.show()


steps = ["Original","Duplicates Removed","Missing Removed"]
rows = [41603,33294,31525]

plt.figure(figsize=(7,5))
plt.plot(steps, rows, marker='o', linewidth=2)
plt.title("Dataset Cleaning Process")
plt.ylabel("Number of Samples")
plt.grid(True)
plt.show()