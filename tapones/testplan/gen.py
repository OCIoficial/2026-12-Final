# Generador de casos para Tapones (tapones).
#
# Uso: gen.py N K MODO [ARGS...]
#   N: duración de la noche (1..200000)
#   K: duración de la cancelación (1..N)
#   Varios modos reciben un RELLENO que indica cómo llenar la parte de la
#   cadena que el modo no fija:
#     pX   Cada minuto es '1' con probabilidad X/100.
#     uX   Exactamente X caracteres '1' en posiciones al azar.
#   MODO:
#     azar RELLENO       Toda la cadena se llena según RELLENO.
#     bloques A B        Alterna bloques de '0' con largo al azar en [1, A] y
#                        bloques de '1' con largo al azar en [1, B].
#     puente G RELLENO   Dos bloques largos de '0' separados por un tramo de
#                        largo G que empieza y termina en '1' (con '0' y '1' al
#                        azar en el medio). Si G <= K, la cancelación debe
#                        cubrir el tramo para unir ambos bloques. El resto de
#                        la cadena (fuera de los bloques, que quedan rodeados
#                        por '1') se llena según RELLENO.
#     final G P          La cadena termina con G caracteres '1' (G <= K) y antes
#                        tiene un bloque de '0' que llega hasta casi el comienzo:
#                        solo quedan P < G caracteres al azar al inicio. Así, la
#                        única forma óptima es que la cancelación termine
#                        justo en el minuto N.
#     inicio G P         Igual que `final`, pero reflejado: lo único óptimo es
#                        activar la cancelación en el minuto 1.
#     racha G A          A caracteres '0', luego un bloque de G caracteres '1' y
#                        luego puros '0' hasta el final. Con G > K y A distinto
#                        del largo final, la cancelación debe tapar el comienzo
#                        o el final del bloque de '1' según qué lado sea más
#                        largo. Con A = 0 (o A = N-G) y K = G, todas las
#                        ventanas que parten en un '1' se extienden sobre el
#                        mismo bloque largo de '0'.

import random
import sys

random.seed(sys.argv[1])

N = int(sys.argv[2])
K = int(sys.argv[3])
MODO = sys.argv[4]

assert 1 <= K <= N <= 200_000


def relleno(largo, spec):
    if largo <= 0:
        return ""
    tipo, x = spec[0], int(spec[1:])
    if tipo == "p":
        return "".join("1" if random.randrange(100) < x else "0" for _ in range(largo))
    if tipo == "u":
        x = min(x, largo)
        unos = set(random.sample(range(largo), x))
        return "".join("1" if i in unos else "0" for i in range(largo))
    raise ValueError(f"relleno desconocido: {spec}")


def tramo(g):
    # Tramo de largo g que empieza y termina en '1'.
    if g == 1:
        return "1"
    medio = "".join(random.choice("01") for _ in range(g - 2))
    return "1" + medio + "1"


if MODO == "azar":
    s = relleno(N, sys.argv[5])

elif MODO == "bloques":
    a = int(sys.argv[5])
    b = int(sys.argv[6])
    partes = []
    largo = 0
    toca_cero = random.choice([True, False])
    while largo < N:
        if toca_cero:
            bloque = "0" * random.randint(1, a)
        else:
            bloque = "1" * random.randint(1, b)
        partes.append(bloque)
        largo += len(bloque)
        toca_cero = not toca_cero
    s = "".join(partes)[:N]

elif MODO == "puente":
    g = int(sys.argv[5])
    spec = sys.argv[6]
    assert g + 2 <= N
    # Los dos bloques de ceros ocupan entre la mitad y casi toda la cadena.
    ceros = random.randint(max(2, (N - g) // 2), N - g)
    z1 = random.randint(1, ceros - 1)
    z2 = ceros - z1
    centro = "0" * z1 + tramo(g) + "0" * z2
    resto = N - len(centro)
    izq = random.randint(0, resto)
    der = resto - izq
    # Los bordes del centro quedan rodeados por '1' para fijar su largo, y lo
    # que queda afuera se rellena de una sola vez (para respetar uX).
    largo_pre = max(0, izq - 1)
    afuera = relleno(largo_pre + max(0, der - 1), spec)
    pre = afuera[:largo_pre] + "1" if izq > 0 else ""
    suf = "1" + afuera[largo_pre:] if der > 0 else ""
    s = pre + centro + suf

elif MODO in ("inicio", "final"):
    g = int(sys.argv[5])
    p = int(sys.argv[6])
    assert 1 <= g <= K and 0 <= p < g and p + g < N
    s = "".join(random.choice("01") for _ in range(p)) + "0" * (N - p - g) + "1" * g
    if MODO == "inicio":
        s = s[::-1]

elif MODO == "racha":
    g = int(sys.argv[5])
    a = int(sys.argv[6])
    assert 1 <= g and 0 <= a and a + g <= N
    s = "0" * a + "1" * g + "0" * (N - a - g)

else:
    raise ValueError(f"modo desconocido: {MODO}")

assert len(s) == N and set(s) <= {"0", "1"}
print(N, K)
print(s)
