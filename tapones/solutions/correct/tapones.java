// Calcula L[j] (ceros consecutivos que terminan en j) y R[j] (ceros
// consecutivos que empiezan en j). Si la cancelación cubre [i, i+K-1], Emilia
// duerme L[i-1] + K + R[i+K] minutos; se toma el máximo sobre todo i.
import java.io.*;
import java.util.*;

class tapones {
  public static void main(String[] args) throws IOException {
    BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    StringTokenizer st = new StringTokenizer(br.readLine());
    int n = Integer.parseInt(st.nextToken());
    int k = Integer.parseInt(st.nextToken());
    String s = br.readLine().trim();

    // Índices desde 1, con L[0] = R[n + 1] = 0.
    int[] L = new int[n + 2];
    int[] R = new int[n + 2];
    for (int j = 1; j <= n; j++) {
      L[j] = (s.charAt(j - 1) == '0') ? L[j - 1] + 1 : 0;
    }
    for (int j = n; j >= 1; j--) {
      R[j] = (s.charAt(j - 1) == '0') ? R[j + 1] + 1 : 0;
    }

    int mejor = 0;
    for (int i = 1; i + k - 1 <= n; i++) {
      mejor = Math.max(mejor, L[i - 1] + k + R[i + k]);
    }

    System.out.println(mejor);
  }
}
