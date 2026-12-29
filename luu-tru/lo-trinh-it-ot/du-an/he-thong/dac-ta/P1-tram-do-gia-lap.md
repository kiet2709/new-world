# P1 — Trạm đo giả lập

> Chặng 1 · Nấc 1/6 của hệ thống · Mảng mới: **Docker, Git, Python** · Ước lượng ~2–3 tuần
> Cách làm mỗi mốc: [docs/cach-hoc.md](../../../docs/cach-hoc.md)

## Hệ cần dựng

```
cảm biến giả (Python) ──MQTT──▶ Mosquitto ──▶ service ghi dữ liệu ──▶ file / volume
                                                                     │
                                                trang web đơn giản ◀─┘
```

Mọi thành phần chạy trong Docker, dựng bằng **một lệnh** `docker compose up`. Không cần phần cứng.

## Nội dung

**Sửa 2026-12-28:** không chia phần nữa. Bản mẫu làm trọn cả P1 một lượt ở [mau/p1/](../mau/p1/) (đọc `GHI-CHU.md` trong đó trước), bạn học một lần. Bảng dưới chỉ để biết P1 gồm những mảng gì.

| # | Mảng | Hệ chạy được khi có mảng này | Học | Ước lượng (nếu tự làm từ đầu) |
|---|---|---|---|---|
| **1** | **Một cảm biến trong một container** | Cảm biến giả chạy trong Docker, ghi dữ liệu ra file; xoá container, dữ liệu vẫn còn | Dockerfile, layer cache, kích thước image, volume và bind mount, `logging` | ~3–4 buổi |
| **2** | **Ba service nói chuyện với nhau** | Cảm biến → Mosquitto → service ghi dữ liệu, dựng bằng một lệnh compose; qua được các bài phá thử | Compose, mạng giữa container, MQTT ở mức công cụ (lý thuyết để P3), service chịu lỗi | ~3–4 buổi |
| **3** | **Trọn hệ có giao diện** | Thêm trang web; mở trình duyệt thấy số liệu chạy | Generator đọc luồng dữ liệu, bẫy `lst=[]`, ghép web vào compose | ~2–3 buổi |
| **4** | **Làm hỏng rồi cứu bằng Git** | Lịch sử đủ: merge có conflict, revert, squash, tag, PR | Git nâng cao, `reflog` | ~2 buổi |

## Đặc tả nghiệm thu

**Hệ chạy:**
- [ ] `docker compose up` một lệnh là chạy trọn hệ, từ cảm biến tới trang web
- [ ] Xoá hết container rồi dựng lại → dữ liệu cũ vẫn còn

**Docker — hiểu, không chỉ chạy được:**
- [ ] **Đoán đúng trước khi build** 3 lần liên tiếp: *"sửa dòng này thì build lại mất khoảng bao lâu, vì sao"*
- [ ] Ghi lại kích thước image — P5 sẽ ép con số này xuống, cần mốc để so
- [ ] Bảng *"dữ liệu nào sống sót qua `down` / `down -v` / `docker rm`"*, và trả lời không do dự: mất điện máy thì mất gì?

**Git:**
- [ ] Lịch sử có đủ: 1 merge có conflict đã tự giải, 1 revert, 1 nhánh đã squash, 1 tag, 1 PR đã merge
- [ ] Bảng *"tôi lỡ tay X → tôi dùng lệnh Y"*, ít nhất 7 dòng, mỗi dòng đã làm thật (gồm cứu commit bằng `reflog`)

**Python:**
- [ ] Giải thích được vì sao `def f(x, lst=[])` là bug
- [ ] Đọc luồng dữ liệu bằng generator; giải thích được vì sao nó tiết kiệm RAM

## Phá thử

- Kill service ghi dữ liệu giữa chừng — dữ liệu có bị hỏng file không?
- Tắt Mosquitto 1 phút rồi bật lại — cảm biến giả có tự nối lại không?
- Gửi message rác vào topic — service ghi có chết không?

## Không làm ở nấc này

Image production (multi-stage, non-root) — để P5 và P6. Lý thuyết MQTT (QoS, LWT) — để P3.
