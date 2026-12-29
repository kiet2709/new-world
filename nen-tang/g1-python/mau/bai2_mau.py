"""Bài 2 — bản mẫu viết theo kiểu Python (Pythonic).

Đọc sau khi đã tự làm. Mỗi chỗ có chú thích "C++/Java:" là cách viết quen tay
từ ngôn ngữ khác, để thấy Python khác ở đâu.
"""

do = [
    ("temp-03", 22.0),
    ("temp-01", 24.0),
    ("temp-02", 26.1),
    ("temp-01", 25.2),
    ("temp-02", 27.3),
]
# Dấu phẩy sau phần tử cuối là cố ý: thêm một dòng mới thì git diff chỉ đổi đúng một dòng.

# --- Cách 1: tự kiểm tra key ---------------------------------------------------
d1 = {}
for ten, gia_tri in do:          # tách cặp (tuple unpacking) ngay trong vòng for
    if ten not in d1:
        d1[ten] = []             # chưa có thì tạo list rỗng...
    d1[ten].append(gia_tri)      # ...rồi LUÔN append. Không cần nhánh else.

# C++/Java: for (int i = 0; i < do.size(); i++) { auto ten = do[i].first; ... }
# Python hiếm khi cần chỉ số. Cần cả chỉ số lẫn phần tử thì dùng:
#     for i, (ten, gia_tri) in enumerate(do):

# --- Cách 2: setdefault ----------------------------------------------------------
d2 = {}
for ten, gia_tri in do:
    d2.setdefault(ten, []).append(gia_tri)

# setdefault(key, mac_dinh) làm đúng hai việc:
#   - key CHƯA có: gán d[key] = mac_dinh, rồi TRẢ VỀ chính mac_dinh đó
#   - key ĐÃ có: không đổi gì, TRẢ VỀ d[key] đang có
# Cả hai trường hợp nó đều trả về list nằm TRONG dict (cùng một object, không phải bản sao),
# nên .append(...) nối thẳng vào sau là thêm vào đúng list trong dict.
# Đây là chỗ khác với C++/Java: list là object tham chiếu, trả về là trả "cái đang nằm trong dict".

# --- Cách 3 (thêm, hay gặp nhất ngoài đời): defaultdict --------------------------
from collections import defaultdict

d3 = defaultdict(list)           # truy cập key chưa có -> tự tạo list() rỗng cho nó
for ten, gia_tri in do:
    d3[ten].append(gia_tri)
# Gần giống std::map<std::string, std::vector<double>> của C++: operator[] tự tạo phần tử rỗng.
# (Trong code thật, import để ở đầu file. Ở đây để cạnh cho dễ đọc.)

# --- Kiểm tra ----------------------------------------------------------------------
assert d1 == d2 == dict(d3), "ba cách cho kết quả khác nhau"
# Python cho phép so sánh nối chuỗi: a == b == c nghĩa là (a == b) and (b == c).

# --- In theo tên --------------------------------------------------------------------
for ten, cac_gia_tri in sorted(d1.items()):   # items() cho cặp (key, value), sorted xếp theo key
    tb = sum(cac_gia_tri) / len(cac_gia_tri)
    print(f"{ten}: {len(cac_gia_tri)} lần đo, trung bình {tb:.2f}")
