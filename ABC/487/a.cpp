#include <bits/stdc++.h>
using namespace std;

using ll = long long;

int main() {
  ios::sync_with_stdio(false);
  cin.tie(nullptr);
  int A, B;
  cin >> A >> B;

  if (A * 254 < B * 100)
    cout << "B" << endl;
  else
    cout << "A" << endl;

  return 0;
}
