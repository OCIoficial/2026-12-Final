# Generador de casos para Caballo (caballo).
#
# Uso: gen.py MODO N [ARGS...]
#   N: cantidad de herraduras (1..200000)
#   MODO:
#     rotacion N K           Rotación k + 1, ..., N, 1, ..., k. K puede ser un
#                            número entre 0 y N - 1 o `azar` (entre 1 y N - 1).
#     azar N                 Permutación al azar.
#     invertida N            N, N - 1, ..., 1 (respuesta N - 1).
#     casi_ordenada N M      Fila ordenada a la que se le aplican M movimientos
#                            inversos al azar (sacar la primera o la última
#                            herradura e insertarla en cualquier posición), por
#                            lo que la respuesta es a lo más M.
#     corrida N L            Los valores V, V + 1, ..., V + L - 1 van en
#                            posiciones crecientes al azar y el resto se
#                            desordena. Si L <= N - 2, V se elige para no tocar
#                            el 1 ni el N, por lo que la corrida queda al medio de
#                            los valores. La corrida no es contigua y puede
#                            alargarse por casualidad con los valores desordenados
#                            (atrapa a `solo_al_final`, `solo_al_principio`,
#                            `prefijo_o_sufijo` y `subarreglo_consecutivo`).
#     bloques N B            Divide 1..N en B bloques de valores consecutivos y
#                            los intercala al azar manteniendo el orden dentro de
#                            cada bloque.
#     dos_crecientes N       Separa los valores en dos conjuntos al azar y pone
#                            uno ordenado seguido del otro ordenado. Hay un tramo
#                            creciente muy largo y una LIS de largo >= N / 2, pero
#                            las corridas de valores consecutivos son cortas
#                            (atrapa a `lis` y `subarreglo_creciente`).

import random
import sys

random.seed(sys.argv[1])

MODO = sys.argv[2]
N = int(sys.argv[3])
ARGS = sys.argv[4:]

assert 1 <= N <= 200_000


def rotacion(n, k):
    return list(range(k + 1, n + 1)) + list(range(1, k + 1))


def leer_k(s):
    if s == "azar":
        assert N >= 2
        return random.randint(1, N - 1)
    k = int(s)
    assert 0 <= k < N
    return k


if MODO == "rotacion":
    p = rotacion(N, leer_k(ARGS[0]))

elif MODO == "azar":
    p = list(range(1, N + 1))
    random.shuffle(p)

elif MODO == "invertida":
    p = list(range(N, 0, -1))

elif MODO == "casi_ordenada":
    m = int(ARGS[0])
    p = list(range(1, N + 1))
    for _ in range(m):
        x = p.pop(0) if random.randrange(2) == 0 else p.pop()
        p.insert(random.randint(0, N - 1), x)

elif MODO == "corrida":
    largo = int(ARGS[0])
    assert 1 <= largo <= N
    if largo <= N - 2:
        v = random.randint(2, N - largo)
    else:
        v = random.randint(1, N - largo + 1)
    resto = [x for x in range(1, N + 1) if not v <= x < v + largo]
    random.shuffle(resto)
    posiciones = set(random.sample(range(N), largo))
    p = []
    siguiente = v
    for i in range(N):
        if i in posiciones:
            p.append(siguiente)
            siguiente += 1
        else:
            p.append(resto.pop())

elif MODO == "bloques":
    b = int(ARGS[0])
    assert 1 <= b <= N
    cortes = sorted(random.sample(range(1, N), b - 1))
    limites = [0] + cortes + [N]
    bloques = [list(range(limites[i] + 1, limites[i + 1] + 1)) for i in range(b)]
    # Intercalar: elegir el bloque de cada posición al azar según lo que queda.
    etiquetas = [i for i in range(b) for _ in bloques[i]]
    random.shuffle(etiquetas)
    indices = [0] * b
    p = []
    for e in etiquetas:
        p.append(bloques[e][indices[e]])
        indices[e] += 1

elif MODO == "dos_crecientes":
    a = []
    c = []
    for x in range(1, N + 1):
        (a if random.randrange(2) == 0 else c).append(x)
    p = a + c

else:
    raise ValueError(f"modo desconocido: {MODO}")

assert sorted(p) == list(range(1, N + 1))
print(N)
print(*p)
