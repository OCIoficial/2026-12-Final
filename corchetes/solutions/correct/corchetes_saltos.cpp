// Para cada hoja j que se saca (o ninguna) simula la estrategia golosa sobre
// las hojas restantes. Los tramos de la cadena que no tocan la hoja j usan
// saltos binarios (binary lifting) sobre la cadena golosa original, y solo los
// corchetes que alcanzan la zona de j se calculan a mano con las sumas sin j.
// O(N log N).
#include <bits/stdc++.h>
using namespace std;

const int64_t INF = INT64_MAX / 4;
const int LOG = 18;

int n;
int64_t c;
vector<int64_t> a, p;
vector<int> nxt;
vector<array<int, LOG>> up;

int hasta(int64_t v) {
  return int(upper_bound(p.begin(), p.end(), v) - p.begin()) - 1;
}

// Hoja más lejana (distinta de j) que alcanza un corchete que parte en s
// cuando se saca la hoja j (j = 0 si no se saca ninguna).
int alcance(int s, int j) {
  int r0 = nxt[s];
  if (j == 0 || r0 < j - 1) return r0;
  int r1 = hasta(p[s - 1] + c + a[j]);
  if (r1 >= j + 1) return r1;
  return j - 1;
}

// Corchetes para cubrir s..N sin tocar ninguna hoja sacada, usando saltos.
int64_t hasta_el_final(int s) {
  int64_t cnt = 0;
  for (int b = LOG - 1; b >= 0; b--) {
    if (up[s][b] < n) {
      s = up[s][b];
      cnt += 1 << b;
    }
  }
  // Ahora el siguiente salto llega a N o no existe.
  if (nxt[s] == n) return cnt + 1;
  return INF;
}

int64_t resolver(int j) {
  if (j == 1) return hasta_el_final(2);
  if (j == 0) return hasta_el_final(1);
  int ultima = (j == n ? n - 1 : n);

  // Avanza con saltos mientras el corchete siguiente no llegue a j - 1.
  int s = 1;
  int64_t cnt = 0;
  for (int b = LOG - 1; b >= 0; b--) {
    int t = up[s][b];
    if (t <= n && nxt[t] < j - 1) {
      s = t;
      cnt += 1 << b;
    }
  }
  if (nxt[s] < j - 1) {
    // Un salto más para llegar al primer corchete que alcanza j - 1.
    if (up[s][0] > n || nxt[up[s][0]] < j - 1) return INF;
    s = up[s][0];
    cnt++;
  }

  // Corchetes cerca de j, calculados con las sumas sin la hoja j.
  while (s < j) {
    int r = alcance(s, j);
    cnt++;
    if (r >= ultima) return cnt;
    if (r <= s) return INF;
    s = r;
  }
  int64_t resto = hasta_el_final(s);
  return resto >= INF ? INF : cnt + resto;
}

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int64_t k;
  cin >> n >> k >> c;
  a.assign(n + 1, 0);
  p.assign(n + 1, 0);
  for (int i = 1; i <= n; i++) {
    cin >> a[i];
    p[i] = p[i - 1] + a[i];
  }

  nxt.assign(n + 1, 0);
  for (int s = 1; s <= n; s++) nxt[s] = hasta(p[s - 1] + c);

  // up[s][b]: inicio del corchete 2^b pasos después en la cadena golosa desde
  // s (n + 1 si la cadena se corta o ya llegó al final).
  up.assign(n + 2, {});
  for (int b = 0; b < LOG; b++) up[n + 1][b] = n + 1;
  for (int s = n; s >= 1; s--) {
    up[s][0] = (nxt[s] > s && nxt[s] < n) ? nxt[s] : n + 1;
    for (int b = 1; b < LOG; b++) up[s][b] = up[up[s][b - 1]][b - 1];
  }

  int64_t mejor = INF;
  for (int j = 0; j <= n; j++) mejor = min(mejor, resolver(j));

  cout << (mejor <= k ? "SI" : "NO") << '\n';
  return 0;
}
