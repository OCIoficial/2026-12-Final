// Supone que Emilia activa la cancelación justo cuando se queda dormida (en un
// minuto sin ronquido), así que solo extiende el sueño hacia la derecha.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  vector<int> R(n + 2, 0);
  for (int j = n; j >= 1; j--) {
    R[j] = (s[j - 1] == '0') ? R[j + 1] + 1 : 0;
  }

  int mejor = 0;
  for (int a = 1; a <= n; a++) {
    if (s[a - 1] != '0') continue;
    int fin = a + k;  // primer minuto sin cancelación
    int duerme = (fin > n) ? n - a + 1 : k + R[fin];
    mejor = max(mejor, duerme);
  }

  cout << mejor << '\n';
  return 0;
}
