#include "testlib.h"
#include <algorithm>
#include <string>

int main(int argc, char *argv[]) {
  auto subtask = std::string(argv[1]);

  registerValidation();

  int n = inf.readInt(1, 200'000, "N");
  inf.readSpace();
  inf.readInt(1, n, "K");
  inf.readEoln();

  std::string s = inf.readToken();
  inf.readEoln();
  inf.readEof();

  ensuref((int)s.size() == n, "La cadena S debe tener exactamente N caracteres");
  for (char c : s) {
    ensuref(c == '0' || c == '1', "La cadena S solo puede contener los caracteres 0 y 1");
  }

  if (subtask == "st1") {
    ensuref(n <= 1'000, "En la subtarea 1 debe cumplirse N <= 1000");
  } else if (subtask == "st2") {
    int unos = std::count(s.begin(), s.end(), '1');
    ensuref(unos <= 10, "En la subtarea 2 la cadena S debe tener a lo más 10 caracteres 1");
  }
}
