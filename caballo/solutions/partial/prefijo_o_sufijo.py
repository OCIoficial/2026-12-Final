# Solo considera dejar fijas 1, 2, ..., L (moviendo el resto al final) o
# L, L + 1, ..., N (moviendo el resto al principio) y toma la mejor opción.
# Olvida las corridas que están al medio de los valores.
# @ocimatic::expected [st1=OK, st2=OK, st3=WA, st4=WA]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
pos = [0] * (n + 1)
for i in range(n):
    pos[int(datos[1 + i])] = i

prefijo = 1
while prefijo < n and pos[prefijo] < pos[prefijo + 1]:
    prefijo += 1
inicio = n
while inicio > 1 and pos[inicio - 1] < pos[inicio]:
    inicio -= 1
sufijo = n - inicio + 1

print(min(n - prefijo, n - sufijo))
