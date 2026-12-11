// Solo prueba que la cancelación termine en el último '1' de cada bloque de
// unos (o que empiece en el minuto 1 si no cabe), usando L y R. Falla cuando
// conviene tapar el comienzo de un bloque de unos más largo que K.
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
    if (s[j - 1] == '1' && (j == n || s[j] == '0')) {
      int i = max(1, j - k + 1);
      mejor = max(mejor, L[i - 1] + k + R[i + k]);
    }
  }

  cout << mejor << '\n';
  return 0;
}
