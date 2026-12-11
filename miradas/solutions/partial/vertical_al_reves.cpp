// Confunde la orientación vertical: en cada columna cuenta un `^` seguido (hacia
// abajo) de un `v`, en vez de un `v` seguido de un `^`.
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
  for (int j = 0; j < c; j++) {
    char ultimo = '.';
    for (int i = 0; i < r; i++) {
      if (g[i][j] == '.') continue;
      if (ultimo == '^' && g[i][j] == 'v') pares++;
      ultimo = g[i][j];
    }
  }

  cout << pares << '\n';
  return 0;
}
