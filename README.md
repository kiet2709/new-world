# new_world — Lộ trình Kỹ sư Bắc cầu IT↔OT + Edge AI

Repo học tập và là **artifact cuối cùng**: camera → Pi (OpenCV/AI) → Modbus/MQTT/OPC UA → ESP32 → thiết bị, cộng HMI web và app desktop dùng chung một core library.

## Tài liệu trong repo

| File | Vai trò | Khi nào đọc |
|---|---|---|
| [lo-trinh-hoc-nhung-edge-ai.md](lo-trinh-hoc-nhung-edge-ai.md) | **La bàn** — tại sao đi hướng này, nguyên tắc tự quyết | Khi phân vân ngã rẽ, khi mất động lực |
| [LO-TRINH-TUNG-BAI.md](LO-TRINH-TUNG-BAI.md) | **Bản đồ Chặng 1** — 6 dự án P1–P6, kèm chi tiết 64 bài làm danh sách kiểm tra | Mỗi lần bắt đầu một dự án |
| [docs/cach-hoc.md](docs/cach-hoc.md) | **Giao thức học** — vòng lặp một buổi, cách dùng AI | Trước bài đầu tiên, đọc lại mỗi khi thấy trôi |
| [CHANG-2-BAN-DO.md](CHANG-2-BAN-DO.md) | **Bản đồ Chặng 2** — khối A–H, lấp lỗ hổng còn lại | **Khi sắp xong Chặng 1, không phải trước đó** |
| [CHANG-3-BAN-DO.md](CHANG-3-BAN-DO.md) | **Bản đồ Chặng 3** — chuyên gia và đường nghiên cứu: TinyML, 3D vision, PLC/HMI | **Khi sắp xong Chặng 2** |
| [CHANG-4-BAN-DO.md](CHANG-4-BAN-DO.md) | **Bản đồ Chặng 4** — FPGA hoặc Scientific ML, và nền tảng sâu; có phần **chuyển sớm** về Chặng 2–3 | Đọc mục 0 **ngay bây giờ** — nó đổi vị trí vài thứ |
| [docs/dien-tu-toi-thieu.md](docs/dien-tu-toi-thieu.md) | **Điện tử tối thiểu** — tra khi cần | **Chỉ mục "7 quy tắc" trước bài 17**; đọc trọn ở khối C của Chặng 2 |
| [docs/tu-vung.md](docs/tu-vung.md) | **Từ vựng Việt · English · 日本語** — kỷ luật xuyên suốt, ~10 phút mỗi bài | Mỗi bài |

Khi la bàn và bản đồ mâu thuẫn: **la bàn thắng**.

## Cách gọi tên

**CHẶNG** = giai đoạn lớn của sự nghiệp · **DỰ ÁN** = đơn vị làm việc, một hệ hoàn chỉnh gộp nhiều bài · **MỐC** = một bước trong dự án, kết thúc bằng một commit · **KHỐI · BÀI** = cách chia cũ, giữ làm danh sách kiểm tra.

## Bắt đầu

```powershell
.\dev.ps1 up          # bật môi trường (py + cpp)
.\dev.ps1 py          # vào shell Python
.\dev.ps1 cpp         # vào shell C++
.\dev.ps1             # xem toàn bộ lệnh
```

Trên Git Bash / WSL / trên Pi thì dùng `make` thay cho `dev.ps1` (`make help`).

Yêu cầu duy nhất trên máy Windows: **Docker Desktop + Git**. Không cài Python, không cài GCC lên host — toàn bộ toolchain nằm trong container. Đó là chủ ý, không phải tiện tay.

## Môi trường

| Service | Dùng cho | Profile |
|---|---|---|
| `py` | Python 3.12 — pytest, ruff, paho-mqtt, pymodbus | mặc định |
| `cpp` | GCC 12, CMake, Ninja, GDB, valgrind | mặc định |
| `mqtt` | Mosquitto broker (cổng 1883) | `ot` |
| `db` | Postgres 16 (cổng 5432) | `ot` |
| `grafana` | Dashboard (cổng 3000, admin/admin) | `ot` |

Từ Khối 2 trở đi: `.\dev.ps1 up ot`.

## Học theo dự án

Từ 2026-12-25, đơn vị làm việc là **dự án**: mỗi dự án là một hệ hoàn chỉnh từ thiết bị lên giao diện, dự án sau nâng cấp dự án trước. 64 bài trong `lessons/` giữ lại làm **tài liệu tham khảo và danh sách kiểm tra** — dự án chỉ xong khi đạt "Xong khi" của mọi bài nó gộp. Cách học mỗi mốc: [docs/cach-hoc.md](docs/cach-hoc.md).

| Chặng | Dự án | Sợi chỉ chung |
|---|---|---|
| 1 | P1–P6 | Dựng hệ từ giả lập tới production |
| 2 | Q1–Q4, chọn 2–3 | Mỗi dự án là một hướng nghề |
| 3 | S1–S3 | Một băng chuyền, ba lần nâng cấp |
| 4 | F1–F2 **hoặc** M1–M2 | Đào sâu tới câu hỏi chưa ai trả lời |

## Tiến độ Chặng 1 — 6 dự án, ~5.5–6 tháng

Đánh dấu khi xong một dự án. Xong = đạt "Xong khi" của dự án **và** của mọi bài nó gộp, đã commit.

- [x] **Bài 00–01** — Bức tranh tổng thể, Docker: vì sao container tồn tại *(làm theo cách cũ)*
- [ ] **P1** — Trạm đo giả lập: Docker, Git, Python (bài 02–09)
- [ ] **P2** — Lên phần cứng thật: C++, Pi, Linux nhúng (bài 10–22)
- [ ] **P3** — Thêm nút ESP32: FreeRTOS, MQTT, Modbus (bài 23–33)
- [ ] **P4** — HMI điều khiển: C#, Blazor, WPF (bài 50–58)
- [ ] **P5** — Mắt và não: OpenCV, YOLO (bài 34–45)
- [ ] **P6** — Lên production: C++ nâng cao, hardening, CI (bài 46–49, 59–63)

Chi tiết từng dự án: [LO-TRINH-TUNG-BAI.md](LO-TRINH-TUNG-BAI.md), mục "Chặng 1 theo dự án".

## Tiện ích

```bash
bash scripts/scaffold-lessons.sh   # sinh lại thư mục bài từ bảng tra trong LO-TRINH-TUNG-BAI.md
                                   # (chạy lại được, không ghi đè file đã có)
```
