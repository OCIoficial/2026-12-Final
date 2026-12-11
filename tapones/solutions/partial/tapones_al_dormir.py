# Supone que Emilia activa la cancelación justo cuando se queda dormida (en un
# minuto sin ronquido), así que solo extiende el sueño hacia la derecha.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    R = [0] * (n + 2)
    for j in range(n, 0, -1):
        R[j] = R[j + 1] + 1 if s[j - 1] == "0" else 0

    mejor = 0
    for a in range(1, n + 1):
        if s[a - 1] != "0":
            continue
        fin = a + k  # primer minuto sin cancelación
        duerme = n - a + 1 if fin > n else k + R[fin]
        mejor = max(mejor, duerme)

    print(mejor)


main()
