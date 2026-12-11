// Permite que la cancelación se active en cualquier minuto i <= N, aunque se
// salga de la noche, y cuenta igual L[i-1] + K + R[i+K] (sumando minutos que
// no existen).
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  // R tiene espacio extra para no salirse del arreglo cuando i + K > N + 1.
  vector<int> L(n + 2, 0), R(n + k + 2, 0);
  for (int j = 1; j <= n; j++) {
    L[j] = (s[j - 1] == '0') ? L[j - 1] + 1 : 0;
  }
  for (int j = n; j >= 1; j--) {
    R[j] = (s[j - 1] == '0') ? R[j + 1] + 1 : 0;
  }

  int mejor = 0;
  for (int i = 1; i <= n; i++) {
    mejor = max(mejor, L[i - 1] + k + R[i + k]);
  }

  cout << mejor << '\n';
  return 0;
}
