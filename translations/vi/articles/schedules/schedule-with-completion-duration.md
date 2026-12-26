---
tags:
  - Translated
e_maxx_link: schedule_with_completion_duration
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/schedules/schedule-with-completion-duration.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Lịch trình tối ưu cho các công việc khi biết thời hạn và thời lượng

Giả sử ta có một tập hợp các công việc, và ta biết thời hạn cũng như thời lượng của mỗi công việc. Việc thực hiện một công việc không thể bị gián đoạn trước khi kết thúc. Yêu cầu là tạo ra một lịch trình để hoàn thành được số lượng công việc lớn nhất.

## Cách giải

Thuật toán giải bài toán này là **tham lam**. Ta sắp xếp tất cả các công việc theo thời hạn và xét chúng theo thứ tự giảm dần. Đồng thời, ta tạo một hàng đợi $q$, trong đó ta sẽ dần dần đưa các công việc vào và lấy ra công việc có thời gian chạy ngắn nhất (chẳng hạn, có thể dùng `set` hoặc `priority_queue`). Ban đầu, $q$ rỗng.

Giả sử ta đang xét công việc thứ $i$. Trước hết, hãy đưa nó vào $q$. Xét khoảng thời gian giữa thời hạn của công việc thứ $i$ và thời hạn của công việc thứ $i-1$. Đó là một đoạn có độ dài $T$. Ta sẽ lấy các công việc ra khỏi $q$ (theo thứ tự thời lượng tăng dần) và thực hiện chúng cho đến khi toàn bộ đoạn $T$ được lấp đầy. Lưu ý quan trọng: nếu tại một thời điểm nào đó công việc được lấy ra chỉ có thể được thực hiện một phần cho đến khi đoạn $T$ đầy, thì ta thực hiện công việc đó một phần xa nhất có thể, tức là trong suốt thời gian $T$, và đưa phần còn lại của công việc trở lại $q$.

Khi thuật toán kết thúc, ta sẽ chọn được nghiệm tối ưu (hoặc ít nhất là một trong nhiều nghiệm). Thời gian chạy của thuật toán là $O(n \log n)$.

## Cài đặt

Hàm sau nhận một vector các công việc (gồm thời hạn, thời lượng và chỉ số của công việc) và tính ra một vector chứa tất cả các chỉ số của các công việc được dùng trong lịch trình tối ưu.
Lưu ý rằng bạn vẫn cần sắp xếp các công việc theo thời hạn nếu muốn ghi rõ ràng kế hoạch ra.

```{.cpp file=schedule_deadline_duration}
struct Job {
    int deadline, duration, idx;

    bool operator<(Job o) const {
        return deadline < o.deadline;
    }
};

vector<int> compute_schedule(vector<Job> jobs) {
    sort(jobs.begin(), jobs.end());

    set<pair<int,int>> s;
    vector<int> schedule;
    for (int i = jobs.size()-1; i >= 0; i--) {
        int t = jobs[i].deadline - (i ? jobs[i-1].deadline : 0);
        s.insert(make_pair(jobs[i].duration, jobs[i].idx));
        while (t && !s.empty()) {
            auto it = s.begin();
            if (it->first <= t) {
                t -= it->first;
                schedule.push_back(it->second);
            } else {
                s.insert(make_pair(it->first - t, it->second));
                t = 0;
            }
            s.erase(it);
        }
    }
    return schedule;
}
```
