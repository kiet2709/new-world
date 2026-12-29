"""Generator tiết kiệm RAM thế nào — chạy: python generator_ram.py

Tạo một file 1 triệu bản ghi giống readings.jsonl, rồi tìm nhiệt độ cao nhất bằng hai cách,
đo RAM đỉnh bằng tracemalloc (thư viện chuẩn).
"""

import json
import os
import tempfile
import time
import tracemalloc

N = 1_000_000
path = os.path.join(tempfile.gettempdir(), "p1_thu_generator.jsonl")

if not os.path.exists(path):
    print(f"tạo file thử {N:,} dòng…")
    with open(path, "w", encoding="utf-8") as f:
        for i in range(N):
            f.write(json.dumps({"ts": i, "sensor": "temp-01", "temp_c": 25 + (i % 100) / 10}) + "\n")
print(f"file: {path} ({os.path.getsize(path) / 1e6:.0f} MB)")


def cach_list(p):
    # Đọc HẾT vào một list, rồi mới tính
    records = [json.loads(line) for line in open(p, encoding="utf-8")]
    return max(r["temp_c"] for r in records)


def doc_ban_ghi(p):
    # Generator: mỗi lần chỉ trả MỘT bản ghi, bản ghi trước bị bỏ đi ngay
    with open(p, encoding="utf-8") as f:
        for line in f:
            yield json.loads(line)


def cach_generator(p):
    return max(r["temp_c"] for r in doc_ban_ghi(p))


for ten, ham in [("list", cach_list), ("generator", cach_generator)]:
    tracemalloc.start()
    t = time.perf_counter()
    ket_qua = ham(path)
    dt = time.perf_counter() - t
    _, dinh = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    print(f"{ten:10s} max={ket_qua}  RAM đỉnh {dinh / 1e3:10,.0f} KB  thời gian {dt:.1f} s")

# Xoá file thử khi xong: os.remove(path)
