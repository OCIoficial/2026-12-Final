# Para cada músico busca al primero que ve y revisa si este lo ve de vuelta,
# pero no divide por 2, así que cuenta cada par dos veces.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys

DIRECCION = {"^": (-1, 0), "v": (1, 0), "<": (0, -1), ">": (0, 1)}

datos = sys.stdin.read().split()
r, c = int(datos[0]), int(datos[1])
g = datos[2 : 2 + r]


def primero_que_ve(i, j):
    di, dj = DIRECCION[g[i][j]]
    x, y = i + di, j + dj
    while 0 <= x < r and 0 <= y < c:
        if g[x][y] != ".":
            return (x, y)
        x, y = x + di, y + dj
    return None


miradas = 0
for i in range(r):
    for j in range(c):
        if g[i][j] == ".":
            continue
        otro = primero_que_ve(i, j)
        if otro is not None and primero_que_ve(*otro) == (i, j):
            miradas += 1

print(miradas)
