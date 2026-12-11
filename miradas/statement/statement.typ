#import "oci.typ": *

#show: problem.with(
  title: "Miradas",
)

#problemDescription[
  Emilia toca la flautanahoria en la Orquesta de Comida Instrumental (OCI), y
  esta noche tienen concierto. Su hermano Javier vino a verla, aunque Emilia
  sospecha que se va a quedar dormido antes de la primera nota.

  Antes de cada concierto, los músicos de la OCI juegan una ronda de "un, dos,
  tres, momia es" para calmar los nervios.
  Nadie quiere perder, porque el castigo es tocar el triángulo de pepino en el
  próximo concierto, así que todos se quedan completamente congelados, mirando
  fijo hacia donde estaban mirando.

  El escenario es una grilla de $R$ filas y $C$ columnas. En cada casilla hay
  a lo más un músico, y cada músico mira fijo hacia arriba, hacia abajo, hacia
  la izquierda o hacia la derecha.

  Como todos los músicos de la OCI usan unos sombreros de lechuga gigantes,
  cada músico ve únicamente al _primer_ músico que hay en la dirección en que
  mira: su sombrero le tapa todo lo que hay más allá. Si no hay ningún músico
  en esa dirección, no ve a nadie.

  Para ponerse de acuerdo en el tempo, dos músicos tienen que guiñarse un ojo,
  y eso solo pueden hacerlo si _se miran mutuamente_, es decir, si cada uno
  mira directamente al otro sin otros músicos entre medio.
  
  Mientras Javier, tal como ella sospechaba, ya ronca en la primera fila del
  público, Emilia afina su flautanahoria y se pregunta cuántos pares de
  músicos podrán guiñarse un ojo antes de que empiece el concierto.
]

#inputDescription[
  La primera línea contiene dos enteros $R$ y $C$ ($1 <= R, C <= 50$): la
  cantidad de filas y de columnas del escenario.

  Las siguientes $R$ líneas contienen $C$ caracteres cada una y describen el
  escenario, desde la fila de más arriba hasta la de más abajo. Cada carácter
  es uno de los siguientes:
  - `.`: una casilla vacía.
  - `^`: un músico que mira hacia arriba.
  - `v`: un músico que mira hacia abajo.
  - `<`: un músico que mira hacia la izquierda.
  - `>`: un músico que mira hacia la derecha.
]

#outputDescription[
  Imprime la cantidad de pares de músicos que se miran.
]

#scoreDescription[
  #subtask(20)[
    No hay casillas vacías.
  ]

  #subtask(30)[
    Todos los músicos miran hacia la izquierda o hacia la derecha.
  ]

  #subtask(50)[
    Sin restricciones adicionales.
  ]
]

#sampleDescription[
  #sampleIO("sample-1")

  En las explicaciones de los ejemplos, cada casilla se indica como
  (fila, columna). Las filas se numeran desde $1$ de arriba hacia abajo y las
  columnas desde $1$ de izquierda a derecha.

  En este ejemplo, los pares que se miran son: (1, 1) y (1, 4); (2, 2) y (2, 4);
  (3, 3) y (3, 4); y (2, 1) y (3, 1). En cambio, el músico en (3, 2) ve al
  músico en (3, 3), pero este mira hacia la derecha.

  #sampleIO("sample-2")

  El músico en (1, 1) ve al músico en (1, 2), pero este mira hacia abajo. El
  único par que se mira es el de (1, 2) y (2, 2).
]
