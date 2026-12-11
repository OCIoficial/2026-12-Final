// Solo prueba activar la cancelación en el primer '1' de cada bloque de unos
// (o en N-K+1 si no cabe), usando L y R. Falla cuando conviene tapar el final
// de un bloque de unos más largo que K.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  vector<int> L(n + 2, 0), R(n + 2, 0);
  for (int j = 1; j <= n; j++) {
    L[j] = (s[j - 1] == '0') ? L[j - 1] + 1 : 0;
  }
  for (int j = n; j >= 1; j--) {
    R[j] = (s[j - 1] == '0') ? R[j + 1] + 1 : 0;
  }

  // Si Javier nunca ronca, Emilia duerme toda la noche.
  int mejor = (count(s.begin(), s.end(), '1') == 0) ? n : 0;
  for (int j = 1; j <= n; j++) {
    if (s[j - 1] == '1' && (j == 1 || s[j - 2] == '0')) {
      int i = min(j, n - k + 1);
      mejor = max(mejor, L[i - 1] + k + R[i + k]);
    }
  }

  cout << mejor << '\n';
  return 0;
}
