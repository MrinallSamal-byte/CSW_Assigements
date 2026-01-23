class MyClass:
    def __new__(cls, value):
        print("__new__ called")
        instance = object.__new__(cls)
        return instance
    
    def __init__(self, value):
        print("__init__ called")
        self.value = value

class ModifiedInt(int):
    def __new__(cls, value):
        print(f"Creating modified integer with value {value}")
        return int.__new__(cls, value * 2)

obj = MyClass(10)
print(f"Object value: {obj.value}")

modified = ModifiedInt(5)
print(f"Modified integer value: {modified}")
