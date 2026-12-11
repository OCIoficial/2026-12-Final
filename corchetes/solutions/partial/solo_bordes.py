# Igual que la solución, pero solo prueba sacar la primera o la última hoja, o
# las hojas en los bordes de los corchetes de la cadena golosa: para cada
# corchete [s, e], las hojas s, e y e + 1. La hoja que conviene sacar puede
# estar en el interior de un corchete.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys
from bisect import bisect_right


def main():
    datos = sys.stdin.buffer.read().split()
    n, k, c = int(datos[0]), int(datos[1]), int(datos[2])
    a = [0] + [int(x) for x in datos[3 : 3 + n]]
    p = [0] * (n + 1)
    for i in range(1, n + 1):
        p[i] = p[i - 1] + a[i]
    INF = float("inf")

    # nxt[s]: hoja más lejana que alcanza un corchete que parte en s (dos punteros).
    nxt = [0] * (n + 1)
    r = 0
    for s in range(1, n + 1):
        if r < s - 1:
            r = s - 1
        lim = p[s - 1] + c
        while r < n and p[r + 1] <= lim:
            r += 1
        nxt[s] = r

    F = [INF] * (n + 2)
    for s in range(n, 0, -1):
        t = nxt[s]
        if t == n:
            F[s] = 1 if t >= s else INF
        elif t > s:
            F[s] = F[t] + 1

    mejor = min(F[1], F[2])

    cadena = [1]
    while cadena[-1] < nxt[cadena[-1]] < n:
        cadena.append(nxt[cadena[-1]])

    # Candidatas: la última hoja y, para cada corchete [s, e] de la cadena
    # golosa, las hojas s, e y e + 1.
    candidata = [False] * (n + 2)
    candidata[n] = True
    for s in cadena:
        candidata[s] = True
        if nxt[s] >= s:
            candidata[nxt[s]] = True
            candidata[nxt[s] + 1] = True

    i = 0
    largo = len(cadena)
    for j in range(2, n + 1):
        while i < largo and nxt[cadena[i]] < j - 1:
            i += 1
        if i == largo:
            break
        if not candidata[j]:
            continue
        s = cadena[i]
        ultima = n - 1 if j == n else n
        cnt = i
        res = INF
        while True:
            if nxt[s] < s:
                break
            r = nxt[s] if nxt[s] < j - 1 else j - 1
            if j < n:
                r1 = bisect_right(p, p[s - 1] + c + a[j]) - 1
                if r1 >= j + 1:
                    r = r1
            cnt += 1
            if r == ultima:
                res = cnt
                break
            if r <= s:
                break
            s = r
            if s > j:
                res = cnt + F[s]
                break
        if res < mejor:
            mejor = res

    print("SI" if mejor <= k else "NO")


main()
