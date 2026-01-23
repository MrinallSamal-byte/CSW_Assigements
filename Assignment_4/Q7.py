import re

text = "Random <tag>first</tag> some text <tag>second</tag> end"

greedy = re.search(r'<tag>.*</tag>', text)
print(f"Greedy match: {greedy.group()}")

non_greedy = re.findall(r'<tag>.*?</tag>', text)
print(f"Non-greedy matches: {non_greedy}")
