# Prueba cada posición de la cancelación, reemplaza esos K minutos por ceros
# y busca el bloque de ceros más largo recorriendo toda la cadena. O(N^2).
# @ocimatic::expected [st1=OK, st2=TLE, st3=TLE]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    mejor = 0
    for i in range(n - k + 1):
        t = s[:i] + "0" * k + s[i + k :]
        mejor = max(mejor, max(len(bloque) for bloque in t.split("1")))

    print(mejor)


main()
