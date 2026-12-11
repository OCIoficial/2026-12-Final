// Supone que corchetes consecutivos no necesitan compartir una hoja: el
// siguiente corchete parte en la hoja que viene después de la última del
// anterior (divide las hojas en grupos disjuntos). Mismo esquema O(N log N)
// de la solución, pero con esa transición.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

const int64_t INF = INT64_MAX / 4;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  int64_t k, c;
  cin >> n >> k >> c;
  vector<int64_t> a(n + 1), p(n + 1, 0);
  for (int i = 1; i <= n; i++) {
    cin >> a[i];
    p[i] = p[i - 1] + a[i];
  }

  auto hasta = [&](int64_t v) {
    return int(upper_bound(p.begin(), p.end(), v) - p.begin()) - 1;
  };

  vector<int> nxt(n + 1);
  for (int s = 1; s <= n; s++) nxt[s] = hasta(p[s - 1] + c);

  // G[s]: grupos para cubrir s..N partiendo en s (G[N + 1] = 0).
  vector<int64_t> G(n + 2, INF);
  G[n + 1] = 0;
  for (int s = n; s >= 1; s--)
    if (nxt[s] >= s && G[nxt[s] + 1] < INF) G[s] = G[nxt[s] + 1] + 1;

  int64_t mejor = min(G[1], G[2]);

  vector<int> inicios = {1};
  while (nxt[inicios.back()] >= inicios.back() && nxt[inicios.back()] < n)
    inicios.push_back(nxt[inicios.back()] + 1);

  int i = 0;
  for (int j = 2; j <= n; j++) {
    // Primer grupo que contiene a j.
    while (i < (int)inicios.size() && nxt[inicios[i]] < j) i++;
    if (i == (int)inicios.size()) break;
    int s = inicios[i];
    int64_t res;
    if (s == j) {
      res = G[j + 1] < INF ? i + G[j + 1] : INF;
    } else {
      int r = j - 1;
      if (j < n) {
        int r1 = hasta(p[s - 1] + c + a[j]);
        if (r1 >= j + 1) r = r1;
      }
      int sig = (r == j - 1 ? j + 1 : r + 1);
      res = G[sig] < INF ? i + 1 + G[sig] : INF;
    }
    mejor = min(mejor, res);
  }

  cout << (mejor <= k ? "SI" : "NO") << '\n';
  return 0;
}
