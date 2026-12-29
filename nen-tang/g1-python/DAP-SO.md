# G1 — Đáp số

> Chỉ có kết quả, không có code. Làm xong bài nào mới đọc phần của bài đó.
> Số lệch ở chữ số thập phân cuối thường là do cách làm tròn, không phải bug. Lệch số lượng mới là bug.

## Bài 1
Trung bình **25.24** (chính xác 25.2433…), min **19.8**, max **31.2**.

## Bài 2
| Cảm biến | Số lần | Trung bình |
|---|---|---|
| temp-01 | 2 | 24.6 |
| temp-02 | 2 | 26.7 |
| temp-03 | 1 | 22.0 |

## Bài 3
Gọi `them_do(1)`, `them_do(2)`, `them_do(3)` với bản có bug thì lần cuối ra `[1, 2, 3]` thay vì `[3]`.

## Bài 4
```
Hợp lệ: 300   Hỏng: 6   Trống: 2
temp-01: 100 lần đo, trung bình 24.93, min 15.75, max 34.63
temp-02: 100 lần đo, trung bình 27.64, min 19.75, max 38.92
temp-03: 100 lần đo, trung bình 21.88, min 15.98, max 24.16
```
File có **6 dòng hỏng, thuộc 4 kiểu**: thiếu giá trị, giá trị là chữ, thiếu cột, thừa cột. Nếu bạn đếm ra ít hơn 6, mở file ra tìm xem kiểu nào lọt qua.
Thử thêm: thêm tay một dòng có giá trị `nan` hoặc `inf`. Code của bạn có bắt được không? (Gợi ý: `float("nan")` không báo lỗi.)

## Bài 5
- **19** bản ghi ngoài khoảng 20–30. Ba bản ghi đầu:
  `2026-12-29T08:01:10, temp-02, 30.11` · `2026-12-29T08:01:30, temp-01, 15.76` · `2026-12-29T08:02:30, temp-02, 19.75`
- Trung bình: `{'temp-01': 24.93, 'temp-02': 27.64, 'temp-03': 21.88}`
- 9 trong 19 bản ghi đó là của temp-03. Phần lớn chỉ là dao động bình thường quanh 22°C, nên ngưỡng chung **không công bằng** với nó.

## Bài 6
`assert` chạy qua không báo lỗi.

## Bài 7
Lệch quá 5 so với trung bình của chính cảm biến đó:

| Cảm biến | Số bất thường | Các giá trị |
|---|---|---|
| temp-01 | 4 | 15.76, 34.1, 15.75, 34.63 |
| temp-02 | 3 | 19.75, 34.97, 38.92 |
| temp-03 | 1 | 15.98 |

So với bài 5: temp-03 giảm từ 9 xuống còn 1. Đây là lý do phát hiện bất thường nên so với **chuẩn của chính đối tượng**, chứ không so với một ngưỡng chung.

## Bài 8
Kết quả giống bài 4 cộng bài 7. Thử thêm `--do-lech 3` để thấy số bất thường tăng lên.
