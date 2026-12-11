# Supone que la cancelación tapa K ronquidos cualesquiera (no necesariamente
# en minutos consecutivos) y busca con dos punteros el tramo más largo con a
# lo más K caracteres '1'.
# @ocimatic::expected [st1=WA, st2=WA, st3=WA]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    mejor = unos = izq = 0
    for der in range(n):
        if s[der] == "1":
            unos += 1
        while unos > k:
            if s[izq] == "1":
                unos -= 1
            izq += 1
        mejor = max(mejor, der - izq + 1)

    print(mejor)


main()
