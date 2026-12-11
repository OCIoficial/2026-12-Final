#include "testlib.h"
#include <string>

int main(int argc, char *argv[]) {
  auto subtask = std::string(argv[1]);

  registerValidation();

  int r = inf.readInt(1, 50, "R");
  inf.readSpace();
  int c = inf.readInt(1, 50, "C");
  inf.readEoln();

  for (int i = 0; i < r; i++) {
    std::string fila = inf.readToken();
    inf.readEoln();
    ensuref((int)fila.size() == c, "La fila %d debe tener exactamente C = %d caracteres (tiene %d)",
            i + 1, c, (int)fila.size());
    for (int j = 0; j < c; j++) {
      char ch = fila[j];
      ensuref(ch == '.' || ch == '^' || ch == 'v' || ch == '<' || ch == '>',
              "Carácter inválido '%c' en la fila %d, columna %d", ch, i + 1, j + 1);
      if (subtask == "st1") {
        ensuref(ch != '.', "En la subtarea 1 no puede haber casillas vacías (fila %d, columna %d)",
                i + 1, j + 1);
      } else if (subtask == "st2") {
        ensuref(ch != '^' && ch != 'v',
                "En la subtarea 2 todos los músicos deben mirar hacia la izquierda o la derecha "
                "(fila %d, columna %d)",
                i + 1, j + 1);
      }
    }
  }
  inf.readEof();
}
