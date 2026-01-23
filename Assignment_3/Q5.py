import time

def timer(func):
    def wrapper(*args, **kwargs):
        start_time = time.time()
        result = func(*args, **kwargs)
        end_time = time.time()
        print(f"Function took {end_time - start_time:.4f} seconds")
        return result
    return wrapper

@timer
def wait_random():
    import random
    duration = random.uniform(0.5, 1.5)
    time.sleep(duration)
    print(f"Slept for {duration:.2f} seconds")

wait_random()
