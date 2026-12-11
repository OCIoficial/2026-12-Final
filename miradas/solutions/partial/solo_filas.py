# Solo cuenta los pares que se miran dentro de una misma fila (`>` seguido de
# `<`) y se olvida de los pares en una misma columna.
# @ocimatic::expected [st1=WA, st2=OK, st3=WA]
import sys

datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]

pares = 0
for fila in g:
    ultimo = "."
    for ch in fila:
        if ch == ".":
            continue
        if ultimo == ">" and ch == "<":
            pares += 1
        ultimo = ch

print(pares)
