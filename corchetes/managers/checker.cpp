// Checker para respuestas SI/NO de corchetes.
//
// El enunciado pide imprimir `SI` o `NO`. Igual que en las tareas de la
// Regional (poleras y zolda), se acepta tanto `SI` como `YES` como respuesta
// positiva, y `NO` como respuesta negativa. La comparación distingue
// mayúsculas y minúsculas.
//
// Los mensajes son fijos y nunca incluyen la salida del participante: CMS
// decodifica stderr como UTF-8, y una salida en otra codificación (por ejemplo
// `SÍ` en Latin-1) producía un error del juez en vez de respuesta incorrecta.
#include <fstream>
#include <iostream>
#include <string>

using namespace std;

int fail(const string &msg) {
  cout << "0.0\n";
  cerr << msg << '\n';
  return 0;
}

int ok() {
  cout << "1.0\n";
  return 0;
}

// 1 si es positiva, 0 si es negativa, -1 si no es válida.
int parse(const string &s) {
  if (s == "SI" || s == "YES") return 1;
  if (s == "NO") return 0;
  return -1;
}

int main(int argc, char *argv[]) {
  if (argc < 4) {
    cerr << "Uso: checker <in> <expected> <out>\n";
    return 1;
  }

  ifstream expf(argv[2]);
  ifstream outf(argv[3]);

  string expected_tok;
  expf >> expected_tok;
  int expected = parse(expected_tok);
  if (expected == -1) {
    cerr << "Salida esperada invalida\n";
    return 1;
  }

  string user_tok;
  if (!(outf >> user_tok)) {
    return fail("Salida vacia");
  }

  string extra;
  if (outf >> extra) {
    return fail("Salida contiene tokens adicionales");
  }

  int user = parse(user_tok);
  if (user == -1) {
    return fail("Respuesta invalida");
  }

  if (user != expected) {
    return fail("Respuesta incorrecta");
  }

  return ok();
}
