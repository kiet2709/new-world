# CHẶNG 1 — Bản đồ: một hệ, sáu nấc

> Bản thực thi của [lo-trinh-hoc-nhung-edge-ai.md](lo-trinh-hoc-nhung-edge-ai.md).
> File kia là **la bàn** (tại sao đi hướng này). File này là **bản đồ** (làm gì, theo thứ tự nào, xong khi nào).
> Khi hai file mâu thuẫn: la bàn thắng.

---

## Cách gọi tên

| Cấp | Nghĩa |
|---|---|
| **CHẶNG** | Giai đoạn lớn của sự nghiệp. Chặng 1 = file này · Chặng 2–4 = `CHANG-N-BAN-DO.md` |
| **DỰ ÁN** | Một hệ hoàn chỉnh từ thiết bị lên giao diện, nằm trong một thư mục của `du-an/`. **Chặng 1 chỉ có một dự án: `du-an/he-thong/`** |
| **NẤC** | Một lần nâng cấp của hệ: P1–P6. Mỗi nấc có một file đặc tả trong `du-an/he-thong/dac-ta/`, xong thì gắn git tag |
| **MỐC** | Một bước trong nấc. Mỗi mốc chạy vòng lặp 7 bước của [docs/cach-hoc.md](docs/cach-hoc.md) và kết thúc bằng một commit |

---

## Học theo dự án — vì sao, và giữ cho nó không hỏng

**Đổi ngày 2026-12-25.** Trước đây Chặng 1 là 64 bài tuần tự, mỗi bài có lý thuyết đọc trước. Đi tuần tự thì các mảng nằm rời nhau — C#, Blazor, WPF nằm một mình ở cuối, chỉ còn là học framework. Bản này bỏ hẳn chia bài: **lao vào dự án thực chiến, cần học gì thì học đúng lúc đó.** Đúng nguyên tắc 1 của la bàn: *học ở giao điểm, không học rời rạc*.

**Kiểu xoắn ốc:** cả Chặng 1 là **một hệ**, lớn dần qua sáu nấc. Mỗi nấc **nâng cấp 1–2 tầng** của hệ — luôn có một thứ chạy được trọn vẹn.

**Đổi ngày 2026-12-28:** trước đó sáu nấc là sáu dự án, mỗi cái một thư mục, dự án sau chép code dự án trước sang. Nhìn vậy thì rời rạc, mà thật ra nó vẫn luôn là một hệ. Giờ gom về một thư mục `du-an/he-thong/`; trạng thái lúc xong mỗi nấc giữ bằng git tag (`v0.1`…`v0.5`, `v1.0.0`) thay vì bằng thư mục riêng. Giống thực tế: hệ ngoài đời được nâng cấp trên cùng một repo.

**Hai quy tắc:**
1. **Mỗi nấc chỉ đưa vào 1–2 mảng mới.** Bốn thứ mới cùng lúc thì khi hỏng không biết hỏng ở đâu.
2. **Nấc chỉ xong khi đạt hết mục "Đặc tả nghiệm thu" trong file đặc tả của nấc.** Danh sách đó gom những tiêu chí quan trọng nhất — kể cả phần chán mà cần (cứu lỗi Git, systemd, bảo mật) mà làm tự nhiên dễ lướt qua. Đạt hết thì gắn tag.

---

## Sáu nấc của hệ

| # | Nấc | Mảng mới | Ước lượng | Đặc tả |
|---|---|---|---|---|
| **P1** | **Trạm đo giả lập** — cảm biến giả, MQTT, lưu trữ, trang web, tất cả trong Docker | Docker, Git, Python | ~2–3 tuần | [DAC-TA](du-an/he-thong/dac-ta/P1-tram-do-gia-lap.md) |
| **P2** | **Lên phần cứng thật** — cảm biến I2C thật trên Pi, tự phục hồi, bản C++ | C++, Pi, Linux nhúng | ~4–5 tuần | [DAC-TA](du-an/he-thong/dac-ta/P2-len-phan-cung-that.md) |
| **P3** | **Thêm nút ESP32** — ESP32 qua MQTT/Modbus tới gateway, Postgres, Grafana, OPC UA | ESP32, FreeRTOS, MQTT, Modbus | ~4–5 tuần | [DAC-TA](du-an/he-thong/dac-ta/P3-nut-esp32.md) |
| **P4** | **HMI điều khiển** — WPF và Blazor chung core library, bật tắt relay trên ESP32 | C#, Blazor, WPF | ~4 tuần | [DAC-TA](du-an/he-thong/dac-ta/P4-hmi-dieu-khien.md) |
| **P5** | **Mắt và não** — camera phát hiện lỗi, ra lệnh ESP32 gạt, kết quả lên HMI | OpenCV, YOLO | ~4–5 tuần | [DAC-TA](du-an/he-thong/dac-ta/P5-mat-va-nao.md) |
| **P6** | **Lên production** — C++ phần nóng, hardening, bảo mật, CI, 72 giờ chạy liên tục | C++ nâng cao, hardening, CI | ~3 tuần | [DAC-TA](du-an/he-thong/dac-ta/P6-len-production.md) |

**HMI (P4) đứng trước vision (P5)** có chủ ý: có chiều điều khiển — bấm nút, relay đóng — chạy ổn trước, tới P5 AI chỉ việc cắm vào.

Ước lượng là cho người bắt đầu từ đầu, 20+ giờ/tuần → tổng **~22–25 tuần** (~5.5–6 tháng). Phần đã biết sẽ đi nhanh hơn.

---

## Cách dùng repo

```
new_world/
├── docker/              # môi trường làm việc chung: Dockerfile Python + C++
├── docker-compose.yml   # chỉ dựng shell py, cpp để làm việc — không phải hệ
├── dev.ps1              # cửa vào trên Windows (chạy trong PowerShell, không phải cmd)
├── Makefile             # bản tương đương khi ở Git Bash / WSL / trên Pi
├── du-an/he-thong/      # MỘT thư mục cho toàn bộ hệ Chặng 1 (xem README trong đó)
│   ├── dac-ta/          #   đặc tả sáu nấc P1–P6: hệ cần dựng, mốc, tiêu chí nghiệm thu
│   ├── NHAT-KY.md       #   BẠN viết — vài dòng mỗi mốc
│   ├── mau/             #   code Claude làm mẫu, mỗi nấc một thư mục (p1/, p2/…)
│   └── ...              #   code, Dockerfile, docker-compose.yml, dữ liệu của hệ
└── docs/                # cách học, từ vựng, điện tử tối thiểu, tài liệu bạn tự viết
```

**Quy tắc thư mục (2026-12-26, sửa 2026-12-28):** mọi file và thư mục thuộc dự án nào thì **tạo và gói gọn trong thư mục của dự án đó** — kể cả Dockerfile, `docker-compose.yml`, file cấu hình, dữ liệu, script. Không rải ra gốc repo. Hệ dựng được bằng lệnh chạy **trong chính thư mục dự án**. Ở Chặng 1, cả sáu nấc là một dự án `du-an/he-thong/`: nấc sau **sửa thẳng vào code đang có**, không chép sang thư mục mới; trạng thái lúc xong mỗi nấc giữ bằng git tag.

---

## Năm kỷ luật xuyên suốt

**1. Mỗi mốc kết thúc bằng một commit.** Không có commit = mốc chưa xong.

**2. So sánh hai ngôn ngữ thì phải trên CÙNG một bài toán**, rồi điền bảng so sánh. Hai ngôn ngữ trên hai bài toán khác nhau = song song rời rạc, vô giá trị.

**3. Phép thử tắt AI nằm sẵn trong mỗi mốc** — bước 4 (làm lại bài mẫu, không nhìn) và bước 5 (đề biến thể) của [docs/cach-hoc.md](docs/cach-hoc.md). Ghi kết quả trung thực:
- *Hiểu từng bước, chỉ gõ chậm* → ổn, luyện thêm.
- *Nhìn mà không hiểu vì sao nó chạy* → quay lại mốc đó. Tín hiệu quan trọng nhất trong cả lộ trình.

**4. Mọi kết luận về hiệu năng phải có SỐ.** Không viết "C++ nhanh hơn". Viết "C++ 0.8ms/lần đọc vs Python 4.2ms, RAM 2MB vs 31MB, trên Pi 4, 10000 lần lặp".

**5. Thuật ngữ mới ghi vào [docs/tu-vung.md](../../docs/tu-vung.md) — Việt · English · 日本語.** Học tên gọi *ngay lúc vừa hiểu khái niệm* rẻ hơn học ngôn ngữ tách rời rất nhiều.

---

## Đầu ra Chặng 1

**Camera → Pi (OpenCV/AI) → Modbus/MQTT/OPC UA → ESP32 → thiết bị**, cộng **HMI web + app desktop dùng chung core library**. Đóng gói Docker, lịch sử Git sạch, CI xanh, có log và số liệu nhiều ngày, tự phục hồi khi mất điện/mạng, xử lý input bẩn thật. Public trên GitHub, README tử tế, video demo.

**Bạn KHÔNG thành** kỹ sư nhúng giỏi hay kỹ sư AI — cả hai cần nhiều năm.

**Bạn thành:** một kỹ sư phần mềm nhiều kinh nghiệm, **chạm được thiết bị, ghép được AI vào hệ thống thật, viết được ứng dụng có giao diện, và hiểu sản xuất.** Xét riêng từng trục thì không đứng đầu trục nào. Xét cả bốn trục cùng lúc thì rất ít người ở Việt Nam đứng được.

**Và nhớ:** sáu nấc cho bạn **năng lực**, không cho bạn **kinh nghiệm**. Thứ chúng không bù được — khách đổi yêu cầu, thiết bị đời 2009 không tài liệu, hệ thống cũ của người khác, sự cố 3 giờ sáng — chỉ có việc thật mới cho. Vì vậy **từ P3 trở đi, bắt đầu nhận một job freelance nhỏ, dù rẻ**, chạy song song. Đừng để nó thành "việc làm sau khi học xong".

---

## Chặng 2

Bản đồ Chặng 2 nằm ở [CHANG-2-BAN-DO.md](CHANG-2-BAN-DO.md): **3 dự án bắt buộc** Q5–Q7 (server Linux, server Windows kèm SCADA, cloud và CI/CD) và **chọn 2–3** trong Q1–Q4, mỗi dự án ứng với một hướng nghề. Mở khi **sắp xong Chặng 1**.
