// Trình biên dịch được phép bỏ phép tính mà kết quả không ai dùng.
#include <chrono>
#include <iostream>
#include <string>

int main(int argc, char** argv) {
    const long long n = argc > 1 ? std::stoll(argv[1]) : 100000000;
    using clock = std::chrono::steady_clock;

    const auto t0 = clock::now();
    unsigned long long unused = 0;
    for (long long i = 0; i < n; ++i) unused += static_cast<unsigned long long>(i) * i;
    (void)unused;  // tắt cảnh báo, nhưng giá trị vẫn không đi đâu cả
    const auto t1 = clock::now();
    unsigned long long used = 0;
    for (long long i = 0; i < n; ++i) used += static_cast<unsigned long long>(i) * i;
    const auto t2 = clock::now();

    const auto ms = [](auto d) { return std::chrono::duration<double, std::milli>(d).count(); };
    std::cout << "kết quả bỏ đi:   " << ms(t1 - t0) << " ms\n";
    std::cout << "kết quả được in: " << ms(t2 - t1) << " ms (tổng = " << used << ")\n";
}
