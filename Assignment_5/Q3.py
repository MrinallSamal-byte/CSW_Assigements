poem = """Roses are red,
Violets are blue,
Python is fun,
And so are you."""

with open("poem.txt", "w") as f:
    f.write(poem)

print("Poem written to file successfully.")
print("Reading back from poem.txt:")

with open("poem.txt", "r") as f:
    print(f.read())
