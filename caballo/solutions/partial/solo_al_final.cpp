// Solo considera mover herraduras al final: deja fijas 1, 2, ..., L mientras
// aparezcan en orden y mueve todas las demás.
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

  int largo = 1;
  while (largo < n && pos[largo] < pos[largo + 1]) largo++;

  cout << n - largo << '\n';
  return 0;
}
