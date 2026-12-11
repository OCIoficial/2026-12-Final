// Solo considera dejar fijas 1, 2, ..., L (moviendo el resto al final) o
// L, L + 1, ..., N (moviendo el resto al principio) y toma la mejor opción.
// Olvida las corridas que están al medio de los valores.
// @ocimatic::expected [st1=OK, st2=OK, st3=WA, st4=WA]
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

  int prefijo = 1;
  while (prefijo < n && pos[prefijo] < pos[prefijo + 1]) prefijo++;
  int inicio = n;
  while (inicio > 1 && pos[inicio - 1] < pos[inicio]) inicio--;
  int sufijo = n - inicio + 1;

  cout << min(n - prefijo, n - sufijo) << '\n';
  return 0;
}
