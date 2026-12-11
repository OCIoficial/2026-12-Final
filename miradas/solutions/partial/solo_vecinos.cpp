// Solo revisa músicos en casillas adyacentes (`><` en una fila o `v` sobre `^`
// en una columna), sin saltar las casillas vacías entre medio.
// @ocimatic::expected [st1=OK, st2=WA, st3=WA]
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
    for (int j = 0; j < c; j++) {
      if (j + 1 < c && g[i][j] == '>' && g[i][j + 1] == '<') pares++;
      if (i + 1 < r && g[i][j] == 'v' && g[i + 1][j] == '^') pares++;
    }
  }

  cout << pares << '\n';
  return 0;
}
