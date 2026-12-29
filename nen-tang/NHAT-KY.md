# Nhật ký chặng nền tảng

Claude ghi sau mỗi lần chấm bài (theo yêu cầu của bạn, 2026-12-29): làm gì, kẹt ở đâu, hiểu ra điều gì, còn gì để ý. Bạn sửa hay thêm lúc nào cũng được.

---

## 2026-12-29 · G1 bài 1 (list và vòng lặp) · ✅ đạt sau 4 lượt sửa

- **Làm:** tính trung bình, min, max bằng một vòng `for` (đếm, tổng, min, max trong cùng một lượt duyệt), rồi tính lại bằng `sum/len/min/max` và so bằng `math.isclose`. Chạy đúng với list của đề, list toàn số âm, list một phần tử, list rỗng.
- **Kẹt:**
  - Đọc nhầm đề, tưởng min và max dùng để tính trung bình. Lỗi do đề viết quá gọn, đã sửa đề.
  - Lượt 2: nhãn "Nhỏ nhất" và "Lớn nhất" bị đảo. Số đúng mà nhãn sai.
  - Lượt 2: dùng `except:` trần, nuốt mọi lỗi.
  - Lượt 3: viết guard bị đảo điều kiện (`if not nhiet_do:`). List thường thì không in gì, còn list rỗng "chạy đúng" là do trùng hợp.
- **Hiểu ra:**
  - Khởi đầu min và max bằng phần tử đầu tiên, không dùng 0, vì list có thể toàn số âm.
  - List rỗng hỏng theo ba kiểu: `IndexError` (ở `ds[0]`), `ZeroDivisionError` (chia cho `len` = 0; còn `sum([])` thì ra 0, không lỗi), `ValueError` (ở `min([])`).
  - `ValueError` là đúng kiểu nhưng sai giá trị. `TypeError` là sai kiểu.
  - Guard clause tốt hơn bắt lỗi đại trà. Nếu bắt lỗi thì bắt đúng loại.
  - Sửa xong phải chạy lại mọi trường hợp cũ (regression).
- **Để ý lần sau:** sau mỗi lần sửa, tự chạy lại đủ các trường hợp trước khi gửi. Dùng `assert` thay cho in `True` rồi nhìn bằng mắt.
