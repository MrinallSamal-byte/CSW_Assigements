import os
from datetime import datetime

note = input("Enter a diary note: ")

if os.path.exists("diary.txt"):
    print("File already exists. Not overwriting.")
else:
    with open("diary.txt", "w") as f:
        f.write(f"{datetime.now()}\n{note}\n")
    print("Diary entry saved.")

try:
    with open("diary.txt", "r") as f:
        print("Contents of diary.txt:")
        print(f.read())
except FileNotFoundError:
    print("File not found. Please check the name.")
