// Prueba cada posición de la cancelación, reemplaza esos K minutos por ceros
// y busca el bloque de ceros más largo recorriendo toda la cadena. O(N^2).
// @ocimatic::expected [st1=OK, st2=TLE, st3=TLE]
#include <bits/stdc++.h>
using namespace std;

int main() {
  cin.tie(0)->sync_with_stdio(0);

  int n, k;
  string s;
  cin >> n >> k >> s;

  int mejor = 0;
  for (int i = 0; i + k <= n; i++) {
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
