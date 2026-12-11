// Solo prueba activar la cancelación justo en un ronquido (o en N-K+1 si no
// cabe), y para cada opción recorre toda la cadena buscando el bloque de
// ceros más largo. Es correcto, pero toma O(N) por cada '1'.
// @ocimatic::expected [st1=OK, st2=OK, st3=TLE]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  vector<int> inicios;
  for (int i = 0; i < n; i++) {
    if (s[i] == '1') inicios.push_back(min(i, n - k));
  }
  // Si Javier nunca ronca, da lo mismo dónde se active.
  if (inicios.empty()) inicios.push_back(0);

  int mejor = 0;
  for (int i : inicios) {
    int actual = 0;
    for (int j = 0; j < n; j++) {
      bool silencio = s[j] == '0' || (i <= j && j < i + k);
      if (silencio) {
        actual++;
        mejor = max(mejor, actual);
      } else {
        actual = 0;
      }
    }
  }

  cout << mejor << '\n';
  return 0;
}
