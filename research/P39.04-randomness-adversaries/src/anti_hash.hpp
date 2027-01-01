#pragma once
#include <cstdint>
#include <string>

// Chuỗi Thue-Morse độ dài 2^k trên hai ký tự.
inline std::string thue_morse(int k, char zero, char one) {
    std::string s(1, zero);
    for (int i = 0; i < k; ++i) {
        std::string flipped = s;
        for (char& c : flipped) c = c == zero ? one : zero;
        s += flipped;
    }
    return s;
}

// sum s[i] * base^i modulo 2^64 (tràn số không dấu).
inline std::uint64_t hash64(const std::string& s, std::uint64_t base) {
    std::uint64_t h = 0, power = 1;
    for (unsigned char c : s) {
        h += c * power;
        power *= base;
    }
    return h;
}

inline constexpr std::uint64_t kMersenne61 = (std::uint64_t{1} << 61) - 1;

// Cùng đa thức nhưng modulo số nguyên tố 2^61 - 1. Cần __int128 của GCC/Clang.
inline std::uint64_t hash61(const std::string& s, std::uint64_t base) {
    std::uint64_t h = 0, power = 1;
    for (unsigned char c : s) {
        h = static_cast<std::uint64_t>((h + static_cast<unsigned __int128>(c) * power) % kMersenne61);
        power = static_cast<std::uint64_t>(static_cast<unsigned __int128>(power) * base % kMersenne61);
    }
    return h;
}
