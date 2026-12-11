// Deja fijo el tramo contiguo más largo con P[i + 1] = P[i] + 1. Falla porque
// las herraduras que no se mueven no necesitan estar una al lado de la otra.
// @ocimatic::expected [st1=WA, st2=OK, st3=WA, st4=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> p(n);
  for (int &x : p) cin >> x;

  int mejor = 1, actual = 1;
  for (int i = 1; i < n; i++) {
    if (p[i] == p[i - 1] + 1) {
      actual++;
    } else {
      actual = 1;
    }
    mejor = max(mejor, actual);
  }

  cout << n - mejor << '\n';
  return 0;
}
