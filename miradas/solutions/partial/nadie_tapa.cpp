// Ignora que los músicos tapan la vista: cada `>` cuenta un par si hay algún `<`
// a su derecha, y cada `v` si hay algún `^` debajo, sin importar los músicos
// entre medio ni revisar que se miren mutuamente.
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
  for (int i = 0; i < r; i++) {
    for (int j = 0; j < c; j++) {
      if (g[i][j] == '>') {
        int y = j + 1;
        while (y < c && g[i][y] != '<') y++;
        if (y < c) pares++;
      }
      if (g[i][j] == 'v') {
        int x = i + 1;
        while (x < r && g[x][j] != '^') x++;
        if (x < r) pares++;
      }
    }
  }

  cout << pares << '\n';
  return 0;
}
