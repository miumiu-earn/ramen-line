import os

line = "Simmer ginger-garlic broth, whisk miso and sesame, add springy noodles, soft egg, corn, scallions and chili oil; slurp hot before the noodles soften."
assert 1 <= len(line) <= 200, len(line)
os.makedirs("output", exist_ok=True)
with open("output/entry.txt", "w", encoding="utf-8") as f:
    f.write(line + "\n")
print(len(line), line)  # verified
