# Hệ thống — Chặng 1

Toàn bộ code của Chặng 1 nằm trong **một thư mục duy nhất** này. Đây là **một hệ**, lớn dần qua sáu nấc P1–P6. Không có sáu dự án rời nhau.

```
camera ──▶ Pi (OpenCV / AI) ──▶ Modbus / MQTT / OPC UA ──▶ ESP32 ──▶ thiết bị
                                         │
                                         └──▶ HMI (Blazor web + WPF desktop)
```

## Sáu nấc

Mỗi nấc nâng cấp hệ của nấc trước, và **xong nấc nào thì gắn tag nấc đó**.

| Nấc | Hệ có thêm gì | Tag khi xong | Đặc tả |
|---|---|---|---|
| **P1** | Cảm biến giả, MQTT, lưu trữ, trang web, tất cả trong Docker | `v0.1` | [P1](dac-ta/P1-tram-do-gia-lap.md) |
| **P2** | Cảm biến I2C thật trên Pi, tự phục hồi, bản C++ | `v0.2` | [P2](dac-ta/P2-len-phan-cung-that.md) |
| **P3** | ESP32 qua MQTT/Modbus, Postgres, Grafana, OPC UA | `v0.3` | [P3](dac-ta/P3-nut-esp32.md) |
| **P4** | HMI Blazor + WPF, bật tắt relay | `v0.4` | [P4](dac-ta/P4-hmi-dieu-khien.md) |
| **P5** | Camera phát hiện lỗi, ra lệnh ESP32 gạt | `v0.5` | [P5](dac-ta/P5-mat-va-nao.md) |
| **P6** | Hardening, bảo mật, CI, chạy liên tục 72 giờ | `v1.0.0` | [P6](dac-ta/P6-len-production.md) |

Sau `v1.0.0`, mỗi lần phát hành đánh phiên bản kiểu `v1.2.0` (P6 mốc 7).

**Gắn tag và xem lại:**
```bash
git tag -a v0.1 -m "P1 xong: tram do gia lap"   # gắn khi đạt hết đặc tả nghiệm thu của nấc
git push origin v0.1
git checkout v0.1        # xem lại hệ đúng như lúc xong P1
git checkout main        # quay về bản mới nhất
```

## Trong thư mục này

```
he-thong/
├── README.md            # file này
├── dac-ta/              # đặc tả sáu nấc: hệ cần dựng, mốc, tiêu chí nghiệm thu
├── NHAT-KY.md           # BẠN viết, vài dòng mỗi mốc
├── mau/                 # code Claude làm mẫu, chia theo phần: p1-phan-1/, p1-phan-2/…
├── docker-compose.yml   # dựng cả hệ bằng một lệnh (có từ P1 phần 2)
└── ...                  # code của hệ, mỗi service một thư mục con, mọc dần theo nấc
```

**Quy tắc:**
- Mọi file của hệ, gồm code, Dockerfile, compose, cấu hình, dữ liệu và script, đều nằm trong `he-thong/`. Không để ra gốc repo.
- Cả hệ dựng bằng lệnh chạy **ngay trong thư mục này**.
- Nấc sau **sửa thẳng vào code đang có**, không chép sang thư mục mới. Muốn xem lại trạng thái cũ thì dùng tag.
- `mau/` chỉ để đọc và so sánh. Phần nào của bản mẫu bạn thấy ổn thì đưa vào hệ. Phần nào bạn muốn tự làm lại thì viết thẳng vào hệ.
