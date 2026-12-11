// Idea correcta, pero solo actualiza el máximo cuando la corrida se corta,
// olvidando la última corrida (la que termina en N).
// @ocimatic::expected [st1=WA, st2=WA, st3=WA, st4=WA]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> pos(n + 1);
  for (int i = 0; i < n; i++) {
    int x;
    cin >> x;
    pos[x] = i;
  }

  int mejor = 0, actual = 1;
  for (int x = 2; x <= n; x++) {
    if (pos[x - 1] < pos[x]) {
      actual++;
    } else {
      mejor = max(mejor, actual);
      actual = 1;
    }
  }

  cout << n - mejor << '\n';
  return 0;
}
