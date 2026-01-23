import random

def sensor_data_stream():
    while True:
        yield random.uniform(20, 30)

sensor = sensor_data_stream()
print("First 10 sensor readings:")
for i in range(10):
    temp = next(sensor)
    print(f"Reading {i+1}: {temp:.2f}°C")
