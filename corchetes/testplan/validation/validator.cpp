#include "testlib.h"
#include <string>
#include <vector>

int main(int argc, char *argv[]) {
  auto subtask = std::string(argv[1]);

  registerValidation();

  int n = inf.readInt(2, 200'000, "N");
  inf.readSpace();
  int k = inf.readInt(1, 200'000, "K");
  inf.readSpace();
  inf.readLong(1, 1'000'000'000'000'000LL, "C");
  inf.readEoln();

  std::vector<int> a = inf.readInts(n, 1, 1'000'000'000, "A");
  inf.readEoln();
  inf.readEof();

  ensuref(k <= n, "Debe cumplirse K <= N (K = %d, N = %d)", k, n);

  if (subtask == "st1") {
    ensuref(n <= 100, "En la subtarea 1 debe cumplirse N <= 100");
  } else if (subtask == "st2") {
    ensuref(n <= 5'000, "En la subtarea 2 debe cumplirse N <= 5000");
  }
}
