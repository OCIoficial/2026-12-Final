# Fuerza bruta: BFS sobre todas las permutaciones alcanzables, probando mover
# cada herradura al principio o al final. Solo sirve para N muy pequeño.
# @ocimatic::expected [st1=OK, st2=TLE, st3=TLE, st4=TLE]
import sys
from collections import deque

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
p = tuple(int(x) for x in datos[1 : 1 + n])
ordenada = tuple(range(1, n + 1))

dist = {p: 0}
q = deque([p])
while q:
    actual = q.popleft()
    d = dist[actual]
    if actual == ordenada:
        print(d)
        break
    for i in range(n):
        resto = actual[:i] + actual[i + 1 :]
        for sig in ((actual[i],) + resto, resto + (actual[i],)):
            if sig not in dist:
                dist[sig] = d + 1
                q.append(sig)
