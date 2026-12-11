# Supone que los músicos que miran en la misma dirección no tapan la vista: cada
# `>` salta las casillas vacías y los `>` y cuenta un par si encuentra un `<`
# (análogo para `v` y `^`), así que en `>><` cuenta dos pares en vez de uno.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys

datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]


def cuenta(linea, propio, opuesto):
    # Para cada músico que mira `propio`, busca el primero distinto de `.` y `propio`
    total = 0
    for k, ch in enumerate(linea):
        if ch != propio:
            continue
        resto = [x for x in linea[k + 1 :] if x not in (".", propio)]
        if resto and resto[0] == opuesto:
            total += 1
    return total


pares = 0
for fila in g:
    pares += cuenta(fila, ">", "<")
for j in range(c):
    pares += cuenta([g[i][j] for i in range(r)], "v", "^")

print(pares)
