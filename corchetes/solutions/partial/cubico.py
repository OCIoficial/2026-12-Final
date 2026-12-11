# Para cada hoja que se saca (o ninguna) calcula con programación dinámica la
# mínima cantidad de corchetes de una cadena que cubra las hojas restantes:
# dp[r] = 1 + min(dp[l..r-1]), donde [l, r] es el corchete más largo que
# termina en r. Si cada corchete abarca a lo más L hojas, cuesta O(N * L) por
# cada hoja sacada, O(N^2 * L) en total (O(N^3) en el peor caso).
# @ocimatic::expected [st1=OK, st2=TLE, st3=TLE]
import sys

INF = float("inf")


def minima_cadena(b, c):
    m = len(b)
    dp = [INF] * m
    for r in range(m):
        suma = 0
        l = r + 1
        while l > 0 and suma + b[l - 1] <= c:
            suma += b[l - 1]
            l -= 1
        if l == 0:
            dp[r] = 1
        elif l < r:
            dp[r] = min(dp[l:r]) + 1
    return dp[m - 1]


datos = sys.stdin.buffer.read().split()
n, k, c = int(datos[0]), int(datos[1]), int(datos[2])
a = [int(x) for x in datos[3 : 3 + n]]

mejor = minima_cadena(a, c)
for j in range(n):
    mejor = min(mejor, minima_cadena(a[:j] + a[j + 1 :], c))

print("SI" if mejor <= k else "NO")
