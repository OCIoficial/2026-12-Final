// Fuerza bruta: BFS sobre todas las permutaciones alcanzables, probando mover
// cada herradura al principio o al final. Solo sirve para N muy pequeño.
// @ocimatic::expected [st1=OK, st2=TLE, st3=TLE, st4=TLE]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n;
  cin >> n;
  vector<int> p(n);
  for (int &x : p) cin >> x;

  vector<int> ordenada(n);
  iota(ordenada.begin(), ordenada.end(), 1);

  map<vector<int>, int> dist;
  queue<vector<int>> q;
  dist[p] = 0;
  q.push(p);
  while (!q.empty()) {
    vector<int> actual = q.front();
    q.pop();
    int d = dist[actual];
    if (actual == ordenada) {
      cout << d << '\n';
      return 0;
    }
    for (int i = 0; i < n; i++) {
      vector<int> resto;
      for (int j = 0; j < n; j++) {
        if (j != i) resto.push_back(actual[j]);
      }
      vector<int> al_principio = {actual[i]};
      al_principio.insert(al_principio.end(), resto.begin(), resto.end());
      vector<int> al_final = resto;
      al_final.push_back(actual[i]);
      for (auto &sig : {al_principio, al_final}) {
        if (!dist.count(sig)) {
          dist[sig] = d + 1;
          q.push(sig);
        }
      }
    }
  }
  return 0;
}
