import pickle

with open("data/trainer/labels.pkl", "rb") as f:
    labels = pickle.load(f)

print(labels)