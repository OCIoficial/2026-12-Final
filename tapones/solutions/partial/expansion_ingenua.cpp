// Prueba activar la cancelación en cada '1' (o en N-K+1 si no cabe) y cuenta
// los ceros a la izquierda y a la derecha avanzando de a un minuto, sin
// precalcular L y R. Es correcto, pero toma O(N) por cada '1' en el peor caso.
// @ocimatic::expected [st1=OK, st2=OK, st3=TLE]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  // Si Javier nunca ronca, Emilia duerme toda la noche.
  int mejor = (count(s.begin(), s.end(), '1') == 0) ? n : 0;
  for (int j = 0; j < n; j++) {
    if (s[j] != '1') continue;
    int i = min(j, n - k);  // la cancelación cubre [i, i + k - 1]
    int izq = i - 1;
    while (izq >= 0 && s[izq] == '0') izq--;
    int der = i + k;
    while (der < n && s[der] == '0') der++;
    mejor = max(mejor, der - izq - 1);
  }

  cout << mejor << '\n';
  return 0;
}
