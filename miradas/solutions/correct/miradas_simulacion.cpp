// Simulación directa: para cada músico, avanza en la dirección en que mira hasta
// encontrar al primer músico (o salir del escenario) y revisa si ese músico lo
// ve de vuelta. Cada par se encuentra desde ambos lados, así que se divide por 2.
#include <bits/stdc++.h>
using namespace std;

int r, c;
vector<string> g;

// Retorna la posición del primer músico que ve (i, j), o (-1, -1) si no ve a nadie.
pair<int, int> primero_que_ve(int i, int j) {
  int di = 0, dj = 0;
  if (g[i][j] == '^') di = -1;
  if (g[i][j] == 'v') di = 1;
  if (g[i][j] == '<') dj = -1;
  if (g[i][j] == '>') dj = 1;
  int x = i + di, y = j + dj;
  while (0 <= x && x < r && 0 <= y && y < c) {
    if (g[x][y] != '.') return {x, y};
    x += di;
    y += dj;
  }
  return {-1, -1};
}

int main() {
  cin.tie(0)->sync_with_stdio(0);

  cin >> r >> c;
  g.resize(r);
  for (string &fila : g) cin >> fila;

  int miradas = 0;
  for (int i = 0; i < r; i++) {
    for (int j = 0; j < c; j++) {
      if (g[i][j] == '.') continue;
      auto [x, y] = primero_que_ve(i, j);
      if (x == -1) continue;
      if (primero_que_ve(x, y) == make_pair(i, j)) miradas++;
    }
  }

  cout << miradas / 2 << '\n';
  return 0;
}
