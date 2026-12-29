# P1 — Trạm đo giả lập (bản mẫu đầy đủ)

Số đo thật, chạy ngày 2026-12-28 trên Windows + Docker Desktop.

```
cam-bien-1 (temp-01, 1s) ─┐
                          ├─MQTT─▶ mosquitto ─▶ ghi-du-lieu ─▶ volume du-lieu ─▶ web :8080
cam-bien-2 (temp-02, 2s) ─┘         topic tram/<id>/nhiet-do       readings.jsonl     (chỉ đọc)
```

## Chạy

Đứng trong thư mục này (`du-an/he-thong/mau/p1`). PowerShell, cmd, Git Bash hay Ubuntu đều dùng cùng một lệnh:

```bash
docker compose up -d --build      # dựng và chạy cả hệ (lần đầu ~35 s)
# mở http://localhost:8080
docker compose ps                 # xem service nào đang chạy, mosquitto có (healthy) không
docker compose logs -f            # xem log cả hệ, Ctrl+C để thoát (hệ vẫn chạy)
docker compose logs -f ghi-du-lieu
docker compose down               # tắt hệ, GIỮ dữ liệu
docker compose down -v            # tắt hệ, XOÁ luôn dữ liệu
```

## File

| File | Vai trò |
|---|---|
| `docker-compose.yml` | Cả hệ: 5 service, 1 volume. Đọc file này đầu tiên |
| `mosquitto/mosquitto.conf` | Cho broker nghe ngoài localhost và nhận kết nối ẩn danh. Mosquitto 2 mặc định chặn cả hai |
| `cam-bien/cam_bien.py` | Cảm biến giả, gửi JSON lên `tram/<SENSOR_ID>/nhiet-do`. Tự nối lại khi mất broker |
| `cam-bien/Dockerfile` · `Dockerfile.sai` | Bản xếp đúng và bản xếp sai, để so cache |
| `ghi-du-lieu/ghi_du_lieu.py` | Nghe `tram/+/nhiet-do`, kiểm tra từng message, ghi `readings.jsonl`. Rác thì bỏ, không chết |
| `web/web.py` · `index.html` | Web chỉ dùng thư viện chuẩn: `/`, `/api/moi-nhat?n=60`, `/healthz`. Đọc file bằng generator |
| `thu-nghiem/bay_mac_dinh.py` | Bẫy `def f(x, lst=[])` |
| `thu-nghiem/generator_ram.py` | So RAM: list và generator trên file 1 triệu dòng |
| `thu-nghiem/git-tap.sh` | Sân tập Git trên repo nháp: conflict, revert, squash, tag, reflog |

## Những chỗ đáng đọc kỹ

1. **Hai cảm biến, một image** (`docker-compose.yml`): chỉ khác `environment:`. Cấu hình bằng biến môi trường là để làm được việc này.
2. **`depends_on: condition: service_healthy`**: cảm biến chờ broker *sẵn sàng thật*, không chỉ chờ container *đã bật*. Healthcheck là một lần `mosquitto_sub` thử.
   Tác dụng phụ: log mosquitto có một dòng connect/disconnect mỗi 5 giây, chính là healthcheck.
3. **`subscribe` nằm trong `on_connect`** (`ghi_du_lieu.py`): nối lại là subscribe lại. Đặt ở ngoài thì sau khi broker khởi động lại, service vẫn chạy mà không nhận được gì.
4. **`flush()` rồi `fsync()`**: `flush` đẩy dữ liệu từ Python xuống hệ điều hành, `fsync` bắt hệ điều hành ghi xuống đĩa thật.
5. **Sửa dòng cắt dở** (`mo_file`): nếu lần trước bị giết giữa lúc ghi, dòng cuối không có `\n`. Không xử lý thì bản ghi kế tiếp dính vào và hỏng cả hai dòng.
6. **`du-lieu:/data:ro`** ở web: cùng volume nhưng chỉ đọc. Có bug thì web cũng không làm hỏng được dữ liệu.
7. **`deque(maxlen=n)` + generator** (`web.py`): file 1 GB thì RAM vẫn chỉ cỡ n bản ghi.

## Số đo

| Thí nghiệm | Kết quả |
|---|---|
| `docker compose up -d --build` lần đầu (ảnh nền đã có sẵn) | 34 s |
| Image `cam-bien`, `ghi-du-lieu` | 191 MB mỗi cái |
| Image `web` (không có bước pip) | 178 MB |
| Sửa 1 dòng `cam_bien.py`, build lại: **xếp đúng** | 3,3 s |
| Sửa 1 dòng `cam_bien.py`, build lại: **xếp sai** | 10,8 s (`pip install` chạy lại) |
| `docker compose stop` từng service | 1,6–2,6 s (không cái nào phải chờ đủ 10 s) |
| `generator_ram.py`, file 53 MB, 1 triệu dòng: **list** | RAM đỉnh 430 MB, 31 s |
| Cùng file: **generator** | RAM đỉnh ~0 MB (dưới 1 MB), 21 s |

## Phá thử

| Phá gì | Kết quả thật |
|---|---|
| Gửi 7 loại rác (chữ thường, mảng JSON, thiếu trường, `"nong"`, `true`, `9999`, 3000 byte ngẫu nhiên) | Cả 7 bị bỏ, mỗi cái một dòng WARNING ghi lý do. `ghi-du-lieu` không chết |
| Gửi một message **hợp lệ** bằng tay (`sensor: "tay"`) | **Được ghi vào**, và web hiện thêm cảm biến "tay". Ai vào được mạng là chèn được dữ liệu giả. Chặn bằng mật khẩu và ACL ở P6 |
| `docker compose kill ghi-du-lieu` | Container dừng hẳn (`Exited (137)`), **không tự bật lại**: `restart: unless-stopped` coi đó là bạn chủ động tắt |
| Tiến trình tự chết từ bên trong | Docker bật lại sau ~1,5 s (`RestartCount=1`). Đây mới là trường hợp mà restart policy lo |
| Giả lập dòng cuối bị cắt dở, rồi chạy lại | Log `dòng cuối của file bị cắt dở…`. File có 118 dòng, 1 dòng hỏng nằm riêng, bản ghi mới không bị dính. Web bỏ qua dòng hỏng (đếm 117) |
| Tắt mosquitto 60 s | Cảm biến và ghi-du-lieu đều báo mất kết nối, **tự nối lại** khi broker lên (chậm tối đa ~10 s do `reconnect_delay_set`). temp-01 mất ~70 số đo, dữ liệu trống **69,7 s** |

Kết luận của bài tắt broker: hệ **tự hồi phục**, nhưng **mất dữ liệu trong lúc mất kết nối**, vì QoS 0 và không có bộ đệm. Giữ lại để gửi sau là việc của P3 (QoS 1, bộ đệm phía cảm biến).

## Dữ liệu sống sót

| Sau lệnh | Dữ liệu |
|---|---|
| `docker compose stop` → `start` | còn |
| `docker compose down` → `up` | **còn** (316 → 335 dòng): `down` xoá container và mạng, không xoá volume có tên |
| `docker compose down -v` → `up` | **mất** (về 0, đếm lại từ đầu) |
| Mất điện máy | Bản ghi đã `fsync` thì còn. Có thể mất **một** dòng đang ghi dở, và dòng đó được tự sửa khi chạy lại |

## Git: "tôi lỡ tay X → tôi dùng lệnh Y"

Chạy `bash thu-nghiem/git-tap.sh` để thấy các lệnh từ 1 tới 6 chạy thật trên một repo nháp.

| Lỡ tay | Lệnh cứu |
|---|---|
| Commit rồi mới thấy sai lời nhắn (chưa push) | `git commit --amend -m "..."` |
| Commit thiếu một file (chưa push) | `git add file` → `git commit --amend --no-edit` |
| Commit lỗi đã push lên main | `git revert <hash>`: tạo commit đảo ngược, không viết lại lịch sử |
| `git reset --hard` làm mất commit | `git reflog` tìm hash → `git reset --hard <hash>` |
| Xoá nhầm nhánh chưa merge | `git reflog` tìm commit cuối của nhánh → `git branch ten-nhanh <hash>` |
| Merge ra conflict, muốn bỏ | `git merge --abort` |
| Sửa file lung tung, muốn bỏ hết thay đổi chưa commit | `git restore .` (mất thật, cẩn thận) |
| Đang sửa dở mà phải đổi nhánh gấp | `git stash` → đổi nhánh → quay lại → `git stash pop` |
| Lỡ `git add` file không muốn commit | `git restore --staged file` |
| Lỡ commit file bí mật (`.env`) | Đổi mật khẩu **ngay**, vì nó đã nằm trong lịch sử. Rồi `git rm --cached .env`, thêm vào `.gitignore` |

## Mẫu này làm được và chưa làm được gì so với đặc tả nghiệm thu

| Tiêu chí | Ở mẫu |
|---|---|
| Một lệnh compose chạy trọn hệ, xoá container dữ liệu vẫn còn | ✅ đã chạy và đo |
| Bảng sống sót qua `down` / `down -v` / `rm`; mất điện thì mất gì | ✅ bảng ở trên |
| Kích thước image làm mốc cho P5 | ✅ 191 / 178 MB |
| Bẫy `lst=[]`, generator tiết kiệm RAM | ✅ `thu-nghiem/` |
| Bảng Git ≥ 7 dòng | ✅ bảng ở trên, 10 dòng |
| **Đoán đúng thời gian build 3 lần liên tiếp** | ⬜ việc của bạn. Sửa một dòng, đoán trước, rồi build |
| **Lịch sử Git thật của bạn**: merge có conflict, revert, squash, tag, PR | ⬜ việc của bạn trên repo thật. Sân tập chỉ để thử |

## Biến thể để thử (nếu muốn)

- Gửi `{"ts":"x","sensor":"rac","temp_c":25}`: `ts` sai định dạng nhưng vẫn lọt qua kiểm tra. Web hiện gì? Sửa `kiem_tra` để chặn.
- Thêm `cam-bien-3` gửi 10 lần mỗi giây. Web có chậm đi không, khi mỗi lần gọi API phải đọc lại cả file?
- Đổi `qos=0` thành `qos=1` ở cảm biến rồi tắt broker 30 s. Có còn mất số đo không? Tại sao? (Gợi ý: xem `is_connected()`.)
- Xoá dòng `subscribe` khỏi `on_connect`, đưa ra ngoài, rồi khởi động lại broker. Chuyện gì xảy ra?
