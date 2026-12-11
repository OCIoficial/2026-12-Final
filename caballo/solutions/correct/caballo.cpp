// Las herraduras que no se mueven deben ser un bloque de valores consecutivos
// v, v + 1, ..., w que ya aparecen en orden de izquierda a derecha. Con pos[x]
// la posición de x, la respuesta es N menos la corrida más larga de valores
// con pos[x] < pos[x + 1].
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> pos(n + 1);
  for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    pos[x] = i;
  }

  int mejor = 1, actual = 1;
  for (int x = 2; x <= n; x++) {
    if (pos[x - 1] < pos[x]) {
      actual++;
    } else {
      actual = 1;
    }
    mejor = max(mejor, actual);
  }

  cout << n - mejor << '\n';
  return 0;
}
