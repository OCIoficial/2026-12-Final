// Toma el bloque de ceros más largo y le suma K (sin pasarse de N), como si la
// cancelación siempre pudiera alargar ese bloque sin tapar otros ceros.
// @ocimatic::expected [st1=WA, st2=WA, st3=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  int actual = 0, racha = 0;
  for (char c : s) {
    if (c == '0') {
      actual++;
      racha = max(racha, actual);
    } else {
      actual = 0;
    }
  }

  cout << min(n, racha + k) << '\n';
  return 0;
}
