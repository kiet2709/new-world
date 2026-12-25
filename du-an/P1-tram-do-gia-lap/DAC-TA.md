# P1 — Trạm đo giả lập

> Chặng 1 · Dự án 1/6 · Mảng mới: **Docker, Git, Python** · Ước lượng ~2–3 tuần
> Cách làm mỗi mốc: [docs/cach-hoc.md](../../docs/cach-hoc.md)

## Hệ cần dựng

```
cảm biến giả (Python) ──MQTT──▶ Mosquitto ──▶ service ghi dữ liệu ──▶ file / volume
                                                                     │
                                                trang web đơn giản ◀─┘
```

Mọi thành phần chạy trong Docker, dựng bằng **một lệnh** `docker compose up`. Không cần phần cứng.

## Mốc

1. **Image cho cảm biến giả.** Tự viết Dockerfile; xếp thứ tự lệnh cho cache; đo kích thước image và thời gian build.
2. **Dữ liệu bền.** Dữ liệu sống sót qua `docker rm` — volume và bind mount, biết khi nào dùng cái nào.
3. **Compose nhiều service.** Cảm biến giả + Mosquitto + service ghi dữ liệu, nói chuyện qua mạng của compose. MQTT ở đây chỉ dùng như công cụ, lý thuyết để P3.
4. **Trang web.** Python đọc dữ liệu đã ghi và hiển thị. Có `logging`, có generator đọc luồng dữ liệu.
5. **Git cho cả dự án.** Làm trên nhánh, cố tình tạo conflict và giải, làm hỏng rồi cứu, PR lên GitHub.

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

## Không làm ở dự án này

Image production (multi-stage, non-root) — để P5 và P6. Lý thuyết MQTT (QoS, LWT) — để P3.
