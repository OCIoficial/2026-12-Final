// Idea correcta, pero sin arreglo de posiciones: busca x + 1 recorriendo la
// fila hacia la derecha desde la posición de x (y si no lo encuentra, desde el
// principio). Es O(N) para rotaciones, pero O(N^2) en el peor caso.
// @ocimatic::expected [st1=OK, st2=OK, st3=OK, st4=TLE]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> p(n);
  for (int &x : p) cin >> x;

  int actual_pos = 0;
  while (p[actual_pos] != 1) actual_pos++;

  int mejor = 1, actual = 1;
  for (int x = 2; x <= n; x++) {
    int j = actual_pos + 1;
    while (j < n && p[j] != x) j++;
    if (j < n) {
      actual++;
    } else {
      j = 0;
      while (p[j] != x) j++;
      actual = 1;
    }
    actual_pos = j;
    mejor = max(mejor, actual);
  }

  cout << n - mejor << '\n';
  return 0;
}
