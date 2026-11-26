import os

ENTRY = "Twelve yoghurts, no spoon, no shame \u2014 honestly, I've seen worse. It was you, last Tuesday."
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
