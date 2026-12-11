# Supone que la fila es una rotación k + 1, ..., N, 1, ..., k. Obtiene k a
# partir de la posición del 1 y responde min(k, N - k) (mover el bloque más
# corto).
# @ocimatic::expected [st1=WA, st2=OK, st3=WA, st4=WA]
import sys

datos = sys.stdin.buffer.read().split()
n = int(datos[0])
p = [int(x) for x in datos[1 : 1 + n]]
k = (n - p.index(1)) % n
print(min(k, n - k))
