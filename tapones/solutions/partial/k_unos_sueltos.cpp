// Supone que la cancelación tapa K ronquidos cualesquiera (no necesariamente
// en minutos consecutivos) y busca con dos punteros el tramo más largo con a
// lo más K caracteres '1'.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  int mejor = 0, unos = 0, izq = 0;
  for (int der = 0; der < n; der++) {
    if (s[der] == '1') unos++;
    while (unos > k) {
      if (s[izq] == '1') unos--;
      izq++;
    }
    mejor = max(mejor, der - izq + 1);
  }

  cout << mejor << '\n';
  return 0;
}
