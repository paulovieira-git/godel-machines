# self_modify.py

import os

# Ler o próprio código-fonte
with open(__file__, "r", encoding="utf-8") as f:
    codigo = f.read()

# Contador que será alterado
if "# CONTADOR:" not in codigo:
    print("Marcador não encontrado.")
    exit()

# Encontrar o valor atual
for linha in codigo.splitlines():
    if linha.startswith("# CONTADOR:"):
        contador = int(linha.split(":")[1].strip())
        break

novo_contador = contador + 1

# Substituir o valor no código
codigo = codigo.replace(
    f"# CONTADOR: {contador}",
    f"# CONTADOR: {novo_contador}"
)

# Escrever novamente o ficheiro
with open(__file__, "w", encoding="utf-8") as f:
    f.write(codigo)

print(f"O programa executou-se {contador} vezes.")
print(f"O código foi alterado para CONTADOR = {novo_contador}")

# CONTADOR: 5