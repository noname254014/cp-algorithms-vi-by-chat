---
tags:
  - Translated
e_maxx_link: pick_grid_theorem
---

> **Bản dịch:** [Bài gốc](https://github.com/cp-algorithms/cp-algorithms/blob/main/src/geometry/picks-theorem.md); giấy phép [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/).

# Định lý Pick

Một đa giác không tự cắt là **đa giác lưới** nếu tất cả các đỉnh của nó có tọa độ nguyên trên một lưới 2D nào đó. Định lý Pick cung cấp cách tính diện tích của đa giác này thông qua số điểm lưới nằm trên biên và số điểm lưới nằm hoàn toàn bên trong đa giác.

## Công thức

Cho một đa giác lưới có diện tích khác 0.

Ta ký hiệu diện tích của nó là $S$, số điểm có tọa độ nguyên nằm hoàn toàn bên trong đa giác là $I$ và số điểm lưới nằm trên các cạnh của đa giác là $B$.

Khi đó, **công thức Pick** khẳng định:

$$S=I+\frac{B}{2}-1$$

Đặc biệt, nếu cho sẵn các giá trị $I$ và $B$ của một đa giác, diện tích có thể được tính trong $O(1)$ mà không cần biết đến các đỉnh.

Công thức này được nhà toán học người Áo Georg Alexander Pick phát hiện và chứng minh vào năm 1899.

## Chứng minh

Chứng minh được thực hiện qua nhiều giai đoạn: từ đa giác đơn giản đến đa giác tùy ý:

- Một hình vuông đơn vị: $S=1, I=0, B=4$, thỏa mãn công thức.

- Một hình chữ nhật không suy biến bất kỳ với các cạnh song song với trục tọa độ: Gọi $a$ và $b$ là độ dài các cạnh của hình chữ nhật. Khi đó $S=ab, I=(a-1)(b-1), B=2(a+b)$. Thay vào, ta thấy công thức đúng.

- Một tam giác vuông có hai cạnh góc vuông song song với các trục: Để chứng minh, lưu ý rằng bất kỳ tam giác như vậy đều có thể thu được bằng cách cắt một hình chữ nhật theo một đường chéo. Ký hiệu số điểm nguyên nằm trên đường chéo là $c$, có thể chứng minh công thức Pick vẫn đúng cho tam giác này bất kể giá trị của $c$.

- Một tam giác tùy ý: Lưu ý rằng bất kỳ tam giác như vậy đều có thể biến thành hình chữ nhật bằng cách ghép nó với các cạnh của những tam giác vuông có cạnh góc vuông song song với các trục (bạn sẽ không cần quá 3 tam giác như vậy). Từ đây, ta có thể rút ra công thức đúng cho mọi tam giác.

- Một đa giác tùy ý: Để chứng minh, tam giác hóa nó, tức là chia nó thành các tam giác có đỉnh tọa độ nguyên. Tiếp theo, có thể chứng minh định lý Pick vẫn giữ nguyên tính đúng khi một tam giác được ghép vào đa giác dọc theo một cạnh chung. Như vậy, ta đã chứng minh công thức Pick cho đa giác tùy ý.

## Tổng quát hóa lên chiều cao hơn

Đáng tiếc, công thức đơn giản và đẹp này không thể tổng quát hóa lên chiều cao hơn.

John Reeve đã chỉ ra điều này bằng cách đề xuất một tứ diện (**tứ diện Reeve**) với các đỉnh sau vào năm 1957:

$$A=(0,0,0),
B=(1,0,0),
C=(0,1,0),
D=(1,1,k),$$

trong đó $k$ có thể là bất kỳ số tự nhiên nào. Khi đó với mọi $k$, tứ diện $ABCD$ không chứa điểm nguyên nào bên trong và chỉ có $4$ điểm trên biên, $A, B, C, D$. Vì vậy thể tích và diện tích bề mặt có thể thay đổi mặc dù số điểm bên trong và trên biên không đổi. Do đó, định lý Pick không cho phép kiểu tổng quát hóa trực tiếp này.

Tuy nhiên, có một tổng quát hóa lên chiều cao hơn sử dụng **đa thức Ehrhart**, nhưng nó phức tạp hơn và phụ thuộc không chỉ vào các điểm bên trong mà còn vào biên của đa diện.

## Tài nguyên bổ sung
Một số ví dụ đơn giản và một chứng minh ngắn gọn về định lý Pick có thể tìm thấy [ở đây](http://www.geometer.org/mathcircles/pick.pdf).
