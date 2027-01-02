#!/bin/sh
# Chạy lại toàn bộ thí nghiệm. Từ thư mục bài: sh bench/run.sh THƯ_MỤC_KẾT_QUẢ
set -e
out=${1:?'dùng: sh bench/run.sh THƯ_MỤC_KẾT_QUẢ'}
mkdir -p "$out"
g++ -std=c++17 -O2 -Wall -Wextra bench/bench_sort.cpp -o "$out/bench_sort"
{
  date -u '+thời điểm (UTC): %Y-%m-%d %H:%M'
  lscpu | grep -E '^(Model name|CPU\(s\)|Thread|Core|L1d|L2|L3|Hypervisor)'
  uname -r | sed 's/^/kernel: /'
  g++ --version | head -1
  echo 'cờ biên dịch: -std=c++17 -O2'
  echo 'N = 200000, 40 khối, hai lượt cách nhau một phút'
} > "$out/environment.txt"
"$out/bench_sort" time 200000 40 > "$out/run1.csv"
sleep 60
"$out/bench_sort" time 200000 40 > "$out/run2.csv"
"$out/bench_sort" count 200000 1 > "$out/counts.csv"
{
  echo 'bench/dce.cpp: g++ -std=c++17 -O0 rồi -O2, mỗi bản chạy một lần'
  for opt in O0 O2; do
    g++ -std=c++17 -$opt -Wall -Wextra bench/dce.cpp -o "$out/dce_$opt"
    echo "== -$opt"
    "$out/dce_$opt"
  done
} > "$out/dce.txt"
rm "$out/bench_sort" "$out/dce_O0" "$out/dce_O2"
