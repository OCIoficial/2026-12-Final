# Solo prueba activar la cancelación en el primer '1' de cada bloque de unos
# (o en N-K+1 si no cabe), usando L y R. Falla cuando conviene tapar el final
# de un bloque de unos más largo que K.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    L = [0] * (n + 2)
    R = [0] * (n + 2)
    for j in range(1, n + 1):
        L[j] = L[j - 1] + 1 if s[j - 1] == "0" else 0
    for j in range(n, 0, -1):
        R[j] = R[j + 1] + 1 if s[j - 1] == "0" else 0

    # Si Javier nunca ronca, Emilia duerme toda la noche.
    mejor = n if "1" not in s else 0
    for j in range(1, n + 1):
        if s[j - 1] == "1" and (j == 1 or s[j - 2] == "0"):
            i = min(j, n - k + 1)
            mejor = max(mejor, L[i - 1] + k + R[i + k])

    print(mejor)


main()
