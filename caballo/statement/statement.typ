#import "oci.typ": *

#show: problem.with(
  title: "Caballo",
)

#problemDescription[
  Un caballo entra a un almacén de barrio. La señora del almacén le pregunta:
  "¿Por qué esa cara tan larga?".

  El caballo le cuenta que mañana compite en la Olimpiada de Caballos
  Informáticos (OCI) y que hay un problema que no le sale. Tiene $N$ herraduras
  en una fila, numeradas del $1$ al $N$ en algún orden, y debe dejarlas
  ordenadas de menor a mayor. El problema es que no tiene manos: solo puede
  tomar una herradura con el hocico y ponerla al principio o al final de la
  fila. Las demás herraduras conservan su orden relativo.

  La señora del almacén conoce _merge sort_, _quick sort_ y hasta _bogo sort_,
  pero nunca había oído hablar del _hocico sort_. Ayúdala a calcular la mínima
  cantidad de movimientos que necesita el caballo para ordenar las herraduras.
]

#inputDescription[
  La primera línea contiene un entero $N$ ($1 <= N <= 2 dot.op 10^5$), la
  cantidad de herraduras.

  La segunda línea contiene $N$ enteros $P_1, P_2, dots, P_N$: los números de
  las herraduras de izquierda a derecha. Se garantiza que cada número entre $1$
  y $N$ aparece exactamente una vez.
]

#outputDescription[
  Imprime la mínima cantidad de movimientos necesarios para que las herraduras
  queden ordenadas de menor a mayor.
]

#scoreDescription[
  #subtask(15)[
    $N <= 3$.
  ]

  #subtask(25)[
    La fila es una rotación de la fila ordenada, es decir, existe un $k$ tal
    que la fila es $k + 1, k + 2, dots, N, 1, 2, dots, k$.
  ]

  #subtask(30)[
    $N <= 10^3$.
  ]

  #subtask(30)[
    Sin restricciones adicionales.
  ]
]

#sampleDescription[
  #sampleIO("sample-1")

  El caballo puede mover la herradura $4$ al final, obteniendo
  $1, 2, 5, 3, 4$, y luego la herradura $5$ al final, obteniendo
  $1, 2, 3, 4, 5$. No es posible ordenarlas con un solo movimiento.

  #sampleIO("sample-2")

  El caballo puede mover la herradura $3$ al final y luego la herradura $1$ al
  principio.
]
