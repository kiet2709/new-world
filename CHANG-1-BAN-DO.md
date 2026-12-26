# CHẶNG 1 — Bản đồ: 6 dự án

> Bản thực thi của [lo-trinh-hoc-nhung-edge-ai.md](lo-trinh-hoc-nhung-edge-ai.md).
> File kia là **la bàn** (tại sao đi hướng này). File này là **bản đồ** (làm gì, theo thứ tự nào, xong khi nào).
> Khi hai file mâu thuẫn: la bàn thắng.

---

## Cách gọi tên

| Cấp | Nghĩa |
|---|---|
| **CHẶNG** | Giai đoạn lớn của sự nghiệp. Chặng 1 = file này · Chặng 2–4 = `CHANG-N-BAN-DO.md` |
| **DỰ ÁN** | Đơn vị làm việc. Một hệ hoàn chỉnh từ thiết bị lên giao diện. Mỗi dự án có một thư mục trong `du-an/` với file **`DAC-TA.md`** |
| **MỐC** | Một bước trong dự án. Mỗi mốc chạy vòng lặp 7 bước của [docs/cach-hoc.md](docs/cach-hoc.md) và kết thúc bằng một commit |

---

## Học theo dự án — vì sao, và giữ cho nó không hỏng

**Đổi ngày 2026-12-25.** Trước đây Chặng 1 là 64 bài tuần tự, mỗi bài có lý thuyết đọc trước. Đi tuần tự thì các mảng nằm rời nhau — C#, Blazor, WPF nằm một mình ở cuối, chỉ còn là học framework. Bản này bỏ hẳn chia bài: **lao vào dự án thực chiến, cần học gì thì học đúng lúc đó.** Đúng nguyên tắc 1 của la bàn: *học ở giao điểm, không học rời rạc*.

**Kiểu xoắn ốc:** mỗi dự án là một hệ hoàn chỉnh. Dự án sau **nâng cấp 1–2 tầng** của dự án trước — luôn có một thứ chạy được trọn vẹn.

**Hai quy tắc:**
1. **Mỗi dự án chỉ đưa vào 1–2 mảng mới.** Bốn thứ mới cùng lúc thì khi hỏng không biết hỏng ở đâu.
2. **Dự án chỉ xong khi đạt hết mục "Đặc tả nghiệm thu" trong `DAC-TA.md`.** Danh sách đó gom những tiêu chí quan trọng nhất — kể cả phần chán mà cần (cứu lỗi Git, systemd, bảo mật) mà dự án tự nhiên dễ lướt qua.

---

## Sáu dự án

| # | Dự án | Mảng mới | Ước lượng | Đặc tả |
|---|---|---|---|---|
| **P1** | **Trạm đo giả lập** — cảm biến giả, MQTT, lưu trữ, trang web, tất cả trong Docker | Docker, Git, Python | ~2–3 tuần | [DAC-TA](du-an/P1-tram-do-gia-lap/DAC-TA.md) |
| **P2** | **Lên phần cứng thật** — cảm biến I2C thật trên Pi, tự phục hồi, bản C++ | C++, Pi, Linux nhúng | ~4–5 tuần | [DAC-TA](du-an/P2-len-phan-cung-that/DAC-TA.md) |
| **P3** | **Thêm nút ESP32** — ESP32 qua MQTT/Modbus tới gateway, Postgres, Grafana, OPC UA | ESP32, FreeRTOS, MQTT, Modbus | ~4–5 tuần | [DAC-TA](du-an/P3-nut-esp32/DAC-TA.md) |
| **P4** | **HMI điều khiển** — WPF và Blazor chung core library, bật tắt relay trên ESP32 | C#, Blazor, WPF | ~4 tuần | [DAC-TA](du-an/P4-hmi-dieu-khien/DAC-TA.md) |
| **P5** | **Mắt và não** — camera phát hiện lỗi, ra lệnh ESP32 gạt, kết quả lên HMI | OpenCV, YOLO | ~4–5 tuần | [DAC-TA](du-an/P5-mat-va-nao/DAC-TA.md) |
| **P6** | **Lên production** — C++ phần nóng, hardening, bảo mật, CI, 72 giờ chạy liên tục | C++ nâng cao, hardening, CI | ~3 tuần | [DAC-TA](du-an/P6-len-production/DAC-TA.md) |

**HMI (P4) đứng trước vision (P5)** có chủ ý: có chiều điều khiển — bấm nút, relay đóng — chạy ổn trước, tới P5 AI chỉ việc cắm vào.

Ước lượng là cho người bắt đầu từ đầu, 20+ giờ/tuần → tổng **~22–25 tuần** (~5.5–6 tháng). Phần đã biết sẽ đi nhanh hơn.

---

## Cách dùng repo

```
new_world/
├── docker/              # môi trường làm việc chung: Dockerfile Python + C++
├── docker-compose.yml   # chỉ dựng shell py, cpp để làm việc — không phải hệ của dự án nào
├── dev.ps1              # cửa vào trên Windows (chạy trong PowerShell, không phải cmd)
├── Makefile             # bản tương đương khi ở Git Bash / WSL / trên Pi
├── du-an/PN-ten-du-an/  # mỗi dự án một thư mục
│   ├── DAC-TA.md        #   đặc tả: hệ cần dựng, mốc, tiêu chí nghiệm thu
│   ├── NHAT-KY.md       #   BẠN viết — vài dòng mỗi mốc
│   ├── mau/             #   code Claude làm mẫu
│   └── ...              #   code, Dockerfile, docker-compose.yml, dữ liệu, ghi chú của dự án
└── docs/                # cách học, từ vựng, điện tử tối thiểu, tài liệu bạn tự viết
```

**Quy tắc thư mục (2026-12-26):** mọi file và thư mục thuộc dự án nào thì **tạo và gói gọn trong `du-an/PN-.../` của dự án đó** — kể cả Dockerfile, `docker-compose.yml`, file cấu hình, dữ liệu, script. Không rải ra gốc repo. Mỗi dự án tự dựng được hệ của nó bằng lệnh chạy **trong chính thư mục dự án**. Dự án sau cần lại thứ của dự án trước thì **chép sang và nâng cấp**, không trỏ ngược sang thư mục cũ — để dự án cũ luôn còn nguyên trạng thái lúc xong.

---

## Năm kỷ luật xuyên suốt

**1. Mỗi mốc kết thúc bằng một commit.** Không có commit = mốc chưa xong.

**2. So sánh hai ngôn ngữ thì phải trên CÙNG một bài toán**, rồi điền bảng so sánh. Hai ngôn ngữ trên hai bài toán khác nhau = song song rời rạc, vô giá trị.

**3. Phép thử tắt AI nằm sẵn trong mỗi mốc** — bước 4 (làm lại bài mẫu, không nhìn) và bước 5 (đề biến thể) của [docs/cach-hoc.md](docs/cach-hoc.md). Ghi kết quả trung thực:
- *Hiểu từng bước, chỉ gõ chậm* → ổn, luyện thêm.
- *Nhìn mà không hiểu vì sao nó chạy* → quay lại mốc đó. Tín hiệu quan trọng nhất trong cả lộ trình.

**4. Mọi kết luận về hiệu năng phải có SỐ.** Không viết "C++ nhanh hơn". Viết "C++ 0.8ms/lần đọc vs Python 4.2ms, RAM 2MB vs 31MB, trên Pi 4, 10000 lần lặp".

**5. Thuật ngữ mới ghi vào [docs/tu-vung.md](docs/tu-vung.md) — Việt · English · 日本語.** Học tên gọi *ngay lúc vừa hiểu khái niệm* rẻ hơn học ngôn ngữ tách rời rất nhiều.

---

## Đầu ra Chặng 1

**Camera → Pi (OpenCV/AI) → Modbus/MQTT/OPC UA → ESP32 → thiết bị**, cộng **HMI web + app desktop dùng chung core library**. Đóng gói Docker, lịch sử Git sạch, CI xanh, có log và số liệu nhiều ngày, tự phục hồi khi mất điện/mạng, xử lý input bẩn thật. Public trên GitHub, README tử tế, video demo.

**Bạn KHÔNG thành** kỹ sư nhúng giỏi hay kỹ sư AI — cả hai cần nhiều năm.

**Bạn thành:** một kỹ sư phần mềm nhiều kinh nghiệm, **chạm được thiết bị, ghép được AI vào hệ thống thật, viết được ứng dụng có giao diện, và hiểu sản xuất.** Xét riêng từng trục thì không đứng đầu trục nào. Xét cả bốn trục cùng lúc thì rất ít người ở Việt Nam đứng được.

**Và nhớ:** 6 dự án cho bạn **năng lực**, không cho bạn **kinh nghiệm**. Thứ chúng không bù được — khách đổi yêu cầu, thiết bị đời 2009 không tài liệu, hệ thống cũ của người khác, sự cố 3 giờ sáng — chỉ có việc thật mới cho. Vì vậy **từ P3 trở đi, bắt đầu nhận một job freelance nhỏ, dù rẻ**, chạy song song. Đừng để nó thành "việc làm sau khi học xong".

---

## Chặng 2

Bản đồ Chặng 2 nằm ở [CHANG-2-BAN-DO.md](CHANG-2-BAN-DO.md): **3 dự án bắt buộc** Q5–Q7 (server Linux, server Windows kèm SCADA, cloud và CI/CD) và **chọn 2–3** trong Q1–Q4, mỗi dự án ứng với một hướng nghề. Mở khi **sắp xong Chặng 1**.
