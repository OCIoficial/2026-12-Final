// Ignorando las casillas vacías, dos músicos se miran si y solo si son
// consecutivos en su fila con `>` seguido de `<`, o consecutivos en su columna
// (de arriba hacia abajo) con `v` seguido de `^`. Basta recorrer cada fila y
// cada columna recordando el último músico visto. O(R * C).
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int r, c;
  cin >> r >> c;
  vector<string> g(r);
  for (string &fila : g) cin >> fila;

  int pares = 0;

  // Filas: un `>` seguido (saltando vacías) de un `<`.
  for (int i = 0; i < r; i++) {
    char ultimo = '.';
    for (int j = 0; j < c; j++) {
      if (g[i][j] == '.') continue;
      if (ultimo == '>' && g[i][j] == '<') pares++;
      ultimo = g[i][j];
    }
  }

  // Columnas: un `v` seguido (saltando vacías) de un `^`.
  for (int j = 0; j < c; j++) {
    char ultimo = '.';
    for (int i = 0; i < r; i++) {
      if (g[i][j] == '.') continue;
      if (ultimo == 'v' && g[i][j] == '^') pares++;
      ultimo = g[i][j];
    }
  }

  cout << pares << '\n';
  return 0;
}
