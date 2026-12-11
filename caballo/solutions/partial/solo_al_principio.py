# Solo considera mover herraduras al principio: deja fijas L, L + 1, ..., N
# mientras aparezcan en orden y mueve todas las demás.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA, st4=WA]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
pos = [0] * (n + 1)
for i in range(n):
    pos[int(datos[1 + i])] = i

inicio = n
while inicio > 1 and pos[inicio - 1] < pos[inicio]:
    inicio -= 1

print(inicio - 1)
