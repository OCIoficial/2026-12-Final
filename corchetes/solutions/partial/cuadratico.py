# Para cada hoja que se saca (o ninguna) recalcula la cadena golosa desde cero
# sobre las hojas restantes, con un puntero que solo avanza. O(N) por cada
# hoja sacada, O(N^2) en total.
# @ocimatic::expected [st1=OK, st2=TLE, st3=TLE]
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

mejor = golosa(a, c)
for j in range(n):
    mejor = min(mejor, golosa(a[:j] + a[j + 1 :], c))

print("SI" if mejor <= k else "NO")
