#include <bits/stdc++.h>
using namespace std;

using ll = long long;

int main() {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int A, B, ans = -1;
  double sat = 0;
  cin >> A >> B;

  if (2 * A > B) {
    double curr = A;
    ans = 0;

    while (sat < B) {
      sat += curr;
      curr /= 2;
      ans++;
    }
  }
  cout << ans << endl;

  return 0;
}
