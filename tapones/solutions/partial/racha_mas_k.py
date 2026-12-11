# Toma el bloque de ceros más largo y le suma K (sin pasarse de N), como si la
# cancelación siempre pudiera alargar ese bloque sin tapar otros ceros.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    racha = max(len(bloque) for bloque in s.split("1"))
    print(min(n, racha + k))


main()
