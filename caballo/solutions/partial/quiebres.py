# Cuenta los quiebres (x con pos[x] > pos[x + 1]) suponiendo que cada uno se
# arregla con un movimiento. Falla porque arreglar un quiebre puede requerir
# mover muchas herraduras.
# @ocimatic::expected [st1=OK, st2=WA, st3=WA, st4=WA]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
pos = [0] * (n + 1)
for i in range(n):
    pos[int(datos[1 + i])] = i

print(sum(1 for x in range(1, n) if pos[x] > pos[x + 1]))
