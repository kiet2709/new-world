# G1 — Python cốt lõi: đề bài

> Chỉ có đề, không có lời giải. Đáp số để tự kiểm tra nằm ở [DAP-SO.md](DAP-SO.md). **Làm xong bài nào mới mở đáp số bài đó.**
> Quy tắc: tự gõ, được mở [docs.python.org](https://docs.python.org/3/), không hỏi AI, không copy. Kẹt quá 30 phút thì hỏi Claude xin **gợi ý**.

Mỗi bài một file: `bai1.py`, `bai2.py`… đặt ngay trong thư mục `g1-python/`. Chạy bằng `python bai1.py`.
Dữ liệu dùng chung: [du-lieu/do-cam-bien.csv](du-lieu/do-cam-bien.csv). Đây là số đo nhiệt độ của 3 cảm biến, **có cài sẵn vài dòng bẩn**.

---

## Bài 1 — list và vòng lặp

```python
nhiet_do = [24.0, 26.16, 25.3, 31.2, 19.8, 25.0]
```

1. Tính **ba con số riêng biệt** từ list trên, **chỉ bằng vòng `for`**, không dùng `sum`, `min`, `max`, `len`:
   - **trung bình**: tổng chia số lượng
   - **giá trị nhỏ nhất** (min): số nhỏ nhất có trong list
   - **giá trị lớn nhất** (max): số lớn nhất có trong list
2. Tính lại cả ba con số bằng `sum`, `len`, `min`, `max`. Kiểm tra trong code (không phải bằng mắt) rằng hai cách ra cùng kết quả.
3. In trung bình làm tròn 2 chữ số bằng f-string: `f"{x:.2f}"`.

**Tự hỏi:** nếu `nhiet_do` rỗng thì cách 1 và cách 2 hỏng ở đâu, báo lỗi gì?

## Bài 2 — dict

```python
do = [("temp-01", 24.0), ("temp-02", 26.1), ("temp-01", 25.2), ("temp-03", 22.0), ("temp-02", 27.3)]
```

1. Gom list trên thành một dict, mỗi cảm biến giữ list các giá trị của nó. Kết quả cần ra:
   ```python
   {"temp-01": [24.0, 25.2], "temp-02": [26.1, 27.3], "temp-03": [22.0]}
   ```
   **Tạo dict này bằng hai cách khác nhau** (hai dict riêng, cùng kết quả):
   - **Cách 1:** trước khi thêm giá trị, tự kiểm tra `if ten in d`. Chưa có key thì tạo list rỗng cho nó trước.
   - **Cách 2:** dùng `d.setdefault(...)` để làm việc đó trong một lần gọi.
2. Kiểm tra trong code rằng hai dict bằng nhau.
3. Dùng một trong hai dict, in mỗi cảm biến: số lần đo và trung bình, **sắp xếp theo tên**.

## Bài 3 — hàm

1. Viết hàm `thong_ke(ds)` nhận một list số, trả về dict `{"so_luong", "trung_binh", "min", "max"}`.
2. Với list rỗng: tự chọn trả về `None` hay `raise ValueError`, và **ghi một dòng chú thích giải thích vì sao chọn vậy**.
3. Viết hàm `them_do(gia_tri, ds=[])` có bug mặc định là list. Gọi 3 lần cho thấy bug, rồi sửa đúng.

## Bài 4 — đọc file và dữ liệu bẩn ⭐

Đọc `du-lieu/do-cam-bien.csv` bằng module `csv` của thư viện chuẩn. **Không dùng pandas.**

Quy ước:
- Dòng đầu là tiêu đề, bỏ qua.
- **Dòng trống** thì bỏ qua và đếm riêng.
- **Dòng hỏng** là dòng không đúng 3 cột, hoặc `temp_c` không đổi được sang số. Bỏ qua, đếm riêng, **không được làm chương trình chết**.

In ra:
```
Hợp lệ: ...   Hỏng: ...   Trống: ...
temp-01: ... lần đo, trung bình ..., min ..., max ...
temp-02: ...
temp-03: ...
```
Dùng lại hàm `thong_ke` của bài 3 bằng cách `import` từ `bai3.py`.

**Tự hỏi:** vì sao nên mở file bằng `with open(...)`? Vì sao `csv` cần `newline=""`?

## Bài 5 — comprehension

Dùng dữ liệu hợp lệ của bài 4:
1. Bằng **list comprehension**: danh sách các bản ghi `(ts, sensor, temp_c)` có `temp_c < 20` hoặc `temp_c > 30`. In số lượng và 3 bản ghi đầu.
2. Bằng **dict comprehension**: `{sensor: trung bình làm tròn 2 chữ số}`.

**Tự hỏi:** temp-03 có trung bình thấp hơn hẳn hai cảm biến kia. Ngưỡng chung `< 20 hoặc > 30` có công bằng với nó không? Bài 7 sẽ sửa chuyện này.

## Bài 6 — ghi và đọc JSON

1. Ghi kết quả thống kê của bài 4 ra `ket-qua.json`, có thụt lề (`indent=2`) và giữ nguyên tiếng Việt (`ensure_ascii=False`).
2. Đọc lại file đó và kiểm tra bằng `assert` rằng nó **bằng đúng** dict ban đầu.

## Bài 7 — class ⭐

Viết class `CamBien`:
- `__init__(self, ten)`: lưu tên và một list giá trị rỗng.
- `them(self, gia_tri)`: thêm một số đo.
- `trung_binh(self)`.
- `bat_thuong(self, do_lech=5)`: trả về các giá trị lệch khỏi **trung bình của chính cảm biến đó** quá `do_lech`.
- `__repr__(self)`: in ra kiểu `CamBien('temp-01', 100 số đo)`.

Đọc file như bài 4, tạo một dict `{tên: CamBien}`, rồi in số giá trị bất thường của từng cảm biến với `do_lech=5`.

## Bài 8 — script hoàn chỉnh

1. Tạo môi trường riêng, ngay trong `nen-tang/`:
   ```powershell
   python -m venv .venv
   .venv\Scripts\Activate.ps1      # Git Bash: source .venv/Scripts/activate
   ```
2. Tách code thành 2 file:
   - `doc_du_lieu.py`: hàm đọc CSV và class `CamBien`.
   - `thong_ke.py`: chương trình chính, có `if __name__ == "__main__":`.
3. Nhận tham số dòng lệnh bằng `argparse`:
   ```
   python thong_ke.py du-lieu/do-cam-bien.csv --do-lech 5
   ```
   In báo cáo giống bài 4 cộng thêm số bất thường của bài 7.

**Tự hỏi:** `if __name__ == "__main__":` để làm gì? Bỏ nó đi thì `import doc_du_lieu` từ file khác có gì khác?

---

## Xong G1 khi

- [ ] Làm hết 8 bài, kết quả khớp [DAP-SO.md](DAP-SO.md).
- [ ] **Bài kiểm tra trang trắng:** xóa (hoặc không nhìn) bài 8, viết lại từ đầu trong **45 phút**, không AI, không nhìn code cũ.
- [ ] Trả lời được các câu "Tự hỏi" bằng lời của mình.
- [ ] Bài làm đã được commit. (Claude commit sau mỗi lần chấm; nhật ký ở [../NHAT-KY.md](../NHAT-KY.md) do Claude ghi sau mỗi lần chấm.)

Làm xong bài nào thì gửi Claude xem nếu muốn. Claude chỉ chỉ ra chỗ sai, không viết lại thay.
