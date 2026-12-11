// Solo prueba no sacar ninguna hoja o sacar la hoja más gruesa (la primera si
// hay empate), y calcula la cadena golosa en cada caso.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

const int64_t INF = INT64_MAX / 4;

int64_t golosa(const vector<int64_t> &b, int64_t c) {
  int m = b.size();
  int s = 0, r = 0;
  int64_t suma = b[0];
  if (suma > c) return INF;
  int64_t cnt = 0;
  while (true) {
    while (r + 1 < m && suma + b[r + 1] <= c) suma += b[++r];
    cnt++;
    if (r == m - 1) return cnt;
    if (r == s) return INF;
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
  int j = max_element(a.begin(), a.end()) - a.begin();
  vector<int64_t> b = a;
  b.erase(b.begin() + j);
  mejor = min(mejor, golosa(b, c));

  cout << (mejor <= k ? "SI" : "NO") << '\n';
  return 0;
}
