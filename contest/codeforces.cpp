//

#include <bits/stdc++.h>
using namespace std;

using ll = long long;
using ldb = long double;
using DTP = ll;
using pii = pair<DTP, DTP>;
using pdd = pair<double, double>;
using ppii = pair<pii, DTP>;
using vin = vector<DTP>;
using vbl = vector<bool>;
using vpi = vector<pii>;
using vvi = vector<vin>;
using vvvi = vector<vector<vin>>;
using vvpi = vector<vpi>;
using ves = vector<string>;
using piii = pair<int, pair<int, int>>;
#define N "\n"
#define S " "
#define D "   d\n"
#define E "   e\n"
#define F "   f\n"
#define yap cout << "yap\n"
#define szo(a) (sizeof(a) / sizeof(a[0]))
#define bpc(x) __builtin_popcountll(x)
#define ctz(x) __builtin_ctzll(x)
#define clz(x) __builtin_clzll(x)
#define yno(f) cout << (f ? "YES\n" : "NO\n")
#define bin(x) bitset<64>(x)
mt19937_64 rng((unsigned int)chrono::steady_clock::now().time_since_epoch().count());
const ll inf = 1e18;

void print_array(auto a)
{
	cout << "---" << D;
	for (auto x : a)
	{
		cout << x << S;
	}
	cout << "\n---" << D;
}

// ###############################################################################################################

void test_case()
{

}

int main()
{

#ifndef ONLINE_JUDGE
	freopen("input.txt", "r", stdin);
#endif

	ios_base::sync_with_stdio(false);
	cin.tie(0);
	cout.tie(0);
	cerr.tie(0);
	cout << fixed << setprecision(20);

	int t = 1;
	cin >> t;

	for (int i = 1; i <= t; i++)
	{

#ifndef ONLINE_JUDGE
		cout << "\n###### Test case " << S << i << " ##########\n";
#endif

		test_case();
	}
}
