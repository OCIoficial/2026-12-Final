# Prueba activar la cancelación en cada '1' (o en N-K+1 si no cabe) y cuenta
# los ceros a la izquierda y a la derecha avanzando de a un minuto, sin
# precalcular L y R. Es correcto, pero toma O(N) por cada '1' en el peor caso.
# @ocimatic::expected [st1=OK, st2=OK, st3=TLE]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    # Si Javier nunca ronca, Emilia duerme toda la noche.
    mejor = n if "1" not in s else 0
    for j in range(n):
        if s[j] != "1":
            continue
        i = min(j, n - k)  # la cancelación cubre [i, i + k - 1]
        izq = i - 1
        while izq >= 0 and s[izq] == "0":
            izq -= 1
        der = i + k
        while der < n and s[der] == "0":
            der += 1
        mejor = max(mejor, der - izq - 1)

    print(mejor)


main()
