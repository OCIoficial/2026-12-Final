// Dos punteros sobre las posiciones de los '1' (con centinelas en 0 y N+1).
// Si el primer ronquido cubierto es p_j, la cancelación cubre a lo más hasta
// el último p_q con p_q - p_j + 1 <= K, y Emilia duerme entre p_{j-1} y
// p_{q+1} sin incluirlos. Si no hay ronquidos, duerme toda la noche.
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  vector<int> p = {0};
  for (int i = 1; i <= n; i++) {
    if (s[i - 1] == '1') p.push_back(i);
  }
  int m = (int)p.size() - 1;
  p.push_back(n + 1);

  if (m == 0) {
    cout << n << '\n';
    return 0;
  }

  int mejor = 0;
  int q = 1;
  for (int j = 1; j <= m; j++) {
    q = max(q, j);
    while (q + 1 <= m && p[q + 1] - p[j] + 1 <= k) q++;
    mejor = max(mejor, p[q + 1] - p[j - 1] - 1);
  }

  cout << mejor << '\n';
  return 0;
}
