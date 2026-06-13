import pickle

with open(
    "severity_model.pkl",
    "rb"
) as f:

    model = pickle.load(f)


print(model)