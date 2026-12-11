#import "oci.typ": *

#show: problem.with(
  title: "Corchetes",
)

#problemDescription[
  Amanda trabaja en la Oficina de Corchetes Industriales (OCI), famosa porque
  sus corchetes pueden corchetear cualquier cosa... o eso creían. Hoy llegó una
  demostración en Lean del teorema de Pitágoras escrita por IA, con tantas
  hojas que ni los corchetes de la OCI pueden atravesarla de una sola vez.

  El documento tiene $N$ hojas numeradas del $1$ al $N$ en orden. Como era tan
  largo, al imprimirlo no había suficiente papel de un solo tipo y tuvieron que
  mezclar distintos tipos de hojas con distinto grosor: la hoja $i$ tiene grosor
  $A_i$. Para corchetearlo, Amanda dispone de $K$ corchetes idénticos, cada uno
  con capacidad $C$.

  Un corchete puede sujetar un grupo de hojas consecutivas, desde la hoja $l$
  hasta la $r$ ($l <= r$), siempre que la suma de sus grosores no supere $C$:
  $ A_l + A_(l+1) + dots + A_r <= C $

  Para que el documento quede unido en una sola pieza, los corchetes deben
  formar una cadena que cubra todas las hojas: el primero debe incluir la
  primera hoja, el último debe incluir la última y, si se usa más de un
  corchete, cada par de corchetes consecutivos debe compartir al menos una
  hoja. Por ejemplo, si un corchete sujeta las hojas $1, 2, 3$, el siguiente
  puede sujetar las hojas $3, 4, 5$, ya que ambos comparten la hoja $3$.

  A Amanda solo le importa poder corchetear las hojas. Como nadie lee ni
  entiende estas demostraciones en Lean, está dispuesta a sacar a lo más una
  hoja (o dejarlas todas) con tal de lograr corchetear el documento. Las hojas
  que quedan conservan su orden relativo.

  Ayuda a Amanda a determinar si puede sujetar todas las hojas restantes usando
  a lo más $K$ corchetes.
]

#inputDescription[
  La primera línea contiene tres enteros $N$, $K$ y $C$
  ($2 <= N <= 2 dot.op 10^5$, $1 <= K <= N$, $1 <= C <= 10^15$): la cantidad de
  hojas, la cantidad de corchetes disponibles y la capacidad de cada corchete,
  respectivamente.

  La segunda línea contiene $N$ enteros $A_1, A_2, dots, A_N$ ($1 <= A_i <= 10^9$),
  donde $A_i$ es el grosor de la hoja $i$.
]

#outputDescription[
  Imprime `SI` si es posible sujetar todas las hojas restantes usando a lo más
  $K$ corchetes. En caso contrario, imprime `NO`.
]

#block(breakable: false)[
  #scoreDescription[
    #subtask(20)[
      $N <= 100$.
    ]
    #subtask(30)[
      $N <= 5 dot.op 10^3$.
    ]
    #subtask(50)[
      Sin restricciones adicionales.
    ]
  ]
]

#let hoja(val, idx, deleted: false) = {
  let fill_col = if deleted { luma(242) } else { luma(228) }
  let stroke_style = if deleted { (paint: luma(140), thickness: 0.8pt, dash: "dashed") } else { 0.8pt + luma(60) }
  let txt_col = if deleted { luma(130) } else { black }
  stack(
    dir: ttb,
    spacing: 3pt,
    box(
      width: 24pt,
      height: 22pt,
      fill: fill_col,
      stroke: stroke_style,
      radius: 2pt,
      align(center + horizon, text(size: 10pt, weight: "bold", fill: txt_col)[#val]),
    ),
    align(center, text(size: 7.5pt, fill: luma(90))[hoja #idx]),
  )
}

#let corchete_bracket(x_start, x_end, y_pos, col: rgb("#1f5a96"), below: false) = {
  let w = x_end - x_start
  let tick = 5pt
  if below {
    place(top + left, dx: x_start, dy: y_pos - tick, line(angle: 90deg, length: tick, stroke: 1.3pt + col))
    place(top + left, dx: x_end, dy: y_pos - tick, line(angle: 90deg, length: tick, stroke: 1.3pt + col))
    place(top + left, dx: x_start, dy: y_pos, line(length: w, stroke: 1.3pt + col))
  } else {
    place(top + left, dx: x_start, dy: y_pos, line(length: w, stroke: 1.3pt + col))
    place(top + left, dx: x_start, dy: y_pos, line(angle: 90deg, length: tick, stroke: 1.3pt + col))
    place(top + left, dx: x_end, dy: y_pos, line(angle: 90deg, length: tick, stroke: 1.3pt + col))
  }
}

#sampleDescription[
  #sampleIO("sample-1")

  Sin eliminar hojas hacen falta $4$ corchetes ($[1, 2]$, $[2, 3]$, $[3, 4]$ y
  $[4, 5]$), pero Amanda solo tiene $K = 2$. Si saca la hoja $3$ de grosor $5$,
  las cuatro hojas restantes suman $1 + 1 + 1 + 1 = 4 <= 6$, así que basta un
  solo corchete y la respuesta es `SI`.

  #align(center)[
    #grid(
      columns: (auto, auto),
      column-gutter: 2.2em,
      align: top + center,
      {
        let step = 30pt
        let box_w = 24pt
        let base_y = 22pt
        stack(
          dir: ttb,
          spacing: 5pt,
          box(width: 4 * step + box_w, height: base_y + 34pt, {
            corchete_bracket(4pt, step + box_w - 8pt, 3pt)
            corchete_bracket(step + 8pt, 2 * step + box_w - 8pt, 12pt)
            corchete_bracket(2 * step + 8pt, 3 * step + box_w - 8pt, 3pt)
            corchete_bracket(3 * step + 8pt, 4 * step + box_w - 4pt, 12pt)
            let vals = (1, 1, 5, 1, 1)
            for i in range(5) {
              place(top + left, dx: i * step, dy: base_y, hoja(vals.at(i), i + 1))
            }
          }),
          text(size: 8.5pt, style: "italic")[Sin eliminar hojas: $4$ corchetes.],
        )
      },
      {
        let step = 30pt
        let box_w = 24pt
        let base_y = 22pt
        stack(
          dir: ttb,
          spacing: 5pt,
          box(width: 3 * step + box_w, height: base_y + 34pt, {
            corchete_bracket(4pt, 3 * step + box_w - 4pt, 8pt, col: rgb("#1e7e34"))
            let vals = (1, 1, 1, 1)
            let idxs = (1, 2, 4, 5)
            for i in range(4) {
              place(top + left, dx: i * step, dy: base_y, hoja(vals.at(i), idxs.at(i)))
            }
          }),
          text(size: 8.5pt, style: "italic")[Eliminando la hoja $3$: $1$ corchete.],
        )
      },
    )
  ]

  #sampleIO("sample-2")

  Sin eliminar hojas hacen falta $4$ corchetes. Si Amanda saca la hoja $3$ (de
  grosor $2$), quedan los grosores $2, 3, 3, 2$: las dos hojas del medio suman
  $3 + 3 = 6 > 5$, así que ningún corchete puede sujetarlas juntas y es
  imposible formar la cadena. Si saca cualquier otra hoja, cada corchete alcanza
  a lo más $2$ hojas consecutivas y se necesitan al menos $3$ corchetes. Como
  solo hay $K = 2$, la respuesta es `NO`.
]
