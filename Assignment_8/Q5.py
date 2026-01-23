import numpy as np

sugar = np.array(np.random.randint(85, 160, size=10))
print("Blood sugar levels:", sugar)

normal_mask = sugar < 100
prediabetic_mask = (sugar >= 100) & (sugar <= 139)
diabetic_mask = sugar >= 140

condition = np.empty(sugar.shape, dtype=object)
condition[normal_mask] = "Normal"
condition[prediabetic_mask] = "Pre-Diabetic"
condition[diabetic_mask] = "Diabetic"

print("\nPatient Conditions:")
print(condition)
