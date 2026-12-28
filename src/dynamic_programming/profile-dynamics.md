---
tags:
  - Translated
e_maxx_link: profile_dynamics
---

# Quy hoạch động trên profile gãy (broken profile). Bài toán "Parquet" { #dynamic-programming-on-broken-profile-problem-parquet }

Các bài toán thường giải bằng quy hoạch động trên profile gãy gồm:

- tìm số cách lấp kín một vùng (ví dụ bàn cờ/lưới) bằng một số loại hình (ví dụ quân domino)
- tìm cách lấp một vùng bằng số hình ít nhất
- tìm cách lấp một phần sao cho số chỗ (hoặc số ô, với lưới) không được lấp là ít nhất
- tìm cách lấp một phần bằng số hình ít nhất, sao cho không thể thêm hình nào nữa

## Bài toán "Parquet" { #problem-parquet }

**Mô tả bài toán.** Cho một lưới kích thước $N \times M$. Tìm số cách lấp kín lưới bằng các hình kích thước $2 \times 1$ (không ô nào được bỏ trống, và các hình không được chồng lên nhau).

Đặt trạng thái DP là: $dp[i, mask]$, với $i = 1, \ldots N$ và $mask = 0, \ldots 2^M - 1$.

$i$ biểu thị số hàng của lưới hiện tại, còn $mask$ là trạng thái của hàng cuối trong lưới hiện tại. Nếu bit thứ $j$ của $mask$ là $0$ thì ô tương ứng đã được lấp, ngược lại thì ô đó chưa được lấp.

<!-- vi:them -->
> **Ghi chú của người dịch:** Đoạn mã bên dưới dùng quy ước khác với câu trên: trong `calc`, bit $1$ của `mask` nghĩa là ô tương ứng ở hàng đang xử lý đã bị lấp trước (bởi domino dọc từ hàng trên nhô xuống), còn bit $0$ là ô còn trống.
<!-- /vi:them -->

Rõ ràng đáp án của bài toán là $dp[N, 0]$.

Ta sẽ xây dựng các trạng thái DP bằng cách duyệt qua từng $i = 1, \cdots N$ và từng $mask = 0, \ldots 2^M - 1$, và với mỗi $mask$ ta chỉ chuyển tiến, tức là ta sẽ _thêm_ hình vào lưới hiện tại.

### Cài đặt { #implementation }

```cpp
int n, m;
vector < vector<long long> > dp;


void calc (int x = 0, int y = 0, int mask = 0, int next_mask = 0)
{
	if (x == n)
		return;
	if (y >= m)
		dp[x+1][next_mask] += dp[x][mask];
	else
	{
		int my_mask = 1 << y;
		if (mask & my_mask)
			calc (x, y+1, mask, next_mask);
		else
		{
			calc (x, y+1, mask, next_mask | my_mask);
			if (y+1 < m && ! (mask & my_mask) && ! (mask & (my_mask << 1)))
				calc (x, y+2, mask, next_mask);
		}
	}
}


int main()
{
	cin >> n >> m;

	dp.resize (n+1, vector<long long> (1<<m));
	dp[0][0] = 1;
	for (int x=0; x<n; ++x)
		for (int mask=0; mask<(1<<m); ++mask)
			calc (x, 0, mask, 0);

	cout << dp[n][0];

}
```

## Bài tập luyện tập { #practice-problems }

- [UVA 10359 - Tiling](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1300)
- [UVA 10918 - Tri Tiling](https://onlinejudge.org/index.php?option=com_onlinejudge&Itemid=8&page=show_problem&problem=1859)
- [SPOJ GNY07H (Four Tiling)](https://www.spoj.com/problems/GNY07H/)
- [SPOJ M5TILE (Five Tiling)](https://www.spoj.com/problems/M5TILE/)
- [SPOJ MNTILE (MxN Tiling)](https://www.spoj.com/problems/MNTILE/)
- [SPOJ DOJ1](https://www.spoj.com/problems/DOJ1/)
- [SPOJ DOJ2](https://www.spoj.com/problems/DOJ2/)
- [SPOJ BTCODE_J](https://www.spoj.com/problems/BTCODE_J/)
- [SPOJ PBOARD](https://www.spoj.com/problems/PBOARD/)
- [ACM HDU 4285 - Circuits](http://acm.hdu.edu.cn/showproblem.php?pid=4285)
- [LiveArchive 4608 - Mosaic](https://vjudge.net/problem/UVALive-4608)
- [Timus 1519 - Formula 1](https://acm.timus.ru/problem.aspx?space=1&num=1519)
- [Codeforces Parquet](https://codeforces.com/problemset/problem/26/C)

## Tài liệu tham khảo { #references }

- [Blog by EvilBunny](https://web.archive.org/web/20180712171735/https://blog.evilbuggy.com/2018/05/broken-profile-dynamic-programming.html)
- [TopCoder Recipe by "syg96"](https://apps.topcoder.com/forums/?module=Thread&start=0&threadID=697369)
- [Blogpost by sk765](http://sk765.blogspot.com/2012/02/dynamic-programming-with-profile.html)
