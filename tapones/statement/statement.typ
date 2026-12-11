#import "oci.typ": *

#show: problem.with(
  title: "Tapones",
)

#problemDescription[
  Después del concierto de la Orquesta de Comida Instrumental (OCI), Emilia
  sigue compartiendo habitación con su hermano Javier, que no ha dejado de
  roncar.

  Desde la última vez, Emilia afinó sus predicciones y ahora sabe minuto a
  minuto cuándo roncará Javier. Esta noche dura $N$ minutos y Emilia la
  describe con una cadena $S$ de largo $N$, donde el carácter $S_i$ es `1` si
  Javier ronca durante el minuto $i$ y `0` si no.

  Para su cumpleaños, Javier (arrepentido) le regaló unos tapones con
  cancelación de ruido. El problema es que la batería es mala, así que la
  cancelación solo alcanza a funcionar durante $K$ minutos consecutivos y
  después se apaga para siempre. Emilia se pone los tapones antes de acostarse
  y, como sabe de antemano en qué minutos va a roncar Javier, los programa para
  que la cancelación se active al comienzo del minuto que más le convenga.

  Emilia puede quedarse dormida al comienzo de cualquier minuto en que no
  escuche ronquidos. Una vez dormida, se despierta en cuanto escucha a Javier
  roncar y ya no puede volver a dormirse. Mientras la cancelación está activa
  no escucha nada, así que sigue durmiendo aunque Javier ronque.

  Si Emilia elige bien cuándo activar la cancelación y cuándo dormirse,
  ¿cuántos minutos puede dormir como máximo?
]

#inputDescription[
  La primera línea contiene dos enteros $N$ y $K$
  ($1 <= K <= N <= 2 dot.op 10^5$), que corresponden a la duración de la noche
  en minutos y a la cantidad de minutos que dura la cancelación de ruido.

  La segunda línea contiene una cadena $S$ de exactamente $N$ caracteres, cada
  uno `0` o `1`.
]

#outputDescription[
  Imprime la mayor cantidad de minutos que Emilia puede dormir.
]

#scoreDescription[
  #subtask(30)[
    $N <= 10^3$.
  ]

  #subtask(30)[
    Javier ronca a lo más $10$ minutos en toda la noche, es decir, $S$ tiene a
    lo más $10$ caracteres `1`.
  ]

  #subtask(40)[
    Sin restricciones adicionales.
  ]
]

#sampleDescription[
  #sampleIO("sample-1")

  Sin la cancelación, lo mejor que puede hacer Emilia es dormir desde el minuto
  $4$ hasta el minuto $7$. Si programa la cancelación para que se active al
  comienzo del minuto $8$, no escucha los ronquidos de los minutos $8$ y $9$, y
  puede dormir desde el minuto $4$ hasta el $10$, es decir, $7$ minutos.

  #sampleIO("sample-2")

  Javier ronca toda la noche, así que Emilia solo puede dormir mientras la
  cancelación está activa.
]
