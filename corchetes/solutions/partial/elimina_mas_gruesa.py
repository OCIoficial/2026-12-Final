# Solo prueba no sacar ninguna hoja o sacar la hoja más gruesa (la primera si
# hay empate), y calcula la cadena golosa en cada caso.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys

INF = float("inf")


def golosa(b, c):
    m = len(b)
    s = r = 0
    suma = b[0]
    if suma > c:
        return INF
    cnt = 0
    while True:
        while r + 1 < m and suma + b[r + 1] <= c:
            r += 1
            suma += b[r]
        cnt += 1
        if r == m - 1:
            return cnt
        if r == s:
            return INF
        s = r
        suma = b[r]


datos = sys.stdin.buffer.read().split()
n, k, c = int(datos[0]), int(datos[1]), int(datos[2])
a = [int(x) for x in datos[3 : 3 + n]]

j = a.index(max(a))
mejor = min(golosa(a, c), golosa(a[:j] + a[j + 1 :], c))

print("SI" if mejor <= k else "NO")
