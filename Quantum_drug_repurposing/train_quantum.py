import numpy as np

from sklearn.model_selection import train_test_split

from qiskit.circuit.library import zz_feature_map, real_amplitudes
from qiskit.primitives import StatevectorSampler

from qiskit_machine_learning.algorithms.classifiers import VQC
from qiskit_machine_learning.optimizers import COBYLA

from utils.data_loader_quantum import load_data
from utils.evaluation import evaluate_model
from utils.save_model import save_model

# ==================================================
# Load Dataset
# ==================================================

X_train, X_test, y_train, y_test = load_data()

# Convert to NumPy arrays
X_train = np.asarray(X_train, dtype=np.float64)
X_test = np.asarray(X_test, dtype=np.float64)
y_train = np.asarray(y_train, dtype=np.int64)
y_test = np.asarray(y_test, dtype=np.int64)

print("\nOriginal Training Samples :", len(X_train))

# ==================================================
# Use Smaller Training Set for Quantum Model
# ==================================================

X_train, _, y_train, _ = train_test_split(
    X_train,
    y_train,
    train_size=1000,          # Change to 500/1000/2000 as needed
    stratify=y_train,
    random_state=42
)

print("Quantum Training Samples :", len(X_train))
print("Testing Samples          :", len(X_test))

# ==================================================
# Build Quantum Circuit
# ==================================================

num_qubits = X_train.shape[1]

print(f"\nNumber of Qubits: {num_qubits}")

feature_map = zz_feature_map(
    feature_dimension=num_qubits,
    reps=1
)

ansatz = real_amplitudes(
    num_qubits=num_qubits,
    reps=1
)

# ==================================================
# Optimizer
# ==================================================

optimizer = COBYLA(
    maxiter=30      # Increase to 100 for final experiment
)

# ==================================================
# Sampler
# ==================================================

sampler = StatevectorSampler()

# ==================================================
# Create VQC
# ==================================================

vqc_model = VQC(
    sampler=sampler,
    feature_map=feature_map,
    ansatz=ansatz,
    optimizer=optimizer,
)

# ==================================================
# Train Model
# ==================================================

print("\nStarting Quantum Training...\n")

vqc_model.fit(X_train, y_train)

print("\nQuantum Training Completed!")

# ==================================================
# Evaluate
# ==================================================

evaluate_model(
    model=vqc_model,
    X_test=X_test,
    y_test=y_test,
    model_name="quantum_vqc"
)

# ==================================================
# Save Model
# ==================================================

try:
    save_model(
        model=vqc_model,
        filename="quantum_vqc.pkl"
    )
    print("\nQuantum Model Saved Successfully!")
except Exception as e:
    print("\nWarning: Could not save VQC model.")
    print(e)

print("\nQuantum Model Saved Successfully!")
print("\nQuantum Pipeline Finished Successfully!")