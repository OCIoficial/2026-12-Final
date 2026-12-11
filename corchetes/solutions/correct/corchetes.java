// Sin sacar hojas, la estrategia golosa es óptima: cada corchete parte en la
// última hoja del anterior y llega lo más lejos posible (nxt[s], con búsqueda
// binaria sobre sumas prefijas). F[s] = corchetes para cubrir s..N partiendo
// en s. Al sacar la hoja j, la cadena golosa desde la hoja 1 no cambia hasta el
// primer corchete que llega a j - 1; ahí se simulan a lo más dos corchetes
// saltándose j, y luego se suma F. O(N log N).
import java.io.*;
import java.util.*;

class corchetes {
  static final long INF = Long.MAX_VALUE / 4;
  static int n;
  static long[] p;

  // Mayor r tal que p[r] <= v.
  static int hasta(long v) {
    int lo = 0, hi = n;
    while (lo < hi) {
      int mid = (lo + hi + 1) / 2;
      if (p[mid] <= v) lo = mid;
      else hi = mid - 1;
    }
    return lo;
  }

  public static void main(String[] args) throws IOException {
    DataInputStream in = new DataInputStream(new BufferedInputStream(System.in, 1 << 16));
    n = (int) readLong(in);
    long k = readLong(in);
    long c = readLong(in);
    long[] a = new long[n + 1];
    p = new long[n + 1];
    for (int i = 1; i <= n; i++) {
      a[i] = readLong(in);
      p[i] = p[i - 1] + a[i];
    }

    int[] nxt = new int[n + 1];
    for (int s = 1; s <= n; s++) nxt[s] = hasta(p[s - 1] + c);

    long[] F = new long[n + 2];
    Arrays.fill(F, INF);
    for (int s = n; s >= 1; s--) {
      if (nxt[s] < s) F[s] = INF;
      else if (nxt[s] == n) F[s] = 1;
      else if (nxt[s] == s) F[s] = INF;
      else F[s] = F[nxt[s]] < INF ? F[nxt[s]] + 1 : INF;
    }

    long mejor = Math.min(F[1], F[2]);

    int[] cadena = new int[n + 1];
    int largo = 0;
    cadena[largo++] = 1;
    while (nxt[cadena[largo - 1]] > cadena[largo - 1] && nxt[cadena[largo - 1]] < n) {
      cadena[largo] = nxt[cadena[largo - 1]];
      largo++;
    }

    int i = 0;
    for (int j = 2; j <= n; j++) {
      while (i < largo && nxt[cadena[i]] < j - 1) i++;
      if (i == largo) break;

      int s = cadena[i];
      int ultima = (j == n ? n - 1 : n);
      long cnt = i, res = INF;
      while (true) {
        if (nxt[s] < s) break;
        int r = Math.min(nxt[s], j - 1);
        if (j < n) {
          int r1 = hasta(p[s - 1] + c + a[j]);
          if (r1 >= j + 1) r = r1;
        }
        cnt++;
        if (r == ultima) {
          res = cnt;
          break;
        }
        if (r <= s) break;
        s = r;
        if (s > j) {
          if (F[s] < INF) res = cnt + F[s];
          break;
        }
      }
      mejor = Math.min(mejor, res);
    }

    System.out.println(mejor <= k ? "SI" : "NO");
  }

  static long readLong(DataInputStream in) throws IOException {
    int b = in.read();
    while (b < '0' || b > '9') b = in.read();
    long x = 0;
    while (b >= '0' && b <= '9') {
      x = x * 10 + (b - '0');
      b = in.read();
    }
    return x;
  }
}
