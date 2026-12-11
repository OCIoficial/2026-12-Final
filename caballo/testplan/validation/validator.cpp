#include "testlib.h"
#include <string>
#include <vector>

int main(int argc, char *argv[]) {
  auto subtask = std::string(argv[1]);

  registerValidation();

  int n = inf.readInt(1, 200'000, "N");
  inf.readEoln();

  std::vector<int> p = inf.readInts(n, 1, n, "P");
  inf.readEoln();
  inf.readEof();

  std::vector<bool> visto(n + 1, false);
  for (int i = 0; i < n; i++) {
    ensuref(!visto[p[i]], "El número %d aparece más de una vez", p[i]);
    visto[p[i]] = true;
  }

  if (subtask == "st1") {
    ensuref(n <= 3, "En la subtarea 1 debe cumplirse N <= 3");
  } else if (subtask == "st2") {
    // La fila debe ser k + 1, k + 2, ..., N, 1, 2, ..., k, con k = P_1 - 1.
    for (int i = 0; i < n; i++) {
      ensuref(p[i] == (p[0] - 1 + i) % n + 1,
              "En la subtarea 2 la fila debe ser una rotación de la fila ordenada");
    }
  } else if (subtask == "st3") {
    ensuref(n <= 1'000, "En la subtarea 3 debe cumplirse N <= 1000");
  }
}
