import os
import hashlib
import time
import numpy as np
import pandas as pd
import multiprocessing as mp
import pennylane as qml

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier

# ----------------- Setup -----------------
os.makedirs("quantum_cache_rf/states", exist_ok=True)

n_qubits = 4
dev = qml.device("default.qubit", wires=n_qubits)

# Global lock for safe file writing (Windows required)
write_lock = mp.Lock()

# ----------------- Helpers -----------------
def atomic_save_npy(path, arr):
    tmp = str(path) + ".tmp"

    # Save tmp file
    np.save(tmp, arr)

    try:
        os.replace(tmp, str(path))
    except FileNotFoundError:
        # Another process already created the file → ignore
        pass

def extract_features(url):   #converts urls into numbers
    length = len(url)
    has_at = 1 if "@" in url else 0
    num_dots = url.count(".")
    https = 1 if url.startswith("https") else 0
    return np.array([length, has_at, num_dots, https], dtype=float)

# ----------------- Quantum Circuit -----------------
@qml.qnode(dev)
def quantum_circuit(x):
    # Normalize large values (especially URL length)
    x_norm = np.array([
        (x[0] % 100) / 100 * np.pi,  # length scaled
        x[1] * np.pi / 2,
        x[2] / 10 * np.pi,
        x[3] * np.pi / 2
    ])

    # Encode
    for i in range(n_qubits):
        qml.RY(x_norm[i], wires=i)

    # Lightweight entanglement (faster)
    qml.CZ(wires=[0, 1])
    qml.CZ(wires=[1, 2])
    qml.CZ(wires=[2, 3])

    # Return probabilities
    return qml.probs(wires=range(n_qubits))

def state_cache_key(features):
    m = hashlib.sha256()
    m.update(features.tobytes())
    return m.hexdigest()

# Local in-process cache (fast & safe)
_local_cache = {}

def get_or_compute_state(features):
    key = state_cache_key(features)
    path = f"quantum_cache_rf/states/{key}.npy"

    # Check local cache
    if key in _local_cache:
        return _local_cache[key]

    # Check disk cache
    if os.path.exists(path):
        probs = np.load(path)
        _local_cache[key] = probs
        return probs

    # Lock writing (fixes Windows race condition)
    with write_lock:
        # Double-check after gaining the lock
        if os.path.exists(path):
            probs = np.load(path)
        else:
            probs = quantum_circuit(features)
            atomic_save_npy(path, probs)

    _local_cache[key] = probs
    return probs

def worker_task(args):
    url, features = args
    probs = get_or_compute_state(features)
    quantum_score = probs[0]  # probability of |0000>
    return url, quantum_score

# ----------------- Main -----------------
def main():
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, help="CSV file with URLs")
    parser.add_argument("--dataset", required=True, help="Training dataset CSV")
    parser.add_argument("--output", required=True, help="Output results CSV")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()

    start_time = time.time()

    print("Loading training dataset...")
    df = pd.read_csv(args.dataset)
    X = df[["length", "has_at", "num_dots", "https"]].values
    y = df["label"].values

    print("Training Random Forest classifier...")
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42
    )

    clf = RandomForestClassifier(
        n_estimators=200,
        max_depth=15,
        min_samples_split=2,
        n_jobs=-1
    )

    clf.fit(X_train, y_train)
    print("✅ RF accuracy:", clf.score(X_test, y_test))

    print("Reading input URLs...")
    urls = pd.read_csv(args.input, header=None)[0].tolist()
    features_list = [extract_features(u) for u in urls]

    print(f"Processing {len(urls)} URLs with {args.workers} workers...")

    with mp.Pool(processes=args.workers) as pool:
        results = pool.map(worker_task, [(u, f) for u, f in zip(urls, features_list)])

    df_out = pd.DataFrame(results, columns=["url", "quantum_score"])

    # Random Forest predictions
    predictions = clf.predict(np.array(features_list))
    df_out["prediction"] = ["Safe" if p == 0 else "Unsafe" for p in predictions]

    df_out.to_csv(args.output, index=False)

    elapsed = time.time() - start_time
    safe_count = (df_out["prediction"] == "Safe").sum()
    unsafe_count = (df_out["prediction"] == "Unsafe").sum()

    print(f"✅ Results saved to {args.output}")
    print(f"✅ Safe URLs   : {safe_count}")
    print(f"✅ Unsafe URLs : {unsafe_count}")
    print(f"⏱ Execution time: {elapsed:.2f} seconds")

if __name__ == "__main__":
    main()
