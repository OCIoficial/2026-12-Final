# Generador de casos para Corchetes (corchetes).
#
# Uso: gen.py N MAX_A L MODO RESP
#   N: cantidad de hojas (2..200000)
#   MAX_A: grosor máximo de las hojas "normales" (grosores al azar en 1..MAX_A)
#   L: cantidad aproximada de hojas por corchete. Se usa C ≈ L * MAX_A / 2, y
#      siempre C >= 2 * MAX_A para que dos hojas normales vecinas quepan juntas.
#   MODO:
#     azar        Hojas al azar. Se ajusta C para que sacar una hoja ahorre al
#                 menos un corchete (atrapa a quien nunca saca hojas).
#     sin_mejora  Hojas al azar. Se ajusta C para que sacar una hoja no ahorre
#                 nada (no sacar ninguna es óptimo).
#     medio       Una hoja del medio es tan gruesa que no cabe con ninguna de sus
#                 vecinas (a veces ni sola): hay que sacarla.
#     primera     La primera hoja no cabe en un corchete: hay que sacarla.
#     ultima      La última hoja no cabe en un corchete: hay que sacarla.
#     segundo     Como medio, pero el corchete que llega a la hoja anterior a la
#                 gruesa está lleno y no puede saltársela: la salta el corchete
#                 siguiente, que parte en esa hoja anterior.
#     gruesa      Como medio, pero además hay otra hoja aún más gruesa que sí
#                 cabe con sus vecinas: sacar la más gruesa no sirve.
#     imposible   Dos hojas gruesas lejos una de la otra: no hay solución sacando
#                 a lo más una hoja. La respuesta es NO con K = N.
#     total       Hojas al azar y C = (suma total) - (hoja más gruesa): basta un
#                 corchete sacando la más gruesa. Con RESP = no se resta 1 a C.
#   RESP:
#     si   K = mínimo de corchetes (SI justo).
#     no   K = mínimo - 1 (NO por uno).
#
# El generador calcula el mínimo de corchetes con el mismo algoritmo de la
# solución (O(N log N)) para fijar K.

import random
import sys
from bisect import bisect_right

random.seed(sys.argv[1])

N = int(sys.argv[2])
MAX_A = int(sys.argv[3])
L = int(sys.argv[4])
MODO = sys.argv[5]
RESP = sys.argv[6]

MAX_GROSOR = 10**9
MAX_C = 10**15
INF = float("inf")

assert 2 <= N <= 200_000
assert 1 <= MAX_A <= MAX_GROSOR
assert RESP in ("si", "no")


def golosa(a, c):
    """Corchetes de la cadena golosa sin sacar hojas (INF si es imposible)."""
    m = len(a)
    if a[0] > c:
        return INF
    s = r = 0
    suma = a[0]
    cnt = 0
    while True:
        while r + 1 < m and suma + a[r + 1] <= c:
            r += 1
            suma += a[r]
        cnt += 1
        if r == m - 1:
            return cnt
        if r == s:
            return INF
        s = r
        suma = a[r]


def minimo(a0, c):
    """Mínimo de corchetes sacando a lo más una hoja (INF si es imposible)."""
    n = len(a0)
    a = [0] + a0
    p = [0] * (n + 1)
    for i in range(1, n + 1):
        p[i] = p[i - 1] + a[i]
    nxt = [0] * (n + 1)
    r = 0
    for s in range(1, n + 1):
        r = max(r, s - 1)
        while r < n and p[r + 1] <= p[s - 1] + c:
            r += 1
        nxt[s] = r
    F = [INF] * (n + 2)
    for s in range(n, 0, -1):
        t = nxt[s]
        if t == n:
            F[s] = 1 if t >= s else INF
        elif t > s:
            F[s] = F[t] + 1
    mejor = min(F[1], F[2])
    cadena = [1]
    while cadena[-1] < nxt[cadena[-1]] < n:
        cadena.append(nxt[cadena[-1]])
    i = 0
    for j in range(2, n + 1):
        while i < len(cadena) and nxt[cadena[i]] < j - 1:
            i += 1
        if i == len(cadena):
            break
        s = cadena[i]
        ultima = n - 1 if j == n else n
        cnt = i
        res = INF
        while nxt[s] >= s:
            r = min(nxt[s], j - 1)
            if j < n:
                r1 = bisect_right(p, p[s - 1] + c + a[j]) - 1
                if r1 >= j + 1:
                    r = r1
            cnt += 1
            if r == ultima:
                res = cnt
                break
            if r <= s:
                break
            s = r
            if s > j:
                res = cnt + F[s]
                break
        mejor = min(mejor, res)
    return mejor


def hojas(n):
    return [random.randint(1, MAX_A) for _ in range(n)]


def capacidad():
    c = int(L * (MAX_A + 1) / 2 * random.uniform(0.8, 1.2))
    return min(MAX_C, max(2 * MAX_A, c))


def cadena_golosa(a, c):
    """Pares (inicio, fin) de los corchetes de la cadena golosa (0-indexado)."""
    res = []
    s = r = 0
    suma = a[0]
    while True:
        while r + 1 < len(a) and suma + a[r + 1] <= c:
            r += 1
            suma += a[r]
        res.append((s, r))
        if r == len(a) - 1 or r == s:
            return res
        s = r
        suma = a[r]


def gruesa_para(c, vecinas):
    """Grosor que no cabe con ninguna de sus vecinas."""
    lo = c - min(vecinas) + 1
    hi = MAX_GROSOR
    assert lo <= hi, "C demasiado grande para insertar una hoja gruesa"
    if random.random() < 0.5:
        hi = min(hi, c)  # Cabe sola, pero no con sus vecinas.
    return random.randint(lo, max(lo, hi))


def insertar_gruesa(a, c, pos):
    """Inserta una hoja gruesa entre a[pos - 1] y a[pos]."""
    x = gruesa_para(c, [a[pos - 1], a[pos]])
    a.insert(pos, x)


def ajustar_c(a, quiero_mejora):
    """Busca C tal que (minimo < golosa) == quiero_mejora, y minimo >= 2 si RESP = no."""
    for intento in range(60):
        c = capacidad()
        f = golosa(a, c)
        if quiero_mejora and f >= 2:
            # Menor C con la misma cantidad de corchetes de la cadena golosa:
            # la cadena queda apretada y sacar una hoja suele ahorrar uno.
            lo, hi = 2 * MAX_A, c
            while lo < hi:
                mid = (lo + hi) // 2
                if golosa(a, mid) <= f:
                    hi = mid
                else:
                    lo = mid + 1
            c = lo + random.randint(0, intento)
            f = golosa(a, c)
        m = minimo(a, c)
        if (m < f) == quiero_mejora and (RESP == "si" or m >= 2):
            return c
        if intento % 10 == 9:
            a[:] = hojas(len(a))
    raise RuntimeError("no se encontró C adecuado")


if MODO in ("azar", "sin_mejora"):
    a = hojas(N)
    c = ajustar_c(a, MODO == "azar")

elif MODO == "total":
    a = hojas(N)
    c = sum(a) - max(a) - (1 if RESP == "no" else 0)

elif MODO in ("medio", "imposible"):
    a = hojas(N - (2 if MODO == "imposible" else 1))
    c = capacidad()
    if MODO == "imposible":
        insertar_gruesa(a, c, random.randint(1, len(a) // 2 - 1))
        insertar_gruesa(a, c, random.randint(len(a) // 2 + 1, len(a) - 1))
    else:
        insertar_gruesa(a, c, random.randint(len(a) // 4, 3 * len(a) // 4))

elif MODO in ("primera", "ultima"):
    a = hojas(N)
    c = capacidad()
    assert c < MAX_GROSOR
    x = random.randint(c + 1, MAX_GROSOR)
    if MODO == "primera":
        a[0] = x
    else:
        a[-1] = x

elif MODO == "segundo":
    a = hojas(N - 1)
    c = capacidad()
    # Un corchete [s, e] de la cadena golosa que no puede llegar a e + 1; la
    # hoja gruesa se inserta justo después de e.
    corchetes = [(s, e) for (s, e) in cadena_golosa(a, c) if e + 1 < len(a)]
    corchetes = corchetes[len(corchetes) // 4 : max(1, 3 * len(corchetes) // 4)]
    s, e = random.choice(corchetes)
    assert sum(a[s : e + 2]) > c
    insertar_gruesa(a, c, e + 1)

elif MODO == "gruesa":
    a = hojas(N - 4)
    c = capacidad()
    assert c - 1 <= MAX_GROSOR
    # Hoja gruesa obligatoria en la primera mitad, con vecinas de grosor >= 3
    # para que la hoja trampa (C - 1) sea más gruesa que ella.
    pos = random.randint(1, len(a) // 2 - 1)
    a[pos - 1] = max(a[pos - 1], 3)
    a[pos] = max(a[pos], 3)
    x = c - min(a[pos - 1], a[pos]) + 1
    a.insert(pos, x)
    # Hoja trampa de grosor C - 1 con vecinas de grosor 1 en la segunda mitad.
    pos = random.randint(len(a) // 2 + 2, len(a) - 1)
    a[pos:pos] = [1, c - 1, 1]
    assert max(a) == c - 1 and a.count(c - 1) == 1

else:
    raise ValueError(f"modo desconocido: {MODO}")

assert len(a) == N
assert all(1 <= x <= MAX_GROSOR for x in a)
assert 1 <= c <= MAX_C

m = minimo(a, c)
if MODO == "imposible":
    assert m == INF
    k = N
else:
    assert m < INF, "el caso no tiene solución"
    k = m if RESP == "si" else m - 1
    assert 1 <= k <= N, "no se puede lograr la respuesta pedida"

print(N, k, c)
print(*a)
