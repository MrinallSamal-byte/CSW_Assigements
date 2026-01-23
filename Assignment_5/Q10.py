import pickle

students = {"Alice": (20, "A"), "Bob": (19, "B"), "Charlie": (21, "A")}

with open("students.pkl", "wb") as f:
    pickle.dump(students, f)

print("Pickled data saved successfully.")

with open("students.pkl", "rb") as f:
    unpickled_data = pickle.load(f)

print(f"Unpickled data: {unpickled_data}")
