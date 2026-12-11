# Calcula L[j] (ceros consecutivos que terminan en j) y R[j] (ceros
# consecutivos que empiezan en j). Si la cancelación cubre [i, i+K-1], Emilia
# duerme L[i-1] + K + R[i+K] minutos; se toma el máximo sobre todo i.
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    # Índices desde 1, con L[0] = R[n + 1] = 0.
    L = [0] * (n + 2)
    R = [0] * (n + 2)
    for j in range(1, n + 1):
        L[j] = L[j - 1] + 1 if s[j - 1] == "0" else 0
    for j in range(n, 0, -1):
        R[j] = R[j + 1] + 1 if s[j - 1] == "0" else 0

    mejor = 0
    for i in range(1, n - k + 2):
        mejor = max(mejor, L[i - 1] + k + R[i + k])

    print(mejor)


main()
