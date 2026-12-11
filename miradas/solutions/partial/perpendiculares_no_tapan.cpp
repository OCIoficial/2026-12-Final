// Supone que los músicos que miran en la dirección perpendicular no tapan la
// vista: al recorrer una fila ignora los `^` y `v`, y al recorrer una columna
// ignora los `<` y `>`, como si fueran casillas vacías.
// @ocimatic::expected [st1=WA, st2=OK, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int r, c;
  cin >> r >> c;
  vector<string> g(r);
  for (string &fila : g) cin >> fila;

  int pares = 0;
  for (int i = 0; i < r; i++) {
    char ultimo = '.';
    for (int j = 0; j < c; j++) {
      if (g[i][j] != '<' && g[i][j] != '>') continue;
      if (ultimo == '>' && g[i][j] == '<') pares++;
      ultimo = g[i][j];
    }
  }
  for (int j = 0; j < c; j++) {
    char ultimo = '.';
    for (int i = 0; i < r; i++) {
      if (g[i][j] != '^' && g[i][j] != 'v') continue;
      if (ultimo == 'v' && g[i][j] == '^') pares++;
      ultimo = g[i][j];
    }
  }

  cout << pares << '\n';
  return 0;
}
