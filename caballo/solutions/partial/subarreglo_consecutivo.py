# Deja fijo el tramo contiguo más largo con P[i + 1] = P[i] + 1. Falla porque
# las herraduras que no se mueven no necesitan estar una al lado de la otra.
# @ocimatic::expected [st1=WA, st2=OK, st3=WA, st4=WA]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
p = [int(x) for x in datos[1 : 1 + n]]

mejor = 1
actual = 1
for i in range(1, n):
    if p[i] == p[i - 1] + 1:
        actual += 1
        mejor = max(mejor, actual)
    else:
        actual = 1

print(n - mejor)
