import numpy as np

def generate_and_analyze():
    data = np.random.randn(1000)
    mean = np.mean(data)
    std = np.std(data)
    return data, mean, std

def analyze_distribution(data, mean, std):
    within_1std = np.sum((data >= mean - std) & (data <= mean + std))
    within_2std = np.sum((data >= mean - 2*std) & (data <= mean + 2*std))
    within_3std = np.sum((data >= mean - 3*std) & (data <= mean + 3*std))
    
    return {
        "1_std": within_1std,
        "2_std": within_2std,
        "3_std": within_3std
    }

data, mean, std = generate_and_analyze()
result = analyze_distribution(data, mean, std)
print(f"Mean: {mean:.4f}, Std: {std:.4f}")
print(result)
