---
tags:
  - Translated
e_maxx_link: 15_puzzle
---

# Trò chơi 15 Puzzle: Tồn tại nghiệm hay không { #15-puzzle-game-existence-of-the-solution }

Trò chơi này chơi trên bàn cờ $4 \times 4$. Trên bàn cờ này có $15$ quân bài đánh số từ 1 đến 15 và một ô trống (ký hiệu bằng 0). Ta cần đưa bàn cờ về vị trí trình bày dưới đây bằng cách liên tục di chuyển một trong các quân bài vào ô trống:

$$\begin{matrix} 1 & 2 & 3 & 4 \\ 5 & 6 & 7 & 8 \\ 9 & 10 & 11 & 12 \\ 13 & 14 & 15 & 0 \end{matrix}$$

Trò chơi “15 Puzzle” được Noyes Chapman tạo ra năm 1880.

## Tồn tại nghiệm { #existence-of-the-solution }

Hãy xét bài toán sau: cho một vị trí trên bàn cờ, xác định xem có tồn tại một chuỗi nước đi dẫn đến nghiệm hay không.

Giả sử ta có một vị trí nào đó trên bàn cờ:

$$\begin{matrix} a_1 & a_2 & a_3 & a_4 \\ a_5 & a_6 & a_7 & a_8 \\ a_9 & a_{10} & a_{11} & a_{12} \\ a_{13} & a_{14} & a_{15} & a_{16} \end{matrix}$$

trong đó một trong các phần tử bằng không và chỉ ra ô trống $a_z  = 0$

Xét hoán vị:

$$a_1 a_2 ... a_{z-1} a_{z+1} ... a_{15} a_{16}$$

 tức là hoán vị các số tương ứng với vị trí trên bàn cờ, bỏ qua phần tử bằng không.

Gọi $N$ là số nghịch thế trong hoán vị này (tức là số các cặp phần tử $a_i$ và $a_j$ sao cho $i < j$ nhưng $a_i > a_j$).

Giả sử $K$ là chỉ số hàng mà phần tử trống nằm (tức là theo quy ước của ta, $K = (z - 1) \div \ 4 + 1$).

Khi đó, **nghiệm tồn tại khi và chỉ khi $N + K$ là số chẵn**.

## Cài đặt { #implementation }

Thuật toán trên có thể được minh họa bằng đoạn mã chương trình sau:

```cpp
int a[16];
for (int i=0; i<16; ++i)
    cin >> a[i];

int inv = 0;
for (int i=0; i<16; ++i)
    if (a[i])
        for (int j=0; j<i; ++j)
            if (a[j] > a[i])
                ++inv;
for (int i=0; i<16; ++i)
    if (a[i] == 0)
        inv += 1 + i / 4;

puts ((inv & 1) ? "No Solution" : "Solution Exists");
```

## Chứng minh { #proof }

Năm 1879 Johnson chứng minh rằng nếu $N + K$ là số lẻ thì nghiệm không tồn tại, và cùng năm đó Story chứng minh rằng mọi vị trí mà $N + K$ là số chẵn đều có nghiệm.

Tuy nhiên, tất cả các chứng minh đó đều khá phức tạp.

Năm 1999 Archer đề xuất một chứng minh đơn giản hơn nhiều (bạn có thể tải bài viết của ông [ở đây](http://www.cs.cmu.edu/afs/cs/academic/class/15859-f01/www/notes/15-puzzle.pdf)).

## Bài tập { #practice-problems }

* [Hackerrank - N-puzzle](https://www.hackerrank.com/challenges/n-puzzle)
