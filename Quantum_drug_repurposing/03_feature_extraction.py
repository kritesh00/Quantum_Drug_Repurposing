import matplotlib.pyplot as plt
import pandas as pd

from rdkit import Chem
from rdkit.Chem import AllChem, Descriptors



# -----------------------------
# Load cleaned dataset
# -----------------------------
df = pd.read_csv("dataset/cleaned_dataset.csv")

print("Dataset Loaded")
print(df.shape)

# -----------------------------
# Descriptor function
# -----------------------------
def get_descriptors(smiles):

    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        return None

    return {
        "MolWt": Descriptors.MolWt(mol),
        "LogP": Descriptors.MolLogP(mol),
        "TPSA": Descriptors.TPSA(mol),
        "HDonors": Descriptors.NumHDonors(mol),
        "HAcceptors": Descriptors.NumHAcceptors(mol),
        "RotatableBonds": Descriptors.NumRotatableBonds(mol)
    }

# -----------------------------
# Fingerprint function
# -----------------------------
def get_fingerprint(smiles):

    mol = Chem.MolFromSmiles(smiles)

    if mol is None:
        return [0] * 1024

    fp = AllChem.GetMorganFingerprintAsBitVect(
        mol,
        radius=2,
        nBits=1024
    )

    return list(fp)

# -----------------------------
# Generate descriptors
# -----------------------------
descriptor_data = []

fingerprint_data = []

print("Generating features...")

for smiles in df["Smiles"]:

    descriptor_data.append(
        get_descriptors(smiles)
    )

    fingerprint_data.append(
        get_fingerprint(smiles)
    )

print("Feature generation completed!")

# -----------------------------
# Convert to DataFrame
# -----------------------------
descriptor_df = pd.DataFrame(descriptor_data)

fingerprint_df = pd.DataFrame(
    fingerprint_data,
    columns=[
        f"FP_{i}" for i in range(1024)
    ]
)

# -----------------------------
# Merge everything
# -----------------------------
final_df = pd.concat(
    [
        df,
        descriptor_df,
        fingerprint_df
    ],
    axis=1
)

print("\nFinal Dataset Shape")
print(final_df.shape)

# -----------------------------
# Save
# -----------------------------
final_df.to_csv(
    "dataset/features_dataset.csv",
    index=False
)

print("\nFeature dataset saved!")


plt.figure(figsize=(7,5))
plt.hist(final_df["MolWt"], bins=30)
plt.title("Distribution of Molecular Weight")
plt.xlabel("Molecular Weight")
plt.ylabel("Frequency")
plt.show()