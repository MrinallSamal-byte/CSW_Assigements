numbers = list(map(int, input("Enter integers separated by spaces: ").split()))
first, second, *remaining = numbers
print(f"First number: {first}")
print(f"Second number: {second}")
print(f"Remaining numbers: {remaining}")

first, second = second, first
print(f"After swapping: First: {first}, Second: {second}")
print(f"Sum of remaining numbers: {sum(remaining)}")

if len(numbers) >= 3:
    f, *middle, last = numbers
    print(f"Unpacking Example:")
    print(f"First: {f}")
    print(f"Middle: {middle}")
    print(f"Last: {last}")
