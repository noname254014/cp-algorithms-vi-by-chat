---
tags:
  - Translated
e_maxx_link: expressions_parsing
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/string/expression_parsing.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).



Phân tích cú pháp biểu thức # 
Một chuỗi chứa biểu thức toán học chứa các số và các toán tử khác nhau được đưa ra.
Chúng ta phải tính giá trị của nó trong $O(n)$, trong đó $n$ là độ dài của chuỗi.
Thuật toán được thảo luận ở đây chuyển một biểu thức sang cái gọi là ký hiệu Ba Lan ngược **** (rõ ràng hoặc ngầm định) và đánh giá biểu thức này.
## Ký hiệu đảo ngược của tiếng Ba Lan
Ký hiệu Ba Lan ngược là một dạng viết biểu thức toán học, trong đó các toán tử được đặt sau toán hạng của chúng.
Ví dụ biểu thức sau
$$a + b * c * d + (e - f) * (g * h + i)$$

có thể được viết bằng ký hiệu tiếng Ba Lan ngược theo cách sau:
$$a b c * d * + e f - g h * i + * +$$

Ký hiệu Ba Lan ngược được phát triển bởi nhà triết học và chuyên gia khoa học máy tính người Úc Charles Hamblin vào giữa những năm 1950 trên cơ sở ký hiệu Ba Lan, được đề xuất vào năm 1920 bởi nhà toán học người Ba Lan Jan Łukasiewicz.
Sự tiện lợi của ký hiệu Ba Lan ngược là các biểu thức ở dạng này rất **dễ đánh giá** trong thời gian tuyến tính.
Chúng tôi sử dụng một ngăn xếp, ban đầu nó trống.
Chúng ta sẽ lặp lại các toán hạng và toán tử của biểu thức theo ký hiệu Ba Lan ngược.
Nếu phần tử hiện tại là một số thì chúng ta đặt giá trị lên trên cùng của ngăn xếp, nếu phần tử hiện tại là toán tử thì chúng ta lấy hai phần tử trên cùng từ ngăn xếp, thực hiện thao tác và đặt kết quả trở lại đầu ngăn xếp.
Cuối cùng sẽ có chính xác một phần tử còn lại trong ngăn xếp, đó sẽ là giá trị của biểu thức.
Rõ ràng việc đánh giá đơn giản này chạy trong thời gian $O(n)$.
## PPhân tích các biểu thức đơn giản
Hiện tại chúng ta chỉ xét một bài toán đơn giản:
chúng tôi giả định rằng tất cả các toán tử đều là **binary** (tức là chúng nhận hai đối số) và tất cả đều là **left-associative** (nếu mức độ ưu tiên bằng nhau, chúng sẽ được thực thi từ trái sang phải).
Dấu ngoặc đơn được cho phép.
Chúng ta sẽ thiết lập hai ngăn xếp: một cho số và một cho các toán tử và dấu ngoặc đơn.
Ban đầu cả hai ngăn xếp đều trống.
Đối với ngăn xếp thứ hai, chúng tôi sẽ duy trì điều kiện là tất cả các hoạt động được sắp xếp theo mức độ ưu tiên giảm dần nghiêm ngặt.
Nếu có dấu ngoặc đơn trên ngăn xếp thì mỗi khối toán tử (tương ứng với một cặp dấu ngoặc đơn) sẽ được sắp xếp và toàn bộ ngăn xếp không nhất thiết phải được sắp xếp theo thứ tự.
Chúng ta sẽ lặp lại các ký tự của biểu thức từ trái sang phải.
Nếu ký tự hiện tại là một chữ số thì chúng ta đặt giá trị của số này vào ngăn xếp.
Nếu ký tự hiện tại là dấu ngoặc đơn mở thì chúng ta đặt nó vào ngăn xếp.
Nếu ký tự hiện tại là dấu ngoặc đơn đóng, thì chúng tôi sẽ thực hiện tất cả các toán tử trên ngăn xếp cho đến khi đạt đến dấu ngoặc mở (nói cách khác, chúng tôi thực hiện tất cả các thao tác bên trong dấu ngoặc đơn).
Cuối cùng, nếu ký tự hiện tại là một toán tử, thì trong khi trên cùng của ngăn xếp có toán tử có mức độ ưu tiên bằng hoặc cao hơn, chúng ta sẽ thực hiện thao tác này và đặt thao tác mới vào ngăn xếp.
Sau khi chúng tôi xử lý toàn bộ chuỗi, một số toán tử có thể vẫn còn trong ngăn xếp, vì vậy chúng tôi sẽ thực thi chúng.
Đây là cách triển khai phương pháp này cho bốn toán tử $+$ $-$ $*$ $/$:
```{.cpp file=expression_parsing_simple}
bool delim(char c) {
    return c == ' ';
}

bool is_op(char c) {
    return c == '+' || c == '-' || c == '*' || c == '/';
}

int priority (char op) {
    if (op == '+' || op == '-')
        return 1;
    if (op == '*' || op == '/')
        return 2;
    return -1;
}

void process_op(stack<int>& st, char op) {
    int r = st.top(); st.pop();
    int l = st.top(); st.pop();
    switch (op) {
        case '+': st.push(l + r); break;
        case '-': st.push(l - r); break;
        case '*': st.push(l * r); break;
        case '/': st.push(l / r); break;
    }
}

int evaluate(string& s) {
    stack<int> st;
    stack<char> op;
    for (int i = 0; i < (int)s.size(); i++) {
        if (delim(s[i]))
            continue;
        
        if (s[i] == '(') {
            op.push('(');
        } else if (s[i] == ')') {
            while (op.top() != '(') {
                process_op(st, op.top());
                op.pop();
            }
            op.pop();
        } else if (is_op(s[i])) {
            char cur_op = s[i];
            while (!op.empty() && priority(op.top()) >= priority(cur_op)) {
                process_op(st, op.top());
                op.pop();
            }
            op.push(cur_op);
        } else {
            int number = 0;
            while (i < (int)s.size() && isalnum(s[i]))
                number = number * 10 + s[i++] - '0';
            --i;
            st.push(number);
        }
    }

    while (!op.empty()) {
        process_op(st, op.top());
        op.pop();
    }
    return st.top();
}
```

Vì vậy, chúng tôi đã học cách tính giá trị của một biểu thức trong $O(n)$, đồng thời chúng tôi đã ngầm sử dụng ký hiệu Ba Lan ngược.
Bằng cách sửa đổi một chút cách triển khai ở trên, cũng có thể thu được biểu thức theo ký hiệu tiếng Ba Lan ngược ở dạng rõ ràng.
## Toán tử đơn nhất
Bây giờ, giả sử rằng biểu thức cũng chứa các toán tử **unary** (các toán tử nhận một đối số).
Dấu cộng và dấu trừ một ngôi là những ví dụ phổ biến của các toán tử như vậy.
Một trong những điểm khác biệt trong trường hợp này là chúng ta cần xác định xem toán tử hiện tại là đơn phân hay nhị phân.
Bạn có thể nhận thấy rằng trước toán tử một ngôi, luôn có một toán tử khác hoặc dấu ngoặc đơn mở hoặc không có gì cả (nếu nó nằm ở đầu biểu thức).
Ngược lại, trước toán tử nhị phân sẽ luôn có toán hạng (số) hoặc dấu ngoặc đơn đóng.
Vì vậy, thật dễ dàng để đánh dấu xem toán tử tiếp theo có thể là đơn nhất hay không.
Ngoài ra, chúng ta cần thực thi toán tử một ngôi và toán tử nhị phân một cách khác nhau.
Và chúng ta cần chọn mức độ ưu tiên của toán tử một ngôi cao hơn tất cả các toán tử nhị phân.
Ngoài ra, cần lưu ý rằng một số toán tử một ngôi (ví dụ: cộng một ngôi và trừ một ngôi) thực tế là **right-associative**.
## Tính kết hợp đúng
Liên kết phải có nghĩa là bất cứ khi nào mức độ ưu tiên bằng nhau, các toán tử phải được đánh giá từ phải sang trái.
Như đã lưu ý ở trên, các toán tử một ngôi thường có tính kết hợp phải.
Một ví dụ khác về toán tử kết hợp bên phải là toán tử lũy thừa ($a \wedge b \wedge c$ thường được coi là $a^{b^c}$ chứ không phải là $(a^b)^c$).
Chúng ta cần tạo ra sự khác biệt gì để xử lý chính xác các toán tử kết hợp phải?
Hóa ra những thay đổi là rất nhỏ.
Sự khác biệt duy nhất là, nếu mức độ ưu tiên bằng nhau, chúng tôi sẽ hoãn việc thực hiện hoạt động liên kết đúng.
Dòng duy nhất cần được thay thế là```cpp
while (!op.empty() && priority(op.top()) >= priority(cur_op))
```
với```cpp
while (!op.empty() && (
        (left_assoc(cur_op) && priority(op.top()) >= priority(cur_op)) ||
        (!left_assoc(cur_op) && priority(op.top()) > priority(cur_op))
    ))
```
trong đó `left_assoc` là hàm quyết định xem toán tử có còn lại_liên kết hay không.
Đây là cách triển khai cho các toán tử nhị phân $+$ $-$ $*$ $/$ và các toán tử một ngôi $+$ và $-$.
```{.cpp file=expression_parsing_unary}
bool delim(char c) {
    return c == ' ';
}

bool is_op(char c) {
    return c == '+' || c == '-' || c == '*' || c == '/';
}

bool is_unary(char c) {
    return c == '+' || c=='-';
}

int priority (char op) {
    if (op < 0) // unary operator
        return 3;
    if (op == '+' || op == '-')
        return 1;
    if (op == '*' || op == '/')
        return 2;
    return -1;
}

void process_op(stack<int>& st, char op) {
    if (op < 0) {
        int l = st.top(); st.pop();
        switch (-op) {
            case '+': st.push(l); break;
            case '-': st.push(-l); break;
        }
    } else {
        int r = st.top(); st.pop();
        int l = st.top(); st.pop();
        switch (op) {
            case '+': st.push(l + r); break;
            case '-': st.push(l - r); break;
            case '*': st.push(l * r); break;
            case '/': st.push(l / r); break;
        }
    }
}

int evaluate(string& s) {
    stack<int> st;
    stack<char> op;
    bool may_be_unary = true;
    for (int i = 0; i < (int)s.size(); i++) {
        if (delim(s[i]))
            continue;
        
        if (s[i] == '(') {
            op.push('(');
            may_be_unary = true;
        } else if (s[i] == ')') {
            while (op.top() != '(') {
                process_op(st, op.top());
                op.pop();
            }
            op.pop();
            may_be_unary = false;
        } else if (is_op(s[i])) {
            char cur_op = s[i];
            if (may_be_unary && is_unary(cur_op))
                cur_op = -cur_op;
            while (!op.empty() && (
                    (cur_op >= 0 && priority(op.top()) >= priority(cur_op)) ||
                    (cur_op < 0 && priority(op.top()) > priority(cur_op))
                )) {
                process_op(st, op.top());
                op.pop();
            }
            op.push(cur_op);
            may_be_unary = true;
        } else {
            int number = 0;
            while (i < (int)s.size() && isalnum(s[i]))
                number = number * 10 + s[i++] - '0';
            --i;
            st.push(number);
            may_be_unary = false;
        }
    }

    while (!op.empty()) {
        process_op(st, op.top());
        op.pop();
    }
    return st.top();
}
```
