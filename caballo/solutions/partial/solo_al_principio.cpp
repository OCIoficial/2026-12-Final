// Solo considera mover herraduras al principio: deja fijas L, L + 1, ..., N
// mientras aparezcan en orden y mueve todas las demás.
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

  int inicio = n;
  while (inicio > 1 && pos[inicio - 1] < pos[inicio]) inicio--;

  cout << inicio - 1 << '\n';
  return 0;
}
