// Supone que la fila es una rotación k + 1, ..., N, 1, ..., k. Obtiene k a
// partir de la posición del 1 y responde min(k, N - k) (mover el bloque más
// corto).
// @ocimatic::expected [st1=WA, st2=OK, st3=WA, st4=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  int k = 0;
  for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    if (x == 1) k = (n - i) % n;
  }

  cout << min(k, n - k) << '\n';
  return 0;
}
