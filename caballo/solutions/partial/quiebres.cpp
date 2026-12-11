// Cuenta los quiebres (x con pos[x] > pos[x + 1]) suponiendo que cada uno se
// arregla con un movimiento. Falla porque arreglar un quiebre puede requerir
// mover muchas herraduras.
// @ocimatic::expected [st1=OK, st2=WA, st3=WA, st4=WA]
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

  int quiebres = 0;
  for (int x = 1; x < n; x++) {
    if (pos[x] > pos[x + 1]) quiebres++;
  }

  cout << quiebres << '\n';
  return 0;
}
