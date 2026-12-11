// Igual que la solución, pero solo prueba sacar la primera o la última hoja, o
// las hojas en los bordes de los corchetes de la cadena golosa: para cada
// corchete [s, e], las hojas s, e y e + 1. La hoja que conviene sacar puede
// estar en el interior de un corchete.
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

  // Mayor r tal que p[r] <= v.
  auto hasta = [&](int64_t v) {
    return int(upper_bound(p.begin(), p.end(), v) - p.begin()) - 1;
  };

  // nxt[s]: hoja más lejana que alcanza un corchete que parte en s
  // (nxt[s] < s si la hoja s sola no cabe).
  vector<int> nxt(n + 1);
  for (int s = 1; s <= n; s++) nxt[s] = hasta(p[s - 1] + c);

  // F[s]: corchetes necesarios para cubrir s..N partiendo en s.
  vector<int64_t> F(n + 2, INF);
  for (int s = n; s >= 1; s--) {
    if (nxt[s] < s) F[s] = INF;
    else if (nxt[s] == n) F[s] = 1;
    else if (nxt[s] == s) F[s] = INF;
    else F[s] = F[nxt[s]] < INF ? F[nxt[s]] + 1 : INF;
  }

  // Sin sacar hojas, o sacando la primera.
  int64_t mejor = min(F[1], F[2]);

  // Inicios de los corchetes de la cadena golosa desde la hoja 1.
  vector<int> cadena = {1};
  while (nxt[cadena.back()] > cadena.back() && nxt[cadena.back()] < n)
    cadena.push_back(nxt[cadena.back()]);

  // Candidatas: la última hoja y, para cada corchete [s, e] de la cadena
  // golosa, las hojas s, e y e + 1.
  vector<bool> candidata(n + 2, false);
  candidata[n] = true;
  for (int s : cadena) {
    candidata[s] = true;
    if (nxt[s] >= s) {
      candidata[nxt[s]] = true;
      candidata[nxt[s] + 1] = true;
    }
  }

  // Sacamos la hoja j (2 <= j <= N) solo si es candidata.
  int i = 0;
  for (int j = 2; j <= n; j++) {
    // Primer corchete de la cadena que llega al menos a j - 1.
    while (i < (int)cadena.size() && nxt[cadena[i]] < j - 1) i++;
    if (i == (int)cadena.size()) break;  // La cadena se corta antes de j - 1.
    if (!candidata[j]) continue;

    int s = cadena[i];
    int ultima = (j == n ? n - 1 : n);
    int64_t cnt = i, res = INF;
    while (true) {
      if (nxt[s] < s) break;
      // Sin saltarse j el corchete llega a lo más hasta j - 1.
      int r = min(nxt[s], j - 1);
      // Saltándose j puede llegar más allá de j + 1.
      if (j < n) {
        int r1 = hasta(p[s - 1] + c + a[j]);
        if (r1 >= j + 1) r = r1;
      }
      cnt++;
      if (r == ultima) {
        res = cnt;
        break;
      }
      if (r <= s) break;  // No puede avanzar: imposible.
      s = r;
      if (s > j) {
        if (F[s] < INF) res = cnt + F[s];
        break;
      }
    }
    mejor = min(mejor, res);
  }

  cout << (mejor <= k ? "SI" : "NO") << '\n';
  return 0;
}
