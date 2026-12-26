---
tags:
  - Translated
e_maxx_link: preflow_push_faster
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/graph/push-relabel-faster.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Dòng chảy cực đại — Phương pháp push-relabel cải tiến

Ta sẽ sửa đổi [phương pháp push-relabel](push-relabel.md) để đạt được thời gian chạy tốt hơn.

## Mô tả

Sự sửa đổi cực kỳ đơn giản:
Trong bài viết trước, ta chọn một đỉnh có độ dư mà không theo quy tắc cụ thể nào.
Nhưng hóa ra, nếu ta luôn chọn các đỉnh có **chiều cao lớn nhất**, và áp dụng các phép toán push và relabel lên chúng, thì độ phức tạp sẽ tốt hơn.
Hơn nữa, để chọn các đỉnh có chiều cao lớn nhất, thực ra ta không cần bất kỳ cấu trúc dữ liệu nào, ta chỉ cần lưu các đỉnh có chiều cao lớn nhất trong một danh sách, và tính lại danh sách một khi tất cả chúng được xử lý xong (sau đó các đỉnh có chiều cao đã thấp hơn sẽ được thêm vào danh sách), hoặc bất cứ khi nào một đỉnh mới có độ dư và chiều cao lớn hơn xuất hiện (sau khi relabel một đỉnh).

Mặc dù đơn giản, sự sửa đổi này làm giảm độ phức tạp rất nhiều.
Nói chính xác, độ phức tạp của thuật toán thu được là $O(V E + V^2 \sqrt{E})$, trong trường hợp xấu nhất là $O(V^3)$.

Sự sửa đổi này được Cheriyan và Maheshwari đề xuất vào năm 1989.

## Cài đặt

```{.cpp file=push_relabel_faster}
const int inf = 1000000000;

int n;
vector<vector<int>> capacity, flow;
vector<int> height, excess;

void push(int u, int v)
{
    int d = min(excess[u], capacity[u][v] - flow[u][v]);
    flow[u][v] += d;
    flow[v][u] -= d;
    excess[u] -= d;
    excess[v] += d;
}

void relabel(int u)
{
    int d = inf;
    for (int i = 0; i < n; i++) {
        if (capacity[u][i] - flow[u][i] > 0)
            d = min(d, height[i]);
    }
    if (d < inf)
        height[u] = d + 1;
}

vector<int> find_max_height_vertices(int s, int t) {
    vector<int> max_height;
    for (int i = 0; i < n; i++) {
        if (i != s && i != t && excess[i] > 0) {
            if (!max_height.empty() && height[i] > height[max_height[0]])
                max_height.clear();
            if (max_height.empty() || height[i] == height[max_height[0]])
                max_height.push_back(i);
        }
    }
    return max_height;
}

int max_flow(int s, int t)
{
    height.assign(n, 0);
    height[s] = n;
    flow.assign(n, vector<int>(n, 0));
    excess.assign(n, 0);
    excess[s] = inf;
    for (int i = 0; i < n; i++) {
        if (i != s)
            push(s, i);
    }

    vector<int> current;
    while (!(current = find_max_height_vertices(s, t)).empty()) {
        for (int i : current) {
            bool pushed = false;
            for (int j = 0; j < n && excess[i]; j++) {
                if (capacity[i][j] - flow[i][j] > 0 && height[i] == height[j] + 1) {
                    push(i, j);
                    pushed = true;
                }
            }
            if (!pushed) {
                relabel(i);
                break;
            }
        }
    }

    return excess[t];
}
```
