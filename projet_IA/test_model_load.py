import joblib

obj = joblib.load("model.pkl")
print(type(obj))
print(obj)
