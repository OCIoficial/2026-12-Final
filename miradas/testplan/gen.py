# Generador de casos para Miradas (miradas).
#
# Uso: gen.py MODO [ARGS...]
#   Argumentos comunes:
#     R, C    Dimensiones del escenario (1..50).
#     VACIO   Porcentaje (0..100) de casillas vacías en la grilla base.
#     DIRS    Direcciones permitidas para los músicos:
#               todas         `^`, `v`, `<` y `>`.
#               horizontales  Solo `<` y `>` (subtarea 2).
#               verticales    Solo `^` y `v`.
#   MODO:
#     azar R C VACIO DIRS
#         Cada casilla es vacía con probabilidad VACIO/100 y si no, un músico
#         con una dirección al azar de DIRS.
#     pares R C VACIO DIRS K HUECO
#         Grilla al azar y luego se plantan K pares que se miran (`>` ... `<` en
#         una fila o `v` ... `^` en una columna, según DIRS), separados por entre
#         0 y HUECO casillas vacías. Atrapa soluciones que solo miran casillas
#         adyacentes. Con HUECO = 0 no agrega casillas vacías.
#     reinicio R C VACIO DIRS
#         Grilla al azar donde varias filas terminan en `>` y la siguiente
#         empieza con `<` (trampas de fila, usan las columnas 1 y C), y varias
#         columnas terminan en `v` y la siguiente empieza con `^` (trampas de
#         columna, usan las filas 1 y R). Atrapa soluciones que no reinician el
#         recorrido al cambiar de fila o columna. Requiere R, C >= 2. Si hay
#         trampas de fila, las de columna evitan las columnas 1 y C para no
#         pisarlas, así que necesitan C >= 4; si no, basta C >= 2.
#     patron NOMBRE R C
#         Grillas completas con estructura:
#           filas_alternadas     Cada fila es `><><...` (máximo de pares en filas).
#           columnas_alternadas  Filas de `v` y `^` alternadas (máximo en columnas).
#           al_reves             Mitad superior `^`, mitad inferior `v`: no hay pares.
#           domino               Mezcla de dominós horizontales `><` y verticales `v^`.
#     uniforme R C CH
#         Todas las casillas iguales. CH es `vacio` (`.`), `arriba` (`^`),
#         `abajo` (`v`), `izquierda` (`<`) o `derecha` (`>`).

import random
import sys

random.seed(sys.argv[1])

MODO = sys.argv[2]
ARGS = sys.argv[3:]

DIRECCIONES = {"todas": "^v<>", "horizontales": "<>", "verticales": "^v"}
CARACTERES = {"vacio": ".", "arriba": "^", "abajo": "v", "izquierda": "<", "derecha": ">"}


def base(r, c, vacio, dirs):
    return [
        ["." if random.randint(1, 100) <= vacio else random.choice(dirs) for _ in range(c)]
        for _ in range(r)
    ]


def tipos_de_par(dirs, r, c, largo):
    # Un par de largo `largo` (contando ambos extremos) cabe en una fila si C >= largo
    tipos = []
    if "<" in dirs and ">" in dirs and c >= largo:
        tipos.append("fila")
    if "^" in dirs and "v" in dirs and r >= largo:
        tipos.append("columna")
    return tipos


def plantar(g, r, c, dirs, k, hueco):
    for _ in range(k):
        h = random.randint(0, hueco)
        tipos = tipos_de_par(dirs, r, c, h + 2)
        if not tipos:
            continue
        tipo = random.choice(tipos)
        if tipo == "fila":
            i = random.randrange(r)
            j = random.randint(0, c - h - 2)
            celdas = [(i, j + d) for d in range(h + 2)]
            ini, fin = ">", "<"
        else:
            i = random.randint(0, r - h - 2)
            j = random.randrange(c)
            celdas = [(i + d, j) for d in range(h + 2)]
            ini, fin = "v", "^"
        for x, y in celdas:
            g[x][y] = "."
        g[celdas[0][0]][celdas[0][1]] = ini
        g[celdas[-1][0]][celdas[-1][1]] = fin


def patron(nombre, r, c):
    if nombre == "filas_alternadas":
        return [["><"[j % 2] for j in range(c)] for _ in range(r)]
    if nombre == "columnas_alternadas":
        return [["v^"[i % 2]] * c for i in range(r)]
    if nombre == "al_reves":
        return [["^" if i < r // 2 else "v"] * c for i in range(r)]
    if nombre == "domino":
        g = [[None] * c for _ in range(r)]
        for i in range(r):
            for j in range(c):
                if g[i][j] is not None:
                    continue
                opciones = []
                if j + 1 < c and g[i][j + 1] is None:
                    opciones.append("h")
                if i + 1 < r:
                    opciones.append("v")
                op = random.choice(opciones) if opciones else None
                if op == "h":
                    g[i][j], g[i][j + 1] = ">", "<"
                elif op == "v":
                    g[i][j], g[i + 1][j] = "v", "^"
                else:
                    g[i][j] = random.choice("^v<>")
        return g
    raise ValueError(f"patrón desconocido: {nombre}")


if MODO == "azar":
    r, c, vacio, dirs = int(ARGS[0]), int(ARGS[1]), int(ARGS[2]), DIRECCIONES[ARGS[3]]
    g = base(r, c, vacio, dirs)

elif MODO == "pares":
    r, c, vacio, dirs = int(ARGS[0]), int(ARGS[1]), int(ARGS[2]), DIRECCIONES[ARGS[3]]
    k, hueco = int(ARGS[4]), int(ARGS[5])
    g = base(r, c, vacio, dirs)
    plantar(g, r, c, dirs, k, hueco)

elif MODO == "reinicio":
    r, c, vacio, dirs = int(ARGS[0]), int(ARGS[1]), int(ARGS[2]), DIRECCIONES[ARGS[3]]
    assert r >= 2 and c >= 2
    g = base(r, c, vacio, dirs)
    trampas_fila = "<" in dirs and ">" in dirs
    if trampas_fila:
        # La fila i termina en `>` y la fila i + 1 empieza con `<`
        for i in range(0, r - 1, 2):
            g[i][c - 1] = ">"
            g[i + 1][0] = "<"
    if "^" in dirs and "v" in dirs:
        # La columna j termina en `v` y la columna j + 1 empieza con `^`. Si hay
        # trampas de fila, se usan solo las columnas 1..C-2 (j >= 1, j + 1 <= C - 2).
        inicio, fin = (1, c - 2) if trampas_fila else (0, c - 1)
        for j in range(inicio, fin, 2):
            g[r - 1][j] = "v"
            g[0][j + 1] = "^"

elif MODO == "patron":
    nombre, r, c = ARGS[0], int(ARGS[1]), int(ARGS[2])
    g = patron(nombre, r, c)

elif MODO == "uniforme":
    r, c, ch = int(ARGS[0]), int(ARGS[1]), CARACTERES[ARGS[2]]
    g = [[ch] * c for _ in range(r)]

else:
    raise ValueError(f"modo desconocido: {MODO}")

assert 1 <= r <= 50 and 1 <= c <= 50
assert len(g) == r and all(len(f) == c for f in g)
assert all(ch in ".^v<>" for f in g for ch in f)

print(r, c)
for f in g:
    print("".join(f))
