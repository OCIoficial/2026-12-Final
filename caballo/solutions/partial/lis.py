# Deja fijas las herraduras de una subsecuencia creciente más larga y responde
# N - LIS. Falla porque las herraduras que no se mueven deben tener valores
# consecutivos.
# @ocimatic::expected [st1=OK, st2=OK, st3=WA, st4=WA]
import sys
from bisect import bisect_left

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
colas = []
for i in range(n):
    x = int(datos[1 + i])
    j = bisect_left(colas, x)
    if j == len(colas):
        colas.append(x)
    else:
        colas[j] = x

print(n - len(colas))
