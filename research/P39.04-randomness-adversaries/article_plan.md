# P39.04 — Kế hoạch bài

## Phạm vi

Các loại bảo đảm ngẫu nhiên; đối thủ mù và thích nghi; Freivalds; quicksort ngẫu nhiên; đối thủ McIlroy; va chạm băm modulo 2^64; chiều dễ của nguyên lý Yao.

## Ngoài phạm vi

- Xích Markov, bước ngẫu nhiên, thuật toán streaming và sketching.
- Xây bộ sinh số giả ngẫu nhiên và khử ngẫu nhiên.
- Đo thời gian chạy.

## Câu hỏi

- RQ1: Xác suất trong một bảo đảm lấy trên cái gì, và bảo đảm tính đúng hay thời gian?
- RQ2: Bảo đảm đó đúng trước đối thủ nào?
- RQ3: Làm sao chứng minh ngẫu nhiên không giúp quá một mức?

## Dàn ý

- Vấn đề, định nghĩa, đổi qua lại
- Freivalds
- Quicksort: kỳ vọng, xác suất cao, đối thủ thích nghi
- Băm đa thức
- Nguyên lý Yao
- Giới hạn, kiểm chứng, lỗi thường gặp

## Kế hoạch kiểm chứng

- Viết test trước, thấy thất bại với ba tệp rỗng, rồi cài mã; chạy ASan và UBSan.
- Năm bản cài cố ý sai (r cố định, chốt cố định, đối thủ không thích nghi, xâu không đảo, chia đều khóa trùng) đều bị test bắt.
- Claim trích dẫn: đối chiếu với nguồn, ghi mức xác minh.
