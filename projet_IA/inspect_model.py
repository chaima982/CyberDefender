# debug_predict.py
import joblib, numpy as np, pprint, os

pp = pprint.PrettyPrinter(indent=2)

# Load model
obj = joblib.load("model.pkl")
if isinstance(obj, dict):
    model = obj.get("model") or obj.get("pipeline") or obj.get("clf") or obj
    meta = obj
else:
    model = obj
    meta = {}

print("== Debug start ==")
print("Model type:", type(model))
print("n_features_in_:", getattr(model, "n_features_in_", None))
print("Has feature_names_in_?:", hasattr(model, "feature_names_in_"))
if hasattr(model, "feature_names_in_"):
    print("First 20 feature names:", list(model.feature_names_in_)[:20])

print("classes_:", getattr(model, "classes_", None))
print("Has predict_proba?:", hasattr(model, "predict_proba"))
print("Meta keys:", list(meta.keys()))

# Optional: if you have saved feature_names in meta
if "feature_names" in meta:
    print("feature_names from meta (len):", len(meta["feature_names"]))
    print(meta["feature_names"][:20])

# Helper to build input X based on indices mapping (edit indices below if you know them)
def build_X_from_dict(d, n_in):
    X = np.zeros((1, n_in))
    # --- PUT HERE the indices you used when training, if you know them ---
    # Example mapping (you already used something approximative)
    idx_map = {
        "dur": 0,
        "spkts": 8,
        "dpkts": 9,
        "sbytes": 4,
        "dbytes": 5
    }
    for k, v in d.items():
        if k in idx_map and idx_map[k] < n_in:
            X[0, idx_map[k]] = float(v)
    return X

# Tests to run (some realistic scenarios)
tests = [
    {"name":"normal","dur":12.5,"sbytes":3000,"dbytes":1500,"spkts":45,"dpkts":30},
    {"name":"dos_like","dur":5,"sbytes":500000,"dbytes":100,"spkts":20000,"dpkts":10},
    {"name":"recon","dur":0.2,"sbytes":50,"dbytes":10,"spkts":200,"dpkts":180},
    {"name":"backdoor_beacon","dur":3600,"sbytes":120,"dbytes":90,"spkts":30,"dpkts":28}
]

n_in = getattr(model, "n_features_in_", None)
if n_in is None:
    n_in = 197
print("Using n_in =", n_in)

for t in tests:
    X = build_X_from_dict(t, n_in)
    try:
        if hasattr(model, "predict_proba"):
            proba = model.predict_proba(X)[0]
            pred = int(model.predict(X)[0])
            classes = getattr(model, "classes_", np.arange(len(proba)))
            # print top3
            idx = np.argsort(proba)[::-1][:5]
            print("\nTest:", t["name"])
            print(" Predicted class index:", pred)
            print(" Top probs:")
            for i in idx:
                print(f"   class_index={int(classes[i])} prob={proba[i]:.4f}")
        else:
            pred = int(model.predict(X)[0])
            print("\nTest:", t["name"], " Predicted class index:", pred)
    except Exception as e:
        print("\nTest:", t["name"], " ERROR:", e)

# Also test zero vector
X0 = np.zeros((1, n_in))
try:
    print("\nZero vector prediction:")
    if hasattr(model, "predict_proba"):
        proba0 = model.predict_proba(X0)[0]
        pred0 = int(model.predict(X0)[0])
        idx0 = np.argsort(proba0)[::-1][:5]
        print(" Predicted class index:", pred0)
        for i in idx0:
            print(f"   class_index={int(model.classes_[i])} prob={proba0[i]:.4f}")
    else:
        print(" Predicted class index (no proba):", int(model.predict(X0)[0]))
except Exception as e:
    print("Zero vector ERROR:", e)

print("\n== Debug end ==")
