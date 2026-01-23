import numpy as np

angles_deg = np.array([0, 30, 45, 60, 90])
angles_rad = np.radians(angles_deg)

sin_vals = np.sin(angles_rad)
cos_vals = np.cos(angles_rad)
tan_vals = np.tan(angles_rad)

print(f"{'Angle(deg)':<12} {'Angle(rad)':<12} {'Sin':<12} {'Cos':<12} {'Tan':<12}")
for i in range(len(angles_deg)):
    print(f"{angles_deg[i]:<12} {angles_rad[i]:<12.4f} {sin_vals[i]:<12.4f} {cos_vals[i]:<12.4f} {tan_vals[i]:<12.4f}")
