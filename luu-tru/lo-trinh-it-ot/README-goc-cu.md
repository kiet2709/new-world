# new_world — Lộ trình Kỹ sư Bắc cầu IT↔OT + Edge AI

Repo học tập và là **artifact cuối cùng**: camera → Pi (OpenCV/AI) → Modbus/MQTT/OPC UA → ESP32 → thiết bị, cộng HMI web và app desktop dùng chung một core library.

## Tài liệu trong repo

| File | Vai trò | Khi nào đọc |
|---|---|---|
| [lo-trinh-hoc-nhung-edge-ai.md](lo-trinh-hoc-nhung-edge-ai.md) | **La bàn** — tại sao đi hướng này, nguyên tắc tự quyết | Khi phân vân ngã rẽ, khi mất động lực |
| [CHANG-1-BAN-DO.md](CHANG-1-BAN-DO.md) | **Bản đồ Chặng 1** — một hệ, sáu nấc P1–P6; code và đặc tả nằm trong `du-an/he-thong/` | Mỗi lần bắt đầu một nấc |
| [NHANH-NGHIEN-CUU.md](../../NHANH-NGHIEN-CUU.md) | **Nhánh nghiên cứu và hành trang ra nước ngoài** — 3 trục (phát hiện bất thường 2D→3D, TinyML trên MCU, multi-view geometry), mốc N0–N4, ngôn ngữ, lịch 18 tháng | **Chạy song song từ bây giờ**; thắng khi tranh giờ với các chặng |
| [docs/cach-hoc.md](docs/cach-hoc.md) | **Giao thức học** — vòng lặp một buổi, cách dùng AI | Trước bài đầu tiên, đọc lại mỗi khi thấy trôi |
| [CHANG-2-BAN-DO.md](CHANG-2-BAN-DO.md) | **Bản đồ Chặng 2** — 3 dự án bắt buộc (server Linux, server Windows + SCADA, cloud + CI/CD) và chọn 2–3 trong 4 dự án theo hướng nghề | **Khi sắp xong Chặng 1, không phải trước đó** |
| [CHANG-3-BAN-DO.md](CHANG-3-BAN-DO.md) | **Bản đồ Chặng 3** — chuyên gia và đường nghiên cứu: TinyML, 3D vision, PLC/HMI | **Khi sắp xong Chặng 2** |
| [CHANG-4-BAN-DO.md](CHANG-4-BAN-DO.md) | **Bản đồ Chặng 4** — FPGA hoặc Scientific ML, và nền tảng sâu; có phần **chuyển sớm** về Chặng 2–3 | Đọc mục 0 **ngay bây giờ** — nó đổi vị trí vài thứ |
| [docs/dien-tu-toi-thieu.md](docs/dien-tu-toi-thieu.md) | **Điện tử tối thiểu** — tra khi cần | **Chỉ mục "7 quy tắc" trước khi cắm dây lần đầu (P2)**; đọc trọn ở khối C của Chặng 2 |
| [docs/tu-vung.md](../../docs/tu-vung.md) | **Từ vựng Việt · English · 日本語** — kỷ luật xuyên suốt, vài phút mỗi mốc | Mỗi mốc |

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

Hệ của mỗi dự án dựng bằng `docker compose up` **trong thư mục của dự án đó** (Chặng 1: `du-an/he-thong/`). Compose ở gốc chỉ là môi trường làm việc chung. Lưu ý: `dev.ps1` chạy trong **PowerShell**; trong cmd thì gọi thẳng `docker compose ...`.

## Học theo dự án

Từ 2026-12-25, đơn vị làm việc là **dự án**: mỗi dự án là một hệ hoàn chỉnh từ thiết bị lên giao diện, dự án sau nâng cấp dự án trước. Mỗi dự án có một thư mục trong `du-an/`. Chặng 1 là **một dự án** `du-an/he-thong/` lớn dần qua sáu nấc; mỗi nấc chỉ xong khi đạt hết mục "Đặc tả nghiệm thu" trong file đặc tả của nấc, rồi gắn git tag. Cách học mỗi mốc: [docs/cach-hoc.md](docs/cach-hoc.md).

| Chặng | Dự án | Sợi chỉ chung |
|---|---|---|
| 1 | P1–P6 | Dựng hệ từ giả lập tới production |
| 2 | Q5–Q7 bắt buộc · Q1–Q4 chọn 2–3 | Bắt buộc: dựng server xưởng và đưa hệ lên cloud · Chọn: mỗi dự án là một hướng nghề |
| 3 | S1–S3 | Một băng chuyền, ba lần nâng cấp |
| 4 | F1–F2 **hoặc** M1–M2 | Đào sâu tới câu hỏi chưa ai trả lời |

## Tiến độ Chặng 1 — một hệ, sáu nấc, ~5.5–6 tháng

Đánh dấu khi xong một nấc. Xong = đạt hết "Đặc tả nghiệm thu" trong đặc tả của nấc, đã commit và gắn tag (`v0.1`…`v0.5`, `v1.0.0`).

- [x] **Bài 00–01** — Bức tranh tổng thể, Docker: vì sao container tồn tại *(làm theo cách cũ)*
- [ ] **P1** — Trạm đo giả lập: Docker, Git, Python
- [ ] **P2** — Lên phần cứng thật: C++, Pi, Linux nhúng
- [ ] **P3** — Thêm nút ESP32: FreeRTOS, MQTT, Modbus
- [ ] **P4** — HMI điều khiển: C#, Blazor, WPF
- [ ] **P5** — Mắt và não: OpenCV, YOLO
- [ ] **P6** — Lên production: C++ nâng cao, hardening, CI

Đặc tả từng nấc: [du-an/he-thong/dac-ta/](du-an/he-thong/dac-ta/). Code của hệ: [du-an/he-thong/](du-an/he-thong/). Tổng quan: [CHANG-1-BAN-DO.md](CHANG-1-BAN-DO.md).

