// Recorre la fila de izquierda a derecha calculando largo[v], el largo de la
// mayor secuencia v - k, ..., v - 1, v que aparece en orden y termina en v:
// largo[v] = largo[v - 1] + 1 si v - 1 ya apareció, o 1 si no. La respuesta
// es N menos el máximo de largo[v].
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> largo(n + 1, 0);
  int mejor = 0;
  for (int i = 0; i < n; i++) {
    int v;
    cin >> v;
    largo[v] = largo[v - 1] + 1;
    mejor = max(mejor, largo[v]);
  }

  cout << n - mejor << '\n';
  return 0;
}
