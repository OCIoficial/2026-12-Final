// Error de borde: solo prueba activar la cancelación en i < N-K+1, olvidando
// la opción en que la cancelación termina justo en el minuto N.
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

  int mejor = 0;
  for (int i = 1; i + k <= n; i++) {
    mejor = max(mejor, L[i - 1] + k + R[i + k]);
  }

  cout << mejor << '\n';
  return 0;
}
