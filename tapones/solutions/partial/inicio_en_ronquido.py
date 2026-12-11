# Solo prueba activar la cancelación justo en un ronquido (o en N-K+1 si no
# cabe), y para cada opción recorre toda la cadena buscando el bloque de
# ceros más largo. Es correcto, pero toma O(N) por cada '1'.
# @ocimatic::expected [st1=OK, st2=OK, st3=TLE]
import sys


def main():
    datos = sys.stdin.read().split()
    n, k = int(datos[0]), int(datos[1])
    s = datos[2]

    inicios = [min(i, n - k) for i in range(n) if s[i] == "1"]
    # Si Javier nunca ronca, da lo mismo dónde se active.
    if not inicios:
        inicios = [0]

    mejor = 0
    for i in inicios:
        t = s[:i] + "0" * k + s[i + k :]
        mejor = max(mejor, max(len(bloque) for bloque in t.split("1")))

    print(mejor)


main()
