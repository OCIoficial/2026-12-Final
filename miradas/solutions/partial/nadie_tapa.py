# Ignora que los músicos tapan la vista: cada `>` cuenta un par si hay algún `<`
# a su derecha, y cada `v` si hay algún `^` debajo, sin importar los músicos
# entre medio ni revisar que se miren mutuamente.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys

datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]

pares = 0
for i in range(r):
    for j in range(c):
        if g[i][j] == ">" and "<" in g[i][j + 1 :]:
            pares += 1
        if g[i][j] == "v" and any(g[x][j] == "^" for x in range(i + 1, r)):
            pares += 1

print(pares)
