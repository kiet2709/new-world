"""Bẫy `def f(x, lst=[])` — chạy: python bay_mac_dinh.py

Giá trị mặc định được tạo MỘT LẦN, lúc Python đọc dòng `def`,
không phải mỗi lần gọi hàm. Nên mọi lần gọi dùng chung một list.
"""


def them_sai(x, lst=[]):
    lst.append(x)
    return lst


def them_dung(x, lst=None):
    if lst is None:          # tạo list mới ở MỖI lần gọi
        lst = []
    lst.append(x)
    return lst


print("Sai:")
print("  them_sai(1) =", them_sai(1))   # [1]
print("  them_sai(2) =", them_sai(2))   # đoán đi: [2]? thật ra là [1, 2]
print("  list mặc định nằm ở:", them_sai.__defaults__)   # nó sống trong chính hàm

print("Đúng:")
print("  them_dung(1) =", them_dung(1))  # [1]
print("  them_dung(2) =", them_dung(2))  # [2]

# Ngoài đời bug này trông thế nào: một hàm gom cảnh báo cho từng cảm biến
def gom_canh_bao(sensor, value, canh_bao=[]):
    if value > 29:
        canh_bao.append(f"{sensor}: {value}")
    return canh_bao

print("Cảm biến A:", gom_canh_bao("A", 30))
print("Cảm biến B:", gom_canh_bao("B", 25))   # B không vượt ngưỡng, nhưng vẫn hiện cảnh báo của A
