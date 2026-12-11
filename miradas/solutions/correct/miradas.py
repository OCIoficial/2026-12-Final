# Ignorando las casillas vacías, dos músicos se miran si y solo si son
# consecutivos en su fila con `>` seguido de `<`, o consecutivos en su columna
# (de arriba hacia abajo) con `v` seguido de `^`. O(R * C).
import sys


def contar(linea, primero, segundo):
    musicos = [ch for ch in linea if ch != "."]
    return sum(1 for a, b in zip(musicos, musicos[1:]) if a == primero and b == segundo)


def main():
    datos = sys.stdin.read().split()
    r, c = int(datos[0]), int(datos[1])
    g = datos[2 : 2 + r]

    pares = 0
    for fila in g:
        pares += contar(fila, ">", "<")
    for j in range(c):
        columna = [g[i][j] for i in range(r)]
        pares += contar(columna, "v", "^")

    print(pares)


main()
