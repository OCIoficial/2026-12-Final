// Solo cuenta los pares que se miran dentro de una misma fila (`>` seguido de
// `<`) y se olvida de los pares en una misma columna.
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
      if (g[i][j] == '.') continue;
      if (ultimo == '>' && g[i][j] == '<') pares++;
      ultimo = g[i][j];
    }
  }

  cout << pares << '\n';
  return 0;
}
