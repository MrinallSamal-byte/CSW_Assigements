def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def classify_numbers(numbers):
    result = {
        "Prime": [],
        "Composite": [],
        "Perfect Squares": [],
        "Perfect Cubes": []
    }
    
    for num in numbers:
        if is_prime(num):
            result["Prime"].append(num)
        elif num > 1:
            result["Composite"].append(num)
        
        sqrt = int(num ** 0.5)
        if sqrt * sqrt == num:
            result["Perfect Squares"].append(num)
        
        cbrt = round(num ** (1/3))
        if cbrt ** 3 == num:
            result["Perfect Cubes"].append(num)
    
    return result

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
result = classify_numbers(numbers)
print(result)
