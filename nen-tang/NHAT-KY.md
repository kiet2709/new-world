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

## 2026-12-29 · G1 bài 2 (dict) · ✅ đạt sau 3 lượt sửa

- **Làm:** gom list cặp `(tên, giá trị)` thành dict `{tên: [giá trị]}` bằng hai cách (`if ten not in d` và `setdefault`), so hai dict, in thống kê theo tên đã sắp xếp. Tự đảo `temp-03` lên đầu để chứng minh code thật sự sắp xếp.
- **Kẹt:**
  - Đề viết gọn nên chưa rõ "hai cách" là hai cách tạo dict hay hai cách kiểm tra. Đã sửa đề.
  - Lượt 1 viết theo thói quen C++/Java: duyệt bằng chỉ số (`do[i][0]`), dùng `setdefault` với giá trị canh `"Check"` rồi tự ghi đè (thực chất vẫn là cách 1), sắp xếp bằng `np.argsort`, dùng lại tên `k`, `v` cho thứ khác.
  - Xin bản mẫu Pythonic: `mau/bai2_mau.py`.
- **Hiểu ra:**
  - `for ten, gia_tri in do:` tách cặp ngay trong vòng lặp. Python hiếm khi cần chỉ số, cần thì dùng `enumerate`.
  - `setdefault(key, [])` trả về chính list nằm trong dict, nên `.append` nối thẳng vào được. `defaultdict(list)` giống `operator[]` của `std::map`.
  - `sorted(d)` trả về list key đã xếp, không cần tạo dict mới.
- **Bối cảnh:** xuất thân C++ → Java → PHP, chưa từng viết Python. Lỗ hổng là kiểu viết của Python, không phải tư duy lập trình.
- **Thêm sau đó:** học `assert` (giống `assert()` của `<cassert>` trong C++, bị tắt khi chạy `python -O`, nên không dùng để kiểm tra dữ liệu từ ngoài vào). Đã thay vào bài 2, cố tình làm sai để thấy `AssertionError`, và học đọc traceback từ dưới lên.
- **Để ý lần sau:** code cũ đã comment thì xóa đi, git đã giữ lịch sử.
