nhiet_do = [24.0, 26.16, 25.3, 31.2, 19.8, 25.0]

import math


if nhiet_do:
    # Tính bằng tự làm không dùng hàm
    dem_vong_lap = 0
    tong_vong_lap = 0
    nhonhat_vong_lap = nhiet_do[0]
    lonnhat_vong_lap = nhiet_do[0]

    for do in nhiet_do:

        dem_vong_lap = dem_vong_lap + 1
        tong_vong_lap += do

        if nhonhat_vong_lap > do:
            nhonhat_vong_lap = do

        if lonnhat_vong_lap < do:
            lonnhat_vong_lap = do

    tb_vong_lap = tong_vong_lap/dem_vong_lap

    print(f"Trung bình = {tb_vong_lap:.2f}")
    print(f"Nhỏ nhất = {nhonhat_vong_lap:.2f}")
    print(f"Lớn nhất = {lonnhat_vong_lap:.2f}")


    # Dùng hàm
    tb_san_co = sum(nhiet_do)/len(nhiet_do)

    print(f"Trung bình = {tb_san_co:.2f}")
    print(f"Nhỏ nhất = {min(nhiet_do):.2f}")
    print(f"Lớn nhất = {max(nhiet_do):.2f}")

    # So sánh
    rel_tol = 1e-9
    abs_tol=1e-9
    print(math.isclose(tb_vong_lap, tb_san_co, rel_tol=rel_tol, abs_tol=abs_tol))
    print(math.isclose(nhonhat_vong_lap, min(nhiet_do), rel_tol=rel_tol, abs_tol=abs_tol))
    print(math.isclose(lonnhat_vong_lap, max(nhiet_do), rel_tol=rel_tol, abs_tol=abs_tol))

else:
    print("list rỗng")


