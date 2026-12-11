// No reinicia el último músico visto al pasar a la siguiente fila (o columna),
// así que el final de una fila queda conectado con el inicio de la siguiente.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int r, c;
  cin >> r >> c;
  vector<string> g(r);
  for (string &fila : g) cin >> fila;

  int pares = 0;
  char ultimo = '.';
  for (int i = 0; i < r; i++) {
    for (int j = 0; j < c; j++) {
      if (g[i][j] == '.') continue;
      if (ultimo == '>' && g[i][j] == '<') pares++;
      ultimo = g[i][j];
    }
  }
  ultimo = '.';
  for (int j = 0; j < c; j++) {
    for (int i = 0; i < r; i++) {
      if (g[i][j] == '.') continue;
      if (ultimo == 'v' && g[i][j] == '^') pares++;
      ultimo = g[i][j];
    }
  }

  cout << pares << '\n';
  return 0;
}
