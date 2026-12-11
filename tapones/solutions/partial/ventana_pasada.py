# Permite que la cancelación se active en cualquier minuto i <= N, aunque se
# salga de la noche, y cuenta igual L[i-1] + K + R[i+K] (sumando minutos que
# no existen).
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    # R tiene espacio extra para no salirse del arreglo cuando i + K > N + 1.
    L = [0] * (n + 2)
    R = [0] * (n + k + 2)
    for j in range(1, n + 1):
        L[j] = L[j - 1] + 1 if s[j - 1] == "0" else 0
    for j in range(n, 0, -1):
        R[j] = R[j + 1] + 1 if s[j - 1] == "0" else 0

    mejor = 0
    for i in range(1, n + 1):
        mejor = max(mejor, L[i - 1] + k + R[i + k])

    print(mejor)


main()
