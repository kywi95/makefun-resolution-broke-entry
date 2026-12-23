import os

ENTRY = "I quit sugar on Jan 1; by Jan 2 the cake had a lawyer."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")



