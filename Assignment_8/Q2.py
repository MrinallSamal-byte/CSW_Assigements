import numpy as np

v1 = np.random.rand(5)
v2 = np.random.rand(5)

print(f"v1 length: {np.linalg.norm(v1)}")
print(f"v2 length: {np.linalg.norm(v2)}")

v1_norm = v1 / np.linalg.norm(v1)
v2_norm = v2 / np.linalg.norm(v2)
print(f"v1 normalized: {v1_norm}")
print(f"v2 normalized: {v2_norm}")

cos_angle = np.dot(v1, v2) / (np.linalg.norm(v1) * np.linalg.norm(v2))
angle_rad = np.arccos(np.clip(cos_angle, -1, 1))
angle_deg = np.degrees(angle_rad)
print(f"Angle: {angle_rad:.4f} radians, {angle_deg:.4f} degrees")
