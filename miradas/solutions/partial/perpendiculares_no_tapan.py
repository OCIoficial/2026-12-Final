# Supone que los músicos que miran en la dirección perpendicular no tapan la
# vista: al recorrer una fila ignora los `^` y `v`, y al recorrer una columna
# ignora los `<` y `>`, como si fueran casillas vacías.
# @ocimatic::expected [st1=WA, st2=OK, st3=WA]
import sys


def contar(linea, primero, segundo):
    musicos = [ch for ch in linea if ch in (primero, segundo)]
    return sum(1 for a, b in zip(musicos, musicos[1:]) if a == primero and b == segundo)


datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]

pares = 0
for fila in g:
    pares += contar(fila, ">", "<")
for j in range(c):
    pares += contar([g[i][j] for i in range(r)], "v", "^")

print(pares)
