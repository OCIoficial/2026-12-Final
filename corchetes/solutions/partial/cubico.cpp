// Para cada hoja que se saca (o ninguna) calcula con programación dinámica la
// mínima cantidad de corchetes de una cadena que cubra las hojas restantes:
// dp[r] = 1 + min(dp[l..r-1]), donde [l, r] es el corchete más largo que
// termina en r. Si cada corchete abarca a lo más L hojas, cuesta O(N * L) por
// cada hoja sacada, O(N^2 * L) en total (O(N^3) en el peor caso).
// @ocimatic::expected [st1=OK, st2=TLE, st3=TLE]
#include <bits/stdc++.h>
using namespace std;

const int64_t INF = INT64_MAX / 4;

int64_t minima_cadena(const vector<int64_t> &b, int64_t c) {
  int m = b.size();
  vector<int64_t> dp(m, INF);
  for (int r = 0; r < m; r++) {
    // l: menor inicio tal que b[l] + ... + b[r] <= c.
    int64_t suma = 0;
    int l = r + 1;
    while (l > 0 && suma + b[l - 1] <= c) {
      suma += b[l - 1];
      l--;
    }
    if (l == 0) {
      dp[r] = 1;
      continue;
    }
    // El corchete anterior debe terminar en alguna hoja de [l, r - 1].
    int64_t mejor = INF;
    for (int t = l; t < r; t++) mejor = min(mejor, dp[t]);
    if (mejor < INF) dp[r] = mejor + 1;
  }
  return dp[m - 1];
}

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  int64_t k, c;
  cin >> n >> k >> c;
  vector<int64_t> a(n);
  for (auto &x : a) cin >> x;

  int64_t mejor = minima_cadena(a, c);
  for (int j = 0; j < n; j++) {
    vector<int64_t> b;
    for (int i = 0; i < n; i++)
      if (i != j) b.push_back(a[i]);
    mejor = min(mejor, minima_cadena(b, c));
  }

  cout << (mejor <= k ? "SI" : "NO") << '\n';
  return 0;
}
