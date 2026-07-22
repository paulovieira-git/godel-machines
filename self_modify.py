# self_modify.py

import os

# Read the source code itself
with open(__file__, "r", encoding="utf-8") as f:
    codigo = f.read()

# Counter to be changed
if "# COUNTER:" not in codigo:
    print("Bookmark not found.")
    exit()

# Read a current value
for linha in codigo.splitlines():
    if linha.startswith("# COUNTER:"):
        COUNTER = int(linha.split(":")[1].strip())
        break

new_COUNTER = COUNTER + 1

# Replace the value in the source code
codigo = codigo.replace(
    f"# COUNTER: {COUNTER}",
    f"# COUNTER: {new_COUNTER}"
)

# Rewrite the file
with open(__file__, "w", encoding="utf-8") as f:
    f.write(codigo)

print(f"The program run {COUNTER} vezes.")
print(f"The code was changec to COUNTER = {new_COUNTER}")

# COUNTER: 5