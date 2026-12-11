# Las herraduras que no se mueven deben ser un bloque de valores consecutivos
# v, v + 1, ..., w que ya aparecen en orden de izquierda a derecha. Con pos[x]
# la posición de x, la respuesta es N menos la corrida más larga de valores
# con pos[x] < pos[x + 1].
import sys


def main():
    datos = sys.stdin.buffer.read().split()
    n = int(datos[0])
    pos = [0] * (n + 1)
    for i in range(n):
        pos[int(datos[1 + i])] = i

    mejor = 1
    actual = 1
    for x in range(2, n + 1):
        if pos[x - 1] < pos[x]:
            actual += 1
            if actual > mejor:
                mejor = actual
        else:
            actual = 1

    print(n - mejor)


main()
