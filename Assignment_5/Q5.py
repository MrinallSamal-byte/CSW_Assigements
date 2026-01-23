with open("test.txt", "r") as f:
    first_10 = f.read(10)
    print(f"First 10 characters: {first_10}")
    
    f.seek(0)
    full_content = f.read()
    print(f"Full file contents after seek(): {full_content}")
