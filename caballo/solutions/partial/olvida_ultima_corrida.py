# Idea correcta, pero solo actualiza el máximo cuando la corrida se corta,
# olvidando la última corrida (la que termina en N).
# @ocimatic::expected [st1=WA, st2=WA, st3=WA, st4=WA]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
pos = [0] * (n + 1)
for i in range(n):
    pos[int(datos[1 + i])] = i

mejor = 0
actual = 1
for x in range(2, n + 1):
    if pos[x - 1] < pos[x]:
        actual += 1
    else:
        mejor = max(mejor, actual)
        actual = 1

print(n - mejor)
