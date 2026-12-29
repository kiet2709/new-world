# P3 — Thêm nút ESP32

> Chặng 1 · Nấc 3/6 của hệ thống · Mảng mới: **ESP32-S3, FreeRTOS, MQTT, Modbus** (+ bản vẽ đấu nối) · Ước lượng ~4–5 tuần + 3 ngày
> Đầu vào: hệ ở nấc P2 (tag `v0.2`) · Cách làm mỗi mốc: [docs/cach-hoc.md](../../../docs/cach-hoc.md)

## Hệ cần dựng

```
ESP32 đọc cảm biến ──MQTT / Modbus TCP / Modbus RTU──▶ gateway trên Pi ──▶ Postgres ──▶ Grafana
                                                             │
                                                             └──▶ OPC UA server (mặt bắc)
```

Pi của P2 thành trung tâm. ESP32 đóng vai **"thiết bị kiểu máy"**. Đây là cây cầu IT↔OT — phần đắt giá nhất của Chặng 1.

**Phần cứng:** ESP32-S3, cảm biến analog hoặc I2C, module RS485 (hai cái nếu muốn nối dây thật), relay.

## Mốc

1. **Toolchain ESP-IDF qua CLI.** Build, flash, monitor không cần IDE vendor. Bỏ hẳn Arduino IDE.
2. **GPIO, ADC, timer.** Đọc volt đúng, hiểu chỗ ADC của ESP32 sai.
3. **FreeRTOS.** Đọc cảm biến và gửi dữ liệu là hai task nói chuyện qua queue.
4. **WiFi + MQTT.** Tự nối lại khi mất sóng; thiết kế topic; QoS; LWT.
5. **Modbus.** ESP32 làm Modbus TCP slave, rồi Modbus RTU qua RS485.
6. **Gateway.** Tag map, chiến lược polling, lưu Postgres, dashboard Grafana.
7. **OPC UA và compose.** OPC UA ở mặt bắc gateway; cả hệ dựng bằng một lệnh compose.
8. **Bản vẽ của chính hệ** *(thêm 2026-12-26, ~3 ngày)*: vẽ sơ đồ đấu nối ESP32, cảm biến, RS485, relay, nguồn bằng **QElectroTech** (miễn phí) theo **ký hiệu IEC 60617** — có đánh số dây, đánh số cầu đấu, ghi màu dây, và một **danh sách I/O** (chân nào, tín hiệu gì, dải đo, đơn vị). Đây là bản vẽ điện công nghiệp đầu tiên; đọc và lập bản vẽ đầy đủ để dành cho khối J ở Chặng 2.

## Đặc tả nghiệm thu

**Hệ chạy:**
- [ ] Một lệnh `docker compose up -d` **trong thư mục `du-an/he-thong/`** dựng cả hệ; `docker kill` bất kỳ service nào → hệ tự hồi phục trong 30 giây
- [ ] Chạy liên tục 24 giờ → biểu đồ Grafana liền mạch; tắt DB 10 phút → dữ liệu vẫn về đủ sau khi bật lại

**ESP32:**
- [ ] Sửa code → build → flash → thấy kết quả dưới 60 giây
- [ ] ADC ra đúng volt đo bằng đồng hồ (sai số dưới 2%); giải thích được vì sao ADC phi tuyến ở hai đầu dải
- [ ] Task gửi bị treo 5 giây → task đọc **vẫn đúng chu kỳ**; giải thích được chọn stack size bao nhiêu và vì sao

**MQTT:**
- [ ] Rút WiFi 2 phút rồi cắm lại → ESP32 tự nối lại, không cần reset
- [ ] Rút điện ESP32 → trong 30 giây có message `offline` (LWT) hiện trên dashboard

**Modbus và OPC UA:**
- [ ] Đọc holding register ra đúng giá trị cảm biến thật; đọc register không tồn tại → nhận đúng exception code
- [ ] Poll qua dây RS485 thật; cố tình sai baudrate → nhận ra triệu chứng; giải thích được vì sao RTU nhạy timing còn TCP thì không
- [ ] Tag map đủ để **người khác** viết gateway mà không cần hỏi bạn
- [ ] UaExpert duyệt được cây thiết bị và đọc giá trị realtime; giải thích được tag Modbus "40001" trở thành cái gì trong OPC UA

**Bản vẽ:**
- [ ] Tháo hết dây, **đấu lại chỉ nhìn bản vẽ** — hệ chạy ngay lần đầu
- [ ] Đưa bản vẽ cho một người khác: họ chỉ ra được dây số mấy nối chân nào, không cần hỏi bạn
- [ ] Danh sách I/O khớp với tag map của gateway, từng dòng một

## Phá thử

- Rút WiFi, rút điện, cắm sai dây RS485, thiếu điện trở đầu cuối 120Ω.
- Gửi lệnh Modbus dồn dập. Tắt broker khi ESP32 đang publish QoS 1.
