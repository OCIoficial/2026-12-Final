// Ignorando las casillas vacías, dos músicos se miran si y solo si son
// consecutivos en su fila con `>` seguido de `<`, o consecutivos en su columna
// (de arriba hacia abajo) con `v` seguido de `^`. O(R * C).
import java.io.*;
import java.util.*;

class miradas {
  public static void main(String[] args) throws IOException {
    BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    StringTokenizer st = new StringTokenizer(br.readLine());
    int r = Integer.parseInt(st.nextToken());
    int c = Integer.parseInt(st.nextToken());
    char[][] g = new char[r][];
    for (int i = 0; i < r; i++) g[i] = br.readLine().trim().toCharArray();

    int pares = 0;

    for (int i = 0; i < r; i++) {
      char ultimo = '.';
      for (int j = 0; j < c; j++) {
        if (g[i][j] == '.') continue;
        if (ultimo == '>' && g[i][j] == '<') pares++;
        ultimo = g[i][j];
      }
    }

    for (int j = 0; j < c; j++) {
      char ultimo = '.';
      for (int i = 0; i < r; i++) {
        if (g[i][j] == '.') continue;
        if (ultimo == 'v' && g[i][j] == '^') pares++;
        ultimo = g[i][j];
      }
    }

    System.out.println(pares);
  }
}
