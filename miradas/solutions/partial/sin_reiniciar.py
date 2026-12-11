# No reinicia el último músico visto al pasar a la siguiente fila (o columna),
# así que el final de una fila queda conectado con el inicio de la siguiente.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys

datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]

pares = 0
ultimo = "."
for i in range(r):
    for j in range(c):
        if g[i][j] == ".":
            continue
        if ultimo == ">" and g[i][j] == "<":
            pares += 1
        ultimo = g[i][j]
ultimo = "."
for j in range(c):
    for i in range(r):
        if g[i][j] == ".":
            continue
        if ultimo == "v" and g[i][j] == "^":
            pares += 1
        ultimo = g[i][j]

print(pares)
