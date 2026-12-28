---
tags:
  - Translated
e_maxx_link: expressions_parsing
---

# Phân tích biểu thức { #expression-parsing }

Cho một xâu chứa một biểu thức toán học gồm các số và nhiều toán tử khác nhau.
Ta phải tính giá trị của nó trong $O(n)$, trong đó $n$ là độ dài xâu.

Thuật toán trình bày ở đây chuyển biểu thức sang cái gọi là **ký pháp Ba Lan ngược** (một cách tường minh hoặc ngầm định), rồi tính giá trị biểu thức đó.

## Ký pháp Ba Lan ngược { #reverse-polish-notation }

Ký pháp Ba Lan ngược là một cách viết biểu thức toán học, trong đó các toán tử đứng sau các toán hạng của chúng.
Ví dụ, biểu thức sau

$$a + b * c * d + (e - f) * (g * h + i)$$

có thể viết theo ký pháp Ba Lan ngược như sau:

$$a b c * d * + e f - g h * i + * +$$

Ký pháp Ba Lan ngược được nhà triết học kiêm chuyên gia khoa học máy tính người Úc Charles Hamblin phát triển vào giữa thập niên 1950 dựa trên ký pháp Ba Lan, do nhà toán học người Ba Lan Jan Łukasiewicz đề xuất năm 1920.

Cái tiện của ký pháp Ba Lan ngược là biểu thức ở dạng này rất **dễ tính giá trị** trong thời gian tuyến tính.
Ta dùng một ngăn xếp, ban đầu rỗng.
Ta duyệt qua các toán hạng và toán tử của biểu thức ở dạng ký pháp Ba Lan ngược.
Nếu phần tử hiện tại là một số thì ta đẩy giá trị đó lên đỉnh ngăn xếp; nếu phần tử hiện tại là một toán tử thì ta lấy hai phần tử trên cùng ra khỏi ngăn xếp, thực hiện phép toán, rồi đẩy kết quả trở lại đỉnh ngăn xếp.
Cuối cùng trong ngăn xếp còn đúng một phần tử, đó là giá trị của biểu thức.

Hiển nhiên cách tính đơn giản này chạy trong $O(n)$ thời gian.

## Phân tích biểu thức đơn giản { #parsing-of-simple-expressions }

Tạm thời ta chỉ xét một bài toán rút gọn:
ta giả sử mọi toán tử đều là **hai ngôi** (tức là nhận hai đối số) và đều **kết hợp trái** (nếu độ ưu tiên bằng nhau thì thực hiện từ trái sang phải).
Được phép dùng dấu ngoặc.

Ta lập hai ngăn xếp: một cho các số, và một cho các toán tử và dấu ngoặc.
Ban đầu cả hai ngăn xếp đều rỗng.
Với ngăn xếp thứ hai, ta duy trì điều kiện là mọi phép toán được sắp theo độ ưu tiên giảm dần ngặt.
Nếu trên ngăn xếp có dấu ngoặc thì từng khối toán tử (ứng với một cặp ngoặc) được sắp thứ tự, còn toàn bộ ngăn xếp không nhất thiết có thứ tự.

Ta duyệt qua các ký tự của biểu thức từ trái sang phải.
Nếu ký tự hiện tại là một chữ số thì ta đẩy giá trị của số này lên ngăn xếp.
Nếu ký tự hiện tại là dấu mở ngoặc thì ta đẩy nó lên ngăn xếp.
Nếu ký tự hiện tại là dấu đóng ngoặc thì ta thực hiện mọi toán tử trên ngăn xếp cho đến khi gặp dấu mở ngoặc (nói cách khác, ta thực hiện mọi phép toán bên trong cặp ngoặc).
Cuối cùng, nếu ký tự hiện tại là một toán tử thì chừng nào đỉnh ngăn xếp còn toán tử có độ ưu tiên bằng hoặc cao hơn, ta thực hiện phép toán đó, rồi đẩy phép toán mới lên ngăn xếp.

Sau khi xử lý hết xâu, có thể vẫn còn một số toán tử trong ngăn xếp, nên ta thực hiện chúng.

Đây là cài đặt phương pháp này cho bốn toán tử $+$ $-$ $*$ $/$:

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

Như vậy ta đã biết cách tính giá trị biểu thức trong $O(n)$, đồng thời đã ngầm dùng ký pháp Ba Lan ngược.
Chỉ cần sửa đôi chút cài đặt trên là cũng có thể thu được biểu thức ở dạng ký pháp Ba Lan ngược một cách tường minh.

## Toán tử một ngôi { #unary-operators }

Bây giờ giả sử biểu thức còn chứa các toán tử **một ngôi** (toán tử nhận một đối số).
Dấu cộng một ngôi và dấu trừ một ngôi là các ví dụ phổ biến của loại toán tử này.

Một điểm khác biệt trong trường hợp này là ta cần xác định toán tử hiện tại là một ngôi hay hai ngôi.

Có thể để ý rằng trước một toán tử một ngôi luôn là một toán tử khác, hoặc một dấu mở ngoặc, hoặc không có gì cả (nếu nó nằm ở ngay đầu biểu thức).
Ngược lại, trước một toán tử hai ngôi luôn là một toán hạng (số) hoặc một dấu đóng ngoặc.
Do đó rất dễ đánh dấu xem toán tử tiếp theo có thể là một ngôi hay không.

Ngoài ra, ta cần thực hiện toán tử một ngôi và toán tử hai ngôi theo cách khác nhau.
Và ta cần chọn độ ưu tiên của toán tử một ngôi cao hơn mọi toán tử hai ngôi.

Thêm vào đó cần lưu ý rằng một số toán tử một ngôi (ví dụ dấu cộng và dấu trừ một ngôi) thực ra là **kết hợp phải**.

## Tính kết hợp phải { #right-associativity }

Kết hợp phải nghĩa là khi độ ưu tiên bằng nhau, các toán tử phải được thực hiện từ phải sang trái.

Như đã nói ở trên, các toán tử một ngôi thường kết hợp phải.
Một ví dụ khác về toán tử kết hợp phải là toán tử lũy thừa ($a \wedge b \wedge c$ thường được hiểu là $a^{b^c}$ chứ không phải $(a^b)^c$).

Ta cần thay đổi gì để xử lý đúng các toán tử kết hợp phải?
Hóa ra thay đổi rất nhỏ.
Điểm khác duy nhất là nếu độ ưu tiên bằng nhau thì ta hoãn việc thực hiện phép toán kết hợp phải.

Dòng duy nhất cần thay là
```cpp
while (!op.empty() && priority(op.top()) >= priority(cur_op))
```
bằng
```cpp
while (!op.empty() && (
        (left_assoc(cur_op) && priority(op.top()) >= priority(cur_op)) ||
        (!left_assoc(cur_op) && priority(op.top()) > priority(cur_op))
    ))
```
trong đó `left_assoc` là hàm quyết định một toán tử có kết hợp trái hay không.

Đây là cài đặt cho các toán tử hai ngôi $+$ $-$ $*$ $/$ và các toán tử một ngôi $+$ và $-$.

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

