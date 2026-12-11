// Las herraduras que no se mueven deben ser un bloque de valores consecutivos
// v, v + 1, ..., w que ya aparecen en orden de izquierda a derecha. Con pos[x]
// la posición de x, la respuesta es N menos la corrida más larga de valores
// con pos[x] < pos[x + 1].
import java.io.*;
import java.util.*;

class caballo {
  static BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
  static StringTokenizer st = new StringTokenizer("");

  static String next() throws IOException {
    while (!st.hasMoreTokens()) st = new StringTokenizer(br.readLine());
    return st.nextToken();
  }

  public static void main(String[] args) throws IOException {
    int n = Integer.parseInt(next());
    int[] pos = new int[n + 1];
    for (int i = 0; i < n; i++) {
      int x = Integer.parseInt(next());
      pos[x] = i;
    }

    int mejor = 1, actual = 1;
    for (int x = 2; x <= n; x++) {
      if (pos[x - 1] < pos[x]) {
        actual++;
      } else {
        actual = 1;
      }
      mejor = Math.max(mejor, actual);
    }

    System.out.println(n - mejor);
  }
}
