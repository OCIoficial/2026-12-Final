// Supone que los músicos que miran en la misma dirección no tapan la vista: cada
// `>` salta las casillas vacías y los `>` y cuenta un par si encuentra un `<`
// (análogo para `v` y `^`), así que en `>><` cuenta dos pares en vez de uno.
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
        while (y < c && (g[i][y] == '.' || g[i][y] == '>')) y++;
        if (y < c && g[i][y] == '<') pares++;
      }
      if (g[i][j] == 'v') {
        int x = i + 1;
        while (x < r && (g[x][j] == '.' || g[x][j] == 'v')) x++;
        if (x < r && g[x][j] == '^') pares++;
      }
    }
  }

  cout << pares << '\n';
  return 0;
}
