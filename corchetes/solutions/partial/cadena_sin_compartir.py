# Supone que corchetes consecutivos no necesitan compartir una hoja: el
# siguiente corchete parte en la hoja que viene después de la última del
# anterior (divide las hojas en grupos disjuntos). Mismo esquema O(N log N)
# de la solución, pero con esa transición.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys
from bisect import bisect_right

INF = float("inf")

datos = sys.stdin.buffer.read().split()
n, k, c = int(datos[0]), int(datos[1]), int(datos[2])
a = [0] + [int(x) for x in datos[3 : 3 + n]]
p = [0] * (n + 1)
for i in range(1, n + 1):
    p[i] = p[i - 1] + a[i]

nxt = [0] * (n + 1)
for s in range(1, n + 1):
    nxt[s] = bisect_right(p, p[s - 1] + c) - 1

# G[s]: grupos para cubrir s..N partiendo en s (G[N + 1] = 0).
G = [INF] * (n + 2)
G[n + 1] = 0
for s in range(n, 0, -1):
    if nxt[s] >= s:
        G[s] = G[nxt[s] + 1] + 1

mejor = min(G[1], G[2])

inicios = [1]
while inicios[-1] <= nxt[inicios[-1]] < n:
    inicios.append(nxt[inicios[-1]] + 1)

i = 0
for j in range(2, n + 1):
    # Primer grupo que contiene a j.
    while i < len(inicios) and nxt[inicios[i]] < j:
        i += 1
    if i == len(inicios):
        break
    s = inicios[i]
    if s == j:
        res = i + G[j + 1]
    else:
        r = j - 1
        if j < n:
            r1 = bisect_right(p, p[s - 1] + c + a[j]) - 1
            if r1 >= j + 1:
                r = r1
        sig = j + 1 if r == j - 1 else r + 1
        res = i + 1 + G[sig]
    mejor = min(mejor, res)

print("SI" if mejor <= k else "NO")
