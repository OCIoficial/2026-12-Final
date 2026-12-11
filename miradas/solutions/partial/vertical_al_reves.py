# Confunde la orientación vertical: en cada columna cuenta un `^` seguido (hacia
# abajo) de un `v`, en vez de un `v` seguido de un `^`.
# @ocimatic::expected [st1=WA, st2=OK, st3=WA]
import sys


def contar(linea, primero, segundo):
    musicos = [ch for ch in linea if ch != "."]
    return sum(1 for a, b in zip(musicos, musicos[1:]) if a == primero and b == segundo)


datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]

pares = 0
for fila in g:
    pares += contar(fila, ">", "<")
for j in range(c):
    pares += contar([g[i][j] for i in range(r)], "^", "v")

print(pares)
