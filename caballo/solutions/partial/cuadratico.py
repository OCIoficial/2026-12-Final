# Idea correcta, pero sin arreglo de posiciones: busca x + 1 recorriendo la
# fila hacia la derecha desde la posición de x (y si no lo encuentra, desde el
# principio). Es O(N) para rotaciones, pero O(N^2) en el peor caso.
# @ocimatic::expected [st1=OK, st2=OK, st3=OK, st4=TLE]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
p = [int(x) for x in datos[1 : 1 + n]]

actual_pos = 0
while p[actual_pos] != 1:
    actual_pos += 1

mejor = 1
actual = 1
for x in range(2, n + 1):
    j = actual_pos + 1
    while j < n and p[j] != x:
        j += 1
    if j < n:
        actual += 1
    else:
        j = 0
        while p[j] != x:
            j += 1
        actual = 1
    actual_pos = j
    mejor = max(mejor, actual)

print(n - mejor)
