// Deja fijas las herraduras de una subsecuencia creciente más larga y responde
// N - LIS. Falla porque las herraduras que no se mueven deben tener valores
// consecutivos.
// @ocimatic::expected [st1=OK, st2=OK, st3=WA, st4=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> colas;
  for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    auto it = lower_bound(colas.begin(), colas.end(), x);
    if (it == colas.end()) {
      colas.push_back(x);
    } else {
      *it = x;
    }
  }

  cout << n - (int)colas.size() << '\n';
  return 0;
}
