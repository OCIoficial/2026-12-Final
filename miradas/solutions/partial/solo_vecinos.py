# Solo revisa músicos en casillas adyacentes (`><` en una fila o `v` sobre `^`
# en una columna), sin saltar las casillas vacías entre medio.
# @ocimatic::expected [st1=OK, st2=WA, st3=WA]
import sys

datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]

pares = 0
for i in range(r):
    for j in range(c):
        if j + 1 < c and g[i][j] == ">" and g[i][j + 1] == "<":
            pares += 1
        if i + 1 < r and g[i][j] == "v" and g[i + 1][j] == "^":
            pares += 1

print(pares)
