import pickle

with open('encodings.pkl', 'rb') as f:
    data = pickle.load(f)

print(f"Loaded {len(data['encodings'])} encoding")
print(" Employees:", data['names'])
