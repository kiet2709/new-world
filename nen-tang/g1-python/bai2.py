do = [
    ("temp-03", 22.0), 
    ("temp-01", 24.0), 
    ("temp-02", 26.1), 
    ("temp-01", 25.2), 
    ("temp-02", 27.3)
]

# Cách 1

d1 = {}

for ten, giatri in do:
    if ten not in d1:
        d1[ten] = [giatri]
    else:
        d1[ten].append(giatri)
print(d1)

# Cách cũ dùng chỉ số
# for i in range(0, len(do), 1):
#     if do[i][0] not in d1:
#         d1[do[i][0]] = [do[i][1]]
#     else:
#         d1[do[i][0]].append(do[i][1])


# print(d1)

# Cách 2
d2 = {}


for ten, giatri in do:
    d2.setdefault(ten, []).append(giatri)

print(d2)

# Cách cũ dùng index
# for i in range(0, len(do), 1):
#     if d2.setdefault(do[i][0], "Check") == "Check":
#         d2[do[i][0]] = [do[i][1]]
#     else:
#         d2[do[i][0]].append(do[i][1])



# if d1 == d2:
#     print("Bằng nhau")

assert d1 == d2, "Không bằng nhau"

for k in sorted(d1):
    v = d1[k]
    tb = sum(v)/len(v)
    print(f"{k}: {len(v)} lần đo, trung bình: {tb:.2f}")
