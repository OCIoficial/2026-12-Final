// Para cada hoja que se saca (o ninguna) recalcula la cadena golosa desde cero
// sobre las hojas restantes, con un puntero que solo avanza. O(N) por cada
// hoja sacada, O(N^2) en total.
// @ocimatic::expected [st1=OK, st2=OK, st3=TLE]
#include <bits/stdc++.h>
using namespace std;

const int64_t INF = INT64_MAX / 4;

int64_t golosa(const vector<int64_t> &b, int64_t c) {
  int m = b.size();
  int s = 0, r = 0;
  int64_t suma = b[0];  // Suma de b[s..r].
  if (suma > c) return INF;
  int64_t cnt = 0;
  while (true) {
    while (r + 1 < m && suma + b[r + 1] <= c) suma += b[++r];
    cnt++;
    if (r == m - 1) return cnt;
    if (r == s) return INF;
    // El siguiente corchete parte en la última hoja del anterior.
    s = r;
    suma = b[r];
  }
}

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  int64_t k, c;
  cin >> n >> k >> c;
  vector<int64_t> a(n);
  for (auto &x : a) cin >> x;

  int64_t mejor = golosa(a, c);
  vector<int64_t> b(n - 1);
  for (int j = 0; j < n; j++) {
    for (int i = 0, t = 0; i < n; i++)
      if (i != j) b[t++] = a[i];
    mejor = min(mejor, golosa(b, c));
  }

  cout << (mejor <= k ? "SI" : "NO") << '\n';
  return 0;
}
