# CHẶNG 2 — Bản đồ định hướng

> **Ghi lại dự định, không phải cam kết.** Chặng 1 nằm ở [CHANG-1-BAN-DO.md](CHANG-1-BAN-DO.md).
> Mở file này khi **sắp xong Chặng 1**, không phải trước đó.

---

## Vì sao đây là bản đồ chứ không phải danh sách bài

Bạn chốt: không chờ JD nữa, phủ đầu. Lý do bạn đưa ra — *"JD nó rời rạc, mỗi nơi một ít"* — là quan sát đúng.

Nhưng kết luận cần chỉnh một nửa: **"JD rời rạc" là lý do để CHỌN LỌC, không phải để phủ hết.** Nếu mỗi JD đòi một thứ khác nhau thì phủ hết là bất khả thi, và đuổi theo chúng chính là cách rơi vào "mớ học cho đủ bộ" mà la bàn cảnh báo.

Cái đúng là: phủ đầu những thứ **lặp lại ở gần như mọi JD**, bỏ phần đuôi tản mát.

**Và một cảnh báo thật:** sau 5 tháng của Chặng 1, bạn sẽ là người khác — đã đi phỏng vấn vài chỗ, có thể đã nhận một job freelance, và biết thị trường trả tiền cho cái gì rõ hơn bất kỳ lần dò nào hôm nay. **Bạn-lúc-đó chọn giỏi hơn bạn-lúc-này.** Khi tới nơi, chọn 2–3 khối, đừng làm hết.

Cả gói tám khối A–H ≈ **10–11 tháng** (đã tính F8, khối D mở rộng và khối H mới — bổ sung ngày 2026-12-15). Đó là con số thật, không phải hù.

> **Sửa ngày 2026-12-25 — thêm phần hạ tầng.** Lộ trình trước đó thiếu hẳn: tự dựng server tại xưởng, đưa một hệ lên cloud đi hết vòng đời, CI/CD đầy đủ, và SCADA ở mức làm được việc. Đã thêm:
> - **Khối I (mới):** server tại xưởng, gồm Linux và Windows Server, dựng từ đầu.
> - **Khối E (mở rộng):** E2 triển khai cloud trọn vòng đời, E3 CI/CD đầy đủ.
> - **Khối D (mở rộng):** D5 SCADA sâu.
>
> Ba phần này gom thành **ba dự án bắt buộc Q5–Q7** (≈ 5–6 tháng), vì hướng nghề nào cũng cần. Cộng 2–3 dự án chọn trong Q1–Q4, **Chặng 2 ≈ 11–14 tháng**.
>
> **Ranh giới:** học để **dựng và vận hành chính hệ của mình**, từ thiết bị lên server lên cloud. **Không** thành kỹ sư cloud, DevOps hay quản trị hệ thống làm nghề chính.

---

## Mười khối, xếp theo độ đòn bẩy

| Khối | Nội dung | Bịt lỗ hổng nào | Thời lượng |
|---|---|---|---|
| **C** | **Gỡ lỗi phần cứng**: logic analyzer (~500k–1tr), oscilloscope cơ bản, đọc schematic — **kèm mạch điện tối thiểu**, xem mục dưới | Uy tín phần cứng. **Rẻ nhất, hiệu quả/chi phí cao nhất** | ~2 + 1 tuần |
| **F** | **Machine learning từ gốc** + **dữ liệu và gán nhãn** (chi tiết bên dưới) | "Chỉ biết dùng model có sẵn" · "chưa từng tự làm dataset" | ~13 tuần |
| **A** | **STM32 bare-metal**: thanh ghi, ngắt, DMA, timer, debug ST-Link, RTOS sâu — **đi sau kiến trúc máy tính + hợp ngữ**, xem mục dưới | Lỗ **"nhúng thuần"** — hiện bạn trượt JD đòi bare-metal | ~2 + 6 tuần |
| **B** | **Embedded Linux thật**: Yocto/Buildroot, device tree, u-boot, tự dựng image | Lỗ **"Embedded Linux Engineer"** — ranh giới giữa "biết dùng Pi" và "kỹ sư Linux nhúng" | ~5 tuần |
| **E** | **E0 Cloud nền tảng** → **E1 AWS IoT Core** → **E2 triển khai cloud trọn vòng đời** → **E3 CI/CD đầy đủ** (E2–E3 mới 2026-12-25) | Xuất hiện dày trong JD IoT · "chưa từng tự đưa một hệ lên chạy thật" | ~2 + 3 + 3 + 3 tuần |
| **D** | **Phía OT thật** (mở rộng 2026-12-15, chi tiết bên dưới): PLC qua **CODESYS** trên Pi — ladder **và Structured Text** · SCADA **Ignition** (bản dùng thử đầy đủ chức năng, không tốn license như WinCC) · ISA-95, PackML, quản lý cảnh báo, historian · **D5 SCADA sâu** (mới 2026-12-25) | Uy tín với dân tự động hoá · nói được tiếng của họ khi tích hợp · JD SCADA/HMI ở Việt Nam | ~6 + 3 tuần |
| **I** | **Server tại xưởng** (mới 2026-12-25, chi tiết bên dưới): **Linux server** và **Windows Server** dựng từ đầu — làm tay trước, tự động hoá sau (Ansible, PowerShell) | Lỗ **"chỉ biết chạy trên Pi và laptop"** · nhà máy không cho dữ liệu ra ngoài nên server đặt ngay trong xưởng | ~6 + 6 tuần |
| **J** | **Bản vẽ kỹ thuật** (mới 2026-12-26, chi tiết bên dưới): **bản vẽ điện công nghiệp** (đọc và tự lập bộ bản vẽ), **P&ID**, **bản vẽ cơ khí**, **AutoCAD** và CAD 3D | Dân IT gần như không ai đọc được bản vẽ điện · đọc được là nói chuyện thẳng với kỹ sư điện, cơ khí | ~6 tuần |
| **H** | **Lý thuyết điều khiển** (mới 2026-12-15, chi tiết bên dưới): mô hình hoá, hàm truyền, **PID**, ổn định, điều khiển rời rạc trên vi điều khiển | Lỗ **"không có chữ PID nào trong cả lộ trình"** · nền cho robot (Chặng 3) và Scientific ML (Chặng 4) | ~4 tuần |
| **G** | **Ba nhánh rẽ theo ngành** (chi tiết bên dưới) | Tuỳ ngành | tuỳ |

## Nền tảng chuyển sớm từ Chặng 4 xuống — đọc trước khi lên lịch

Bản phác ban đầu để toán, kiến trúc máy tính, hợp ngữ, mạch điện ở **Chặng 4**. Sai vị trí: chúng không phải phần thưởng sau, mà là **điều kiện để làm tốt chính Chặng 2 này**. Lý do đầy đủ ở [CHANG-4-BAN-DO.md](CHANG-4-BAN-DO.md) mục 0.

Ba mảnh phải chèn vào Chặng 2:

| Chèn vào đâu | Nội dung (bản **vừa đủ**, không phải bản sâu) | Thời lượng |
|---|---|---|
| **Đầu khối C** | Định luật Ohm · phân áp · RC · trở kháng · mức logic và ngưỡng · nhiễu và nối đất · vì sao 3.3V và 5V không nối thẳng được | ~1 tuần |
| **Trước khối A** | Mô hình von Neumann · thanh ghi · phân cấp bộ nhớ và cache · **đọc hiểu ARM assembly do compiler sinh ra** (`-S`, `objdump`) | ~2 tuần |
| **Đầu khối F** | F1 đã có bản tối thiểu (vector/ma trận, đạo hàm, quy tắc chuỗi). **Đủ cho F, chưa đủ cho khối V ở Chặng 3** | trong F1 |

> **Hợp ngữ trước khối A làm khối A nhanh hơn, không chậm đi.** Bare-metal là viết vào thanh ghi; nếu chưa từng thấy CPU thật sự thực hiện lệnh thế nào thì thanh ghi vẫn là con số ma thuật. Đọc được assembly compiler sinh ra là lúc nó hết ma thuật.

Chặng 2 vì vậy dài thêm khoảng **3 tuần** so với ước lượng ban đầu.

## Thứ tự đề xuất: `C → F → H → A → B → E → D`

- **C đầu tiên** vì rẻ nhất mà đổi nhiều nhất — cầm được logic analyzer là đổi hẳn cách gỡ lỗi I2C/Modbus, và dùng ngược lại được cho Chặng 1.
- **F thứ hai** vì nó chữa đúng chỗ bạn thấy mù mờ nhất, **chỉ cần laptop** (làm được cả khi không có thiết bị trong tay), và nâng luôn giá trị của P5 (vision) ở Chặng 1.
- *Ban đầu tôi xếp F cuối cùng vì nghĩ nó "ít cộng dồn". Bạn phản biện đúng: cái cần chữa không phải thiếu kiến thức AI, mà là **cảm giác mù mờ**.*
- **H ngay sau F** vì dùng lại đúng phần toán vừa học ở F1 (đạo hàm), và thực hành trên ESP32 đã có sẵn — không cần mua gì thêm ngoài một động cơ DC có encoder.
- **I, E2–E3, D5 không nằm trong thứ tự chọn này** — chúng là ba dự án bắt buộc Q5–Q7, xem thứ tự ở mục dự án ngay dưới.

---

## Chặng 2 theo dự án — đổi ngày 2026-12-25

Giống Chặng 1: **đơn vị làm việc là dự án**, không phải khối. Các khối bên dưới giữ lại làm **nội dung chi tiết và danh sách kiểm tra**. Vòng lặp mỗi mốc theo [docs/cach-hoc.md](docs/cach-hoc.md).

Mọi dự án đều **nâng cấp chính hệ thống cuối Chặng 1** (camera, Pi, ESP32, HMI) — không bắt đầu lại từ đầu.

Chặng 2 có hai phần: **ba dự án bắt buộc** (hướng nghề nào cũng cần) và **bốn dự án chọn 2–3**. Tổng cả lộ trình khoảng **18 dự án**.

**Phần bắt buộc** (thêm ngày 2026-12-25):

| # | Dự án | Khối gộp vào | Mảng mới | Thời lượng |
|---|---|---|---|---|
| **Q5** | **Server Linux cho xưởng, dựng từ đầu** | I (phần Linux) | Quản trị Linux server, Ansible | ~6–8 tuần |
| **Q6** | **Server Windows cho xưởng, kèm SCADA** | I (phần Windows), D5 | Windows Server, Active Directory, SCADA | ~8–10 tuần |
| **Q7** | **Lên cloud trọn vòng đời, CI/CD đầy đủ** | E0, E2, E3 | Cloud, Terraform, CD nhiều môi trường | ~6–8 tuần |

**Phần chọn 2–3:**

| # | Dự án | Khối gộp vào | Mảng mới | Thời lượng |
|---|---|---|---|---|
| **Q1** | **Nút STM32 viết từ thanh ghi** | C, nền kiến trúc + hợp ngữ, A, (G1) | Mạch điện, logic analyzer, bare-metal | ~11 tuần |
| **Q2** | **Model kiểm lỗi của riêng bạn** | F — **F8 đưa lên đầu**, J4–J5 | Dữ liệu, ML từ gốc, bản vẽ cơ khí | ~15 tuần |
| **Q3** | **Băng chuyền mini có PID và PLC** | H, D1–D4, J1–J3, (G3) | Lý thuyết điều khiển, PLC, bản vẽ điện | ~13 tuần |
| **Q4** | **Gateway công nghiệp đóng gói hoàn chỉnh** | B, E1, (G2) | Embedded Linux thật, AWS IoT | ~9 tuần |

**Mỗi dự án chọn ứng với một hướng nghề — chọn 2–3 theo JD đang gọi bạn:**

| Dự án | Hướng nghề |
|---|---|
| Q1 | Nhúng thuần — JD đòi bare-metal |
| Q2 | AI, vision |
| Q3 | Tự động hoá |
| Q4 | Nền tảng IoT, Embedded Linux |

**Thứ tự trong phần chọn: Q1 → Q2 → Q3 → Q4** — giữ đúng lý do của thứ tự khối ở trên: C rẻ và đổi cách gỡ lỗi ngay; F chỉ cần laptop; H cần toán của F1.

**Xếp phần bắt buộc xen vào thế nào:**
- **Q5 làm ngay đầu Chặng 2.** Nó nối thẳng từ P6 (cùng là Docker, systemd, theo dõi hệ), và sau Q5 bạn tự triển khai được cho khách freelance.
- **Q6 sau Q5.** Đã hiểu IP tĩnh, DNS, tường lửa, backup bên Linux thì làm lại bên Windows nhanh hơn và có cái để so.
- **Q6 trước Q3** (nếu chọn Q3): Q3 dùng lại SCADA đã dựng ở Q6, không học lại từ đầu.
- **Q7 trước Q4** (nếu chọn Q4): Q4 cần nền cloud E0 của Q7.

Một thứ tự hợp lệ nếu làm hết: **Q5 → Q1 → Q6 → Q2 → Q3 → Q7 → Q4**. Đừng dồn Q5–Q7 liền nhau — xen dự án chọn vào giữa để không bị chán, và để JD kịp kéo bạn về hướng nào.

### Q5 — Server Linux cho xưởng, dựng từ đầu

**Hệ:** một máy tính cũ hoặc mini PC làm **server tại xưởng**. Hệ giám sát Chặng 1 (MQTT, Postgres, Grafana, gateway) chuyển từ laptop lên server này. Pi và ESP32 nằm ở vùng mạng thiết bị, server nằm ở vùng mạng văn phòng, giữa hai vùng có tường lửa.

**Mốc gợi ý:** I1 dựng tay, ghi sổ tay → xoá sạch, dựng lại bằng tay theo đúng sổ tay → I2 mạng, chia vùng, VPN → I3 backup, theo dõi, cảnh báo → I4 viết lại thành Ansible.

**Xong khi:** đạt tiêu chí khối I phần Linux — đặc biệt là **xoá sạch máy rồi một lệnh Ansible dựng lại**, dữ liệu khôi phục từ backup.

### Q6 — Server Windows cho xưởng, kèm SCADA

**Hệ:** máy ảo Windows Server (Hyper-V) làm **domain controller** và **server SCADA**. Người vận hành đăng nhập SCADA bằng tài khoản domain. HMI C# của P4 chạy thành Windows Service, bản Blazor chạy trên IIS. SCADA đọc dữ liệu ESP32 qua OPC UA.

**Cùng đề bài với Q5:** "dựng server chạy hệ giám sát cho xưởng" — để cuối dự án viết được **bảng so sánh Linux và Windows** cho cùng từng việc.

**Mốc gợi ý:** I5 cài đặt, Active Directory, DNS/DHCP → I6 dịch vụ, IIS, Remote Desktop an toàn, cập nhật bản vá, backup → I7 làm lại bằng PowerShell → D5 SCADA sâu trên chính server này.

**Xong khi:** đạt tiêu chí khối I phần Windows và D5; có bảng so sánh Linux ↔ Windows trong README.

### Q7 — Lên cloud trọn vòng đời, CI/CD đầy đủ

**Hệ:** đưa phần web (dashboard, API) của hệ giám sát lên cloud, **nối với server tại xưởng** theo kiểu lai (hybrid): dữ liệu gốc vẫn nằm ở xưởng, cloud chỉ nhận phần được phép ra ngoài. Mọi thay đổi đi qua pipeline: dev → staging → production.

**Mốc gợi ý:** E0 cloud nền tảng → E2 dựng tay trên cloud, rồi viết lại bằng Terraform → E3 pipeline đầy đủ, ba môi trường, rollback → nối cloud ↔ server xưởng qua VPN hoặc MQTT bridge → bài diễn tập sự cố.

**Xong khi:** đạt tiêu chí E0, E2, E3 — đặc biệt là **`terraform destroy` rồi `terraform apply` dựng lại cả hệ cloud**, và **rollback production trong dưới 5 phút**.

### Q1 — Nút STM32 viết từ thanh ghi

**Hệ:** thêm một nút STM32 bare-metal vào hệ Chặng 1, cạnh ESP32. Đọc cảm biến bằng I2C **tự viết ở mức thanh ghi**, làm Modbus RTU slave nói chuyện với gateway. Hỏng thì soi bằng logic analyzer, không đoán mò.

**Mốc gợi ý:** mạch điện tối thiểu (đầu khối C) → logic analyzer soi I2C/Modbus của chính hệ Chặng 1 → kiến trúc máy tính + đọc ARM assembly → STM32: GPIO, ngắt, timer, DMA bằng thanh ghi → I2C tự viết → Modbus RTU slave → *(tuỳ chọn)* CAN qua FDCAN của board G4 (G1).

**Xong khi:** nút STM32 chạy trong hệ thật; có ảnh chụp logic analyzer chứng minh một lỗi đã tìm ra bằng đo chứ không bằng đoán — và đạt tiêu chí của khối C, A.

### Q2 — Model kiểm lỗi của riêng bạn

**Hệ:** tự chụp và gán nhãn bộ ảnh từ bài toán đã chọn ở P5 (F8), fine-tune YOLO, **thay model train sẵn trong hệ**. Các bài tự code từ gốc (F1–F7) **đều chạy trên chính bộ ảnh đó** — tự viết CNN bằng NumPy phân loại lỗi, rồi so với YOLO.

**Vì sao F8 lên đầu:** có bộ ảnh của riêng mình trước thì mọi bài "tự code từ gốc" khô khan đều có dữ liệu thật để chạy, thay vì dataset tải về.

**Mốc gợi ý:** J4–J5 đồ gá camera và hộp chiếu sáng (chụp ảnh ổn định trước khi gom dataset) → F8 (chụp, gán nhãn box/mask, chia tập theo lô) → fine-tune YOLO, cắm vào hệ → F1 (gradient descent tay) → F2–F3 (model cổ điển trên đặc trưng trích từ ảnh của bạn, đánh giá đúng cách) → F4 → F5 (MLP NumPy) → F6–F7 (CNN tự viết, MobileNet) → so CNN tự viết với YOLO fine-tune.

**Xong khi:** model fine-tune chạy trong hệ thật, tốt hơn model gốc trên tập test chia theo lô; giải thích được bằng số vì sao CNN tự viết thua hoặc thắng — và đạt tiêu chí của F1–F8, J4–J5.

### Q3 — Băng chuyền mini có PID và PLC

**Hệ:** động cơ có encoder giữ tốc độ bằng PID (H). CODESYS trên Pi đóng vai PLC điều khiển trình tự máy theo PackML (D). Ignition làm SCADA có cảnh báo. Nút dừng khẩn đi đúng đường an toàn (G3). Hệ vision từ Chặng 1 cắm vào băng chuyền này.

**Mốc gợi ý:** J1 đọc bản vẽ điện của một máy thật → J2 **lập bộ bản vẽ điện cho băng chuyền mini trước khi đấu dây** → H1–H3 trong mô phỏng → H4 PID động cơ thật → D1–D2 CODESYS, ladder, Structured Text, PackML → D3 nối CODESYS vào SCADA đã dựng ở Q6 → **D3b panel HMI Weintek bằng giả lập** → D4 ISA-95 → J3 P&ID cho vòng PID → dừng khẩn theo G3 → cập nhật bản vẽ thành bản hoàn công (as-built).

**Xong khi:** bóp trục động cơ, tốc độ giữ được; PLC mềm điều khiển trình tự, SCADA báo cảnh báo đúng; giải thích được vì sao dừng khẩn không đi qua PLC thường — và đạt tiêu chí của khối H, D, J1–J3.

**Không chọn Q2 lẫn Q3?** Khối J vẫn không bỏ: làm riêng J1 và J4 (đọc bản vẽ điện và cơ khí, ~2 tuần) xen vào giữa các dự án khác.

*Q3 là bản nháp của khối P ở Chặng 3: tới đó chỉ cần thay CODESYS bằng PLC thật, băng chuyền mini bằng băng chuyền thật.*

### Q4 — Gateway công nghiệp đóng gói hoàn chỉnh

**Hệ:** tự dựng image Linux cho Pi bằng Yocto hoặc Buildroot, chứa gateway; cập nhật từ xa (OTA); đẩy dữ liệu lên AWS IoT Core; mô hình dữ liệu OPC UA theo chuẩn ngành (G2).

**Mốc gợi ý:** B (Buildroot/Yocto, device tree, u-boot) → OTA → E1 AWS IoT Core (E0 đã có từ Q7) → G2 OPC UA companion specification.

**Xong khi:** flash image tự dựng lên thẻ nhớ mới, Pi tự lên và đẩy dữ liệu lên cloud; cập nhật từ xa không cần cầm thẻ nhớ — và đạt tiêu chí của khối B, E1.

---

# Khối E — Cloud (tách đôi theo đề xuất của bạn)

Lao thẳng vào AWS IoT Core khi chưa biết cloud vận hành thế nào thì sẽ thành gõ theo tutorial rồi quên sạch — đúng cái bệnh mù mờ đang muốn chữa.

| | Nội dung | Thời lượng |
|---|---|---|
| **E0 — Cloud nền tảng** | Cloud thật ra là gì (máy của người khác, nhưng bán theo cách khác) · IaaS/PaaS/SaaS · bốn trụ: compute, storage, network, identity · **IAM và mô hình quyền** (chỗ gây tai nạn nhiều nhất) · một request đi từ trình duyệt tới server qua những chặng nào · **mô hình tính tiền** và cách không bị cháy ví · dựng tay một VM + một bucket + một hàng đợi, rồi xoá sạch | ~2 tuần |
| **E1 — AWS IoT Core** | Provisioning thiết bị, chứng chỉ X.509, device shadow, rules engine, OTA | ~3 tuần |
| **E2 — Triển khai cloud trọn vòng đời** (mới 2026-12-25) | **Dựng tay trước:** máy ảo, mạng riêng (VPC), chỉ mở đúng port, tên miền + HTTPS · database của cloud, lưu file lên object storage (S3) · IAM theo nguyên tắc quyền tối thiểu · log, chỉ số, cảnh báo khi hỏng **và cảnh báo tiền** · backup và thử khôi phục thật · dọn sạch khi không dùng. **Sau đó viết lại bằng Terraform**, quản lý trạng thái (state) cho đúng | ~3 tuần |
| **E3 — CI/CD đầy đủ** (mới 2026-12-25) | Push → lint → test → build image → **quét lỗ hổng** → gắn phiên bản (semver) · ba môi trường **dev, staging, production**, lên production phải bấm duyệt · **rollback một lệnh** · secrets nằm trong kho bí mật, không trong code · **migration database** có kiểm soát · deploy cả lên cloud lẫn server xưởng (Q5) từ cùng một pipeline | ~3 tuần |

E0 **không** học riêng cho AWS — học khái niệm, vì Azure/GCP đổi tên nhưng cùng mô hình.

**Mức của E2–E3: đủ để tự triển khai và vận hành hệ của mình**, không phải mức kỹ sư cloud. **Không đụng:** thiết kế cho hàng triệu người dùng, Kubernetes mức chuyên gia, chứng chỉ cloud, tối ưu chi phí ở quy mô lớn.

**Xong khi (E2–E3):**
- `terraform destroy` rồi `terraform apply` dựng lại cả hệ cloud, không cần vào giao diện web lần nào
- Cố tình đẩy một bản lỗi lên production → phát hiện qua cảnh báo → **rollback trong dưới 5 phút**, có ghi lại thời gian thật
- Một migration database chạy trên staging trước, rồi mới lên production, không mất dòng dữ liệu nào
- Hoá đơn tháng có con số, và có cảnh báo khi vượt ngưỡng tự đặt
- Có bản **post-mortem** một trang cho sự cố đã diễn tập: chuyện gì xảy ra, phát hiện thế nào, sửa thế nào, lần sau chặn thế nào

---

# Khối F — Machine learning từ gốc

*Thiết kế của bạn, tôi tinh chỉnh. Nguyên tắc xuyên suốt: **tự code bằng NumPy trước, rồi mới dùng thư viện, rồi giải thích chênh lệch.** Đây là cách duy nhất diệt được cảm giác mù mờ.*

| | Nội dung | Thời lượng |
|---|---|---|
| **F1** | **Nền:** vector/ma trận · đạo hàm và **quy tắc chuỗi** · **gradient descent tính tay trên giấy 3 vòng lặp** · MSE và cross-entropy, và **vì sao lại là hai hàm đó** chứ không phải hàm khác | ~1 tuần |
| **F2** | **Học có giám sát, tự code:** linear regression → logistic regression → **decision tree** (phải có trước random forest) → random forest → kNN. Mỗi cái: tự code → so với scikit-learn → **giải thích chênh lệch nếu có** | ~2.5 tuần |
| **F3** | **Đánh giá:** chia train/val/test đúng cách · **cross-validation** · confusion matrix, precision/recall/F1, ROC-AUC · overfitting/underfitting, bias-variance · regularization L1/L2 · **chuẩn hoá đặc trưng** và vì sao thiếu nó là model gãy | ~1 tuần |
| **F4** | **Không giám sát + tối ưu:** k-means (tự code, cả cách chọn k) · PCA · **genetic algorithm** | ~1.5 tuần |
| **F5** | **MLP:** tự code mạng 2 lớp bằng NumPy thuần · **lan truyền ngược tính tay trên giấy cho mạng 2-2-1** | ~2 tuần |
| **F6** | **CNN:** **tích chập một cửa sổ tính tay** · công thức kích thước đầu ra `(W − K + 2P)/S + 1` · **đếm tham số từng lớp** · trường tiếp nhận · pooling · ước lượng FLOPs | ~2 tuần |
| **F7** | **MobileNet:** **tự tính tỉ lệ giảm tham số và FLOPs của depthwise separable conv so với conv thường** | ~1 tuần |
| **F8** | **Dữ liệu và gán nhãn — mức làm được việc:** tự chụp 150–300 ảnh cho bài toán đã chọn ở P5 của Chặng 1 · dựng **Label Studio hoặc CVAT trong Docker** · gán **box** (detection) và **mask** (segmentation) · viết **hướng dẫn gán nhãn một trang**, một tuần sau tự gán lại 30 ảnh để đo độ nhất quán của chính mình · chia train/val/test **theo lô hoặc ngày chụp, không theo từng ảnh** · **fine-tune YOLO detect và YOLO-seg** · so với model gốc trên cùng tập test | ~2 tuần |

**Ghi chú quan trọng:**

**F1 là nền của cả khối.** Gradient descent là động cơ nằm dưới linear regression, logistic regression **và** MLP. Tính tay nó một lần là gỡ mù mờ cho cả ba.

**F3 quan trọng ngang phần thuật toán.** Người biết train mà không biết đánh giá thì tự lừa mình mà không biết.

**Genetic algorithm đặt đúng chỗ:** nó **không cùng họ** với mấy thuật toán trên. Nó là phương pháp **tối ưu/tìm kiếm**, không phải bộ phân loại. Vẫn nên học, nhưng dùng để **dò siêu tham số** hoặc **chọn đặc trưng**. Hiểu sai chỗ này là một kiểu mù mờ khác.

**F5 là bài gỡ mù mờ mạnh nhất cả khối.** Làm được lan truyền ngược bằng tay thì deep learning hết huyền bí vĩnh viễn.

**F7 khép vòng về Chặng 1.** Tỉ lệ giảm tham số của depthwise separable conv chính là **lý do MobileNet tồn tại**. Sau bài này bạn giải thích được vì sao model chạy nổi trên Pi, và INT8 thật ra đang đổi cái gì.

**F8 là phía dữ liệu — thứ F1–F7 không đụng tới.** F1–F7 dạy hiểu model từ gốc; F8 dạy model lấy dữ liệu ở đâu ra. Bổ sung ngày 2026-12-15, vì cả bốn chặng trước đó không có bài nào về gán nhãn, mask hay fine-tune:
- **Vì sao cần:** YOLO train sẵn chỉ biết khoảng 80 loại vật thông dụng — nó không biết "chai thiếu nắp". Phần lớn bài toán vision nhà máy (bài toán đã chọn ở P5) không giải được nếu chưa tự gán nhãn và fine-tune. Ngoài đời, vision nhà máy tốn công nhất ở dữ liệu, không phải ở model.
- **Box hay mask:** box đủ khi chỉ cần biết *có hay không, ở đâu*. Mask cần khi phải biết *hình dạng hoặc diện tích* — vết xước dài bao nhiêu, nhãn dán lệch bao nhiêu. Mask tốn công gán gấp nhiều lần box, nên chỉ dùng khi bài toán đòi.
- **Chất lượng nhãn là trần của model.** Nhãn không nhất quán thì model tốt mấy cũng không vượt qua được. Phép tự gán lại 30 ảnh sau một tuần cho bạn con số thật về độ nhất quán của chính mình.
- **Chia tập theo lô, không theo ảnh:** cùng một sản phẩm chụp nhiều góc mà rơi vào cả train lẫn test thì điểm số đẹp giả — đây là rò rỉ dữ liệu, nối thẳng với F3.
- **Mức độ:** dùng thành thạo công cụ, hiểu chất lượng nhãn. **Không đụng:** tự viết công cụ gán nhãn, active learning, quy trình nhiều người gán. Công cụ gán tự động (kiểu SAM) chỉ thử cho biết, không phụ thuộc.
- **Xong khi:** nói được model fine-tune sai ở **loại ảnh nào** và vì sao, trên tập test chia theo lô; và giải thích được bài toán của mình cần box hay mask, bằng lý do chứ không bằng cảm giác.

F8 cũng là đầu vào cho Chặng 3: khối T (TinyML) và khối V (3D vision) đều cần dataset tự làm từ bài toán thật.

---

# Khối D — Phía OT thật (mở rộng ngày 2026-12-15)

*Bản cũ chỉ có "đọc hiểu ladder + Ignition". Mở rộng vì bạn chốt **mở rộng ngành nghề sang tự động hoá** — xem điều khoản sửa ở la bàn mục 7. Ranh giới vẫn giữ: hiểu và tích hợp, không làm tủ điện và hiện trường.*

| | Nội dung | Thời lượng |
|---|---|---|
| **D1** | **CODESYS trên Pi** — PLC mềm miễn phí, đúng chuẩn IEC 61131-3. **Scan cycle** và vì sao nó khác vòng lặp phần mềm thường · **ladder** (contact, coil, timer, counter, latch) | ~1.5 tuần |
| **D2** | **Structured Text** — ngôn ngữ PLC gần lập trình nhất, đúng thế mạnh của bạn. Viết lại logic D1 bằng ST, so hai cách · máy trạng thái **PackML** cho một máy đóng gói giả lập | ~1.5 tuần |
| **D3** | **SCADA Ignition:** tag, màn hình, **quản lý cảnh báo** (ưu tiên, xác nhận, vì sao 500 cảnh báo một ca là hệ thống hỏng) · **historian** · nối Ignition ↔ CODESYS ↔ ESP32 qua Modbus/OPC UA | ~2 tuần (~0.5 tuần nếu đã làm Q6) |
| **D3b** | **Panel HMI đứng máy, bằng giả lập** (thêm 2026-12-25): **EasyBuilder Pro của Weintek** — miễn phí, có bộ giả lập chạy trên laptop · vẽ màn hình, gán tag, cảnh báo, công thức (recipe) · nối Modbus TCP với CODESYS · thiết kế cho cảm ứng: nút to, ít chữ, thao tác nguy hiểm phải xác nhận | ~2–3 ngày |
| **D4** | **ISA-95** — các tầng từ cảm biến lên SCADA, MES, ERP; hệ của bạn nằm tầng nào, dữ liệu đi lên tới đâu thì đổi chủ | ~1 tuần |
| **D5** | **SCADA sâu** (mới 2026-12-25, nằm trong Q6 — bắt buộc): Ignition cài trên **Windows Server** · đăng nhập bằng tài khoản **Active Directory**, phân quyền theo group (ai được xem, ai được bấm) · màn hình theo **ISA-101** (nền xám, chỉ tô màu khi bất thường) · cảnh báo theo **ISA-18.2** (ưu tiên, xác nhận, tạm ẩn có thời hạn, đo số cảnh báo mỗi giờ) · script và **báo cáo ca, báo cáo ngày** · historian, đẩy dữ liệu sang database cho tầng MES · backup và khôi phục cấu hình SCADA · *(tuỳ chọn)* dự phòng hai server, một chết máy kia chạy | ~3 tuần |

**Vì sao D5 tách khỏi D3 và thành bắt buộc:** D3 nằm trong Q3, mà Q3 là dự án chọn — bỏ Q3 thì gần như không học SCADA. Trong khi JD SCADA/HMI ở Việt Nam ghi thẳng *"WinCC, InTouch, ATSCADA, C#"* — đúng chân dung của bạn. D5 đi cùng Windows Server vì **SCADA trong nhà máy thường chạy trên Windows Server**, đăng nhập bằng tài khoản domain. Làm Q6 rồi thì D3 trong Q3 chỉ còn là nối CODESYS vào SCADA có sẵn.

**Xong khi (D5):** một người vận hành đăng nhập bằng tài khoản domain chỉ xem được, không bấm được; một ca chạy giả lập ra báo cáo ca tự động; xoá cấu hình SCADA rồi khôi phục từ backup; và giải thích được vì sao màn hình xám tốt hơn màn hình nhiều màu.

**Vì sao Weintek:** panel HMI chuyên dụng là loại gặp **nhiều nhất** ngoài xưởng — gần như máy nào cũng có một cái gắn trên tủ điện — và Weintek là hãng phổ biến nhất ở xưởng, nhà chế tạo máy vừa và nhỏ ở Việt Nam. Dòng cMT nói được Modbus, MQTT, OPC UA, nên cắm thẳng được vào hệ của bạn.

**Mua panel thật: tuỳ hứng, không bắt buộc.** Giả lập đủ cho khoảng 90% phần học. Khi có hứng, có tiền, hoặc gặp hàng cũ trôi nổi giá rẻ thì mua một cái về vọc (đấu nguồn 24V, nạp project, bấm thật). Đi hướng nhà máy đa quốc gia thì panel Siemens KTP đã có sẵn ở Chặng 3, S1.

**Không mua PLC thật ở khối này.** CODESYS cho đúng tư duy PLC mà không tốn tiền phần cứng; tới khối P của Chặng 3 cầm Siemens thật thì chỉ còn học giao diện TIA Portal, không phải học lại tư duy.

**Xong khi:** một dây chuyền giả lập chạy trên CODESYS, hiển thị và báo cảnh báo trên Ignition, nhận dữ liệu từ ESP32 thật — và giải thích được dữ liệu đi qua những tầng ISA-95 nào.

---

# Khối H — Lý thuyết điều khiển (mới, ngày 2026-12-15)

*Lý do thêm: cả lộ trình trước đó không có chữ PID nào, trong khi băng chuyền, động cơ, nhiệt độ — chỗ nào trong nhà máy cũng là bài toán điều khiển. Đây cũng là nền chung cho phần robot ở Chặng 3 và Scientific ML ở Chặng 4: cả hai đều nói bằng phương trình vi phân.*

| | Nội dung | Thời lượng |
|---|---|---|
| **H1** | **Mô hình hoá:** hệ động lực là gì · phương trình vi phân bậc 1–2 cho động cơ DC và hệ nhiệt · đáp ứng bậc thang · hằng số thời gian | ~1 tuần |
| **H2** | **Hàm truyền và ổn định** ở mức dùng được: Laplace như một công cụ, cực và zero, vì sao hệ dao động hoặc mất ổn định · mô phỏng bằng Python (`scipy.signal` hoặc `python-control`) | ~1 tuần |
| **H3** | **PID:** vai trò từng thành phần · **chỉnh tay trên giấy và trong mô phỏng** · bão hoà tích phân (anti-windup) · nhiễu ở thành phần vi phân | ~1 tuần |
| **H4** | **Điều khiển rời rạc trên ESP32:** chu kỳ lấy mẫu và vì sao nó phải **đều** (nối về FreeRTOS ở Chặng 1) · PID điều tốc động cơ DC có encoder · đo đáp ứng thật, so với mô phỏng | ~1 tuần |

**Không đụng ở khối này:** điều khiển tối ưu, MPC, điều khiển bền vững, không gian trạng thái sâu. Đó là chuyên ngành riêng — chỉ mở khi công việc thật đòi.

**Xong khi:** động cơ thật giữ tốc độ khi bạn bóp trục bằng tay; có đồ thị đáp ứng thật chồng lên mô phỏng, và giải thích được vì sao hai đường lệch nhau ở đâu.

---

# Khối I — Server tại xưởng (mới, ngày 2026-12-25)

*Lý do thêm: cả lộ trình trước đó chỉ chạy hệ trên laptop và Pi. Nhưng nhà máy thường **không cho dữ liệu ra Internet**, và mất mạng thì dây chuyền không được dừng — nên kiến trúc thật là **thiết bị → edge (Pi) → server tại xưởng → cloud (tuỳ chọn)**. Người dựng và vận hành được tầng server đó là đúng chân dung bắc cầu IT↔OT.*

**Quy tắc xuyên suốt: làm tay trước, tự động hoá sau.**
1. Làm tay, gõ từng lệnh (hoặc bấm từng bước trên giao diện), **ghi vào sổ tay** `docs/server-dung-tay.md`.
2. Xoá sạch, dựng lại **chỉ nhìn sổ tay**. Thiếu bước nào là sổ tay sai — sửa sổ tay.
3. Lúc đó mới viết lại thành script (Ansible bên Linux, PowerShell bên Windows).

Dùng công cụ tự động ngay từ đầu thì khi nó lỗi, bạn không biết lỗi ở đâu.

## Phần Linux (Q5)

| | Nội dung | Thời lượng |
|---|---|---|
| **I1** | **Dựng tay:** cài Ubuntu Server lên máy thật, chia ổ đĩa *(tuỳ chọn RAID 1)* · user, sudo, **SSH bằng khoá, tắt đăng nhập root và mật khẩu** · systemd chạy dịch vụ, Docker · cập nhật bản vá tự động, fail2ban · đọc log bằng `journalctl` | ~1.5 tuần |
| **I2** | **Mạng:** IP tĩnh · DNS nội bộ · **chia vùng IT và OT** (VLAN, hoặc hai card mạng nếu switch không hỗ trợ) · tường lửa ufw/nftables, **chặn hết rồi mở từng port** · reverse proxy nginx + HTTPS bằng chứng chỉ nội bộ · VPN WireGuard để vào xưởng từ xa | ~1.5 tuần |
| **I3** | **Vận hành:** backup tự động, **một bản để ở nơi khác**, và **thử khôi phục thật** · Prometheus + Grafana theo dõi CPU, RAM, ổ đĩa, container · cảnh báo ổ sắp đầy, dịch vụ chết · mất điện bật lại thì mọi thứ tự lên · **runbook** "hỏng X thì làm Y" | ~1.5 tuần |
| **I4** | **Ansible:** viết lại I1–I3 thành playbook · chạy lại lần hai không đổi gì (idempotent) · *(tuỳ chọn)* k3s để quản lý nhiều Pi như một cụm | ~1.5 tuần |

**Xong khi (Linux):**
- Sổ tay dựng tay đủ để dựng lại máy mà không tra Google lần nào
- **Xoá sạch ổ, một lệnh Ansible dựng lại**, dữ liệu khôi phục từ backup, hệ giám sát chạy lại như cũ
- Từ vùng OT không vào được SSH của server; từ ngoài Internet chỉ vào được qua VPN — có lệnh thử chứng minh
- Rút điện server giữa chừng → cắm lại → hệ tự lên, không ai phải đăng nhập vào sửa

## Phần Windows (Q6)

| | Nội dung | Thời lượng |
|---|---|---|
| **I5** | **Cài đặt và domain:** Windows Server trên **Hyper-V** (bản dùng thử 180 ngày là đủ học) · IP tĩnh · **Active Directory**: domain, user, group, OU · cho một máy Windows khác **join domain** · DNS và DHCP trên Windows Server · **Group Policy** cơ bản (ép mật khẩu, khoá màn hình, chặn USB) | ~2 tuần |
| **I6** | **Dịch vụ và vận hành:** Windows Firewall mở đúng port (Modbus, OPC UA, HTTPS) · app C# của P4 chạy thành **Windows Service** · Blazor trên **IIS** + HTTPS · **Remote Desktop chỉ qua VPN**, không mở thẳng ra Internet · cập nhật bản vá **theo lịch bảo trì** (dây chuyền đang chạy thì không tự khởi động lại) · Windows Server Backup + thử khôi phục · đọc **Event Viewer** khi dịch vụ chết | ~2 tuần |
| **I7** | **PowerShell:** viết lại các bước I5–I6 thành script — tạo user, group, cài role, cấu hình firewall · *(tuỳ chọn)* dùng lại Ansible của Q5 để quản lý luôn máy Windows | ~1 tuần |

**Xong khi (Windows):**
- Một máy mới join domain thì tự nhận Group Policy, user domain đăng nhập được
- Khởi động lại server → app C# và trang Blazor tự chạy, không ai đăng nhập
- Xoá máy ảo, dựng lại bằng script PowerShell + backup
- **Bảng so sánh Linux ↔ Windows** cho cùng từng việc (tạo user, mở port, chạy dịch vụ, backup, đọc log, cập nhật) nằm trong README

**Không đụng ở khối I:** Exchange, SCCM, Azure AD/Entra chuyên sâu, ảo hoá doanh nghiệp (VMware, Proxmox cụm nhiều máy), SAN/NAS doanh nghiệp, chứng chỉ quản trị hệ thống. Mức nhắm tới là **quản trị server cho một xưởng nhỏ**, không phải trung tâm dữ liệu.

**Phần cứng:** một máy tính cũ hoặc mini PC (RAM ≥ 16GB để chạy được cả máy ảo Windows Server). Laptop hiện tại tạm dùng được cho phần Windows nếu bật Hyper-V.

---

# Khối J — Bản vẽ kỹ thuật (mới, ngày 2026-12-26)

*Lý do thêm: một buổi phỏng vấn thật đã hỏi tới. Dân IT gần như không ai đọc được bản vẽ điện, trong khi mọi máy trong nhà máy đều đi kèm một bộ bản vẽ — muốn biết cảm biến đấu vào chân nào của PLC, tín hiệu lấy ở đâu, gắn camera vào chỗ nào, đều phải mở bản vẽ. Đọc được là nói chuyện thẳng với kỹ sư điện và cơ khí, không cần người phiên dịch.*

**Mức nhắm tới — sâu nhất mà vẫn trong vai người bắc cầu:** **đọc thành thạo bản vẽ của người khác**, và **tự lập được bộ bản vẽ đầy đủ cho chính hệ của mình** (đủ để thợ đấu dây hoặc xưởng cơ khí làm theo mà không cần hỏi). Sâu hơn nữa là sang nghề kỹ sư thiết kế điện hoặc thiết kế máy — xem mục "Không đụng".

## Phần điện (Q3)

| | Nội dung | Thời lượng |
|---|---|---|
| **J1** | **Đọc bản vẽ điện công nghiệp:** ký hiệu **IEC 60617** (và nhận ra kiểu Mỹ ANSI/NEMA, kiểu Nhật JIS khi gặp) · **cấu trúc một bộ bản vẽ**: trang bìa, mục lục, cấp nguồn, **mạch động lực**, **mạch điều khiển**, I/O PLC, đấu nối cầu đấu, bố trí tủ, danh sách cáp, BOM · **tham chiếu chéo** giữa các trang (cuộn hút relay ở trang 5, tiếp điểm ở trang 12) · đánh số dây · **định danh thiết bị theo IEC 81346** (`=A1+K1-K3`) · đọc mạch tự giữ, khởi động sao–tam giác, đảo chiều động cơ, mạch dừng khẩn · **ladder sinh ra từ chính sơ đồ relay** — đọc được cái này thì ladder ở D1 tự nhiên hiểu. **Bài tập:** lấy một bộ bản vẽ máy thật (bản mẫu của hãng, tài liệu máy cũ), **truy một tín hiệu từ cảm biến ngoài hiện trường tới tận ô nhớ trong PLC** | ~1.5 tuần |
| **J2** | **Lập bộ bản vẽ điện cho băng chuyền mini:** cấp nguồn 24V (bộ nguồn, cầu chì, CB), động cơ và driver, cảm biến, **mạch dừng khẩn đi ngoài PLC** (nối G3), I/O của CODESYS, cầu đấu, BOM · chọn tiết diện dây, cầu chì ở mức cơ bản và **ghi lý do chọn** · vẽ **trước khi đấu**, đấu xong **cập nhật thành bản hoàn công** · công cụ: **QElectroTech** (miễn phí) để làm hằng ngày; thử **EPLAN** (bản Education nếu đủ điều kiện) hoặc **AutoCAD Electrical** (bản dùng thử 30 ngày) cho biết — hai cái tên này là cái JD hay ghi | ~2 tuần |
| **J3** | **P&ID và ký hiệu đo lường ISA-5.1:** đọc mã thiết bị (`TT-101` cảm biến nhiệt, `FIC-201` bộ điều khiển lưu lượng, `PV` van) · **vòng điều khiển trên P&ID** — chính là vòng PID của khối H vẽ theo kiểu nhà máy · loop diagram · đọc P&ID một nhà máy nước hoặc thực phẩm mẫu · vẽ P&ID cho hệ nhiệt hoặc bồn giả lập của bạn | ~1 tuần |

## Phần cơ khí (Q2)

| | Nội dung | Thời lượng |
|---|---|---|
| **J4** | **Đọc bản vẽ cơ khí:** hình chiếu, **góc chiếu thứ nhất (Việt Nam, châu Âu, TCVN/ISO) và góc chiếu thứ ba (Mỹ)** — nhầm hai cái là lắp ngược · mặt cắt, hình trích · kích thước, **dung sai và lắp ghép** (`Ø10 H7/g6` nghĩa là gì) · độ nhám bề mặt · **GD&T cơ bản** (độ phẳng, độ vuông góc, vị trí) · bản vẽ lắp và bảng kê chi tiết · **bài tập:** đọc bản vẽ lắp một cụm băng chuyền, chỉ ra chỗ gắn cảm biến và camera | ~1 tuần |
| **J5** | **AutoCAD và CAD 3D:** **AutoCAD 2D** — lệnh cơ bản, layer, block, kích thước, **in đúng tỉ lệ**, mở và đánh dấu sửa (markup) file DWG khách gửi; luyện bằng bản dùng thử, hằng ngày dùng LibreCAD hoặc DraftSight cho đỡ tốn license · **CAD 3D** bằng **Fusion 360** (cá nhân miễn phí) hoặc FreeCAD — vẽ **đồ gá camera và hộp chiếu sáng** cho bài toán kiểm lỗi, xuất bản vẽ 2D có kích thước và dung sai, in 3D hoặc thuê cắt CNC/mica · nâng cấp từ đồ gá ở P5 | ~1.5 tuần |

**Không đụng ở khối J:** thiết kế tủ điện làm nghề, tính ngắn mạch và phối hợp bảo vệ theo tiêu chuẩn, thiết kế cấp điện nhà xưởng, thi công đi dây hiện trường; thiết kế máy cơ khí (tính bền, động học cơ cấu, chọn vật liệu). Đó là nghề của kỹ sư điện và kỹ sư cơ khí — bạn đọc được bản vẽ của họ và vẽ đúng phần của mình, **không thay họ**.

**Xong khi (J):**
- Truy được một tín hiệu bất kỳ trong một bộ bản vẽ máy lạ, từ cảm biến tới PLC, **dưới 10 phút**
- Bộ bản vẽ băng chuyền mini đủ để **một người khác đấu lại từ đầu** mà không hỏi bạn câu nào; bản hoàn công khớp với thực tế
- Đọc một P&ID mẫu và nói được mỗi vòng điều khiển đo gì, điều khiển cái gì, bằng thiết bị nào
- Bản vẽ đồ gá đủ để xưởng cơ khí gia công đúng; gá xong, camera đúng vị trí đã tính

---

# Khối G — Ba nhánh rẽ theo ngành

## G1 — CAN bus / CANopen

**Là gì:** bus nối tiếp Bosch làm ra năm 1986 cho xe hơi. Khác Modbus căn bản: Modbus có **chủ–tớ**, CAN thì **mọi node đều nói được**, và thông điệp không có địa chỉ người nhận — nó có **ID**, ai quan tâm thì nghe.

**Điều làm CAN đặc biệt:** khi hai node cùng phát, chúng **giành quyền theo từng bit mà không phá hỏng khung tin** — node có ID nhỏ hơn thắng, node kia tự lùi và phát lại. Nhờ vậy CAN **đoán trước được thời gian** ngay cả khi bus đông. Nó còn tự cô lập node hỏng (bus-off).

**Gặp ở đâu:** ô tô (thống trị) · máy nông nghiệp/công trình (J1939) · **CANopen** trong servo, điều khiển chuyển động, thiết bị y tế.

**Học ở đâu — STM32 làm node chính, ESP32 làm node phụ:**

```
   STM32 (bare-metal, tự tính bit timing)
        │
   ─────┴──────── CAN_H / CAN_L ────────┬─────
        │                               │
   transceiver                     transceiver
   SN65HVD230                      SN65HVD230
                                        │
                              ESP32-S3 (driver TWAI)
```

Vì sao chia thế:

1. **Bit timing** — lý do quan trọng nhất. ESP-IDF cho bạn chọn cấu hình dựng sẵn (`TWAI_TIMING_CONFIG_500KBITS()`), **giấu mất đúng thứ quan trọng nhất**. Trên STM32 bạn tự tính `prescaler`, `BS1`, `BS2`, `SJW` và tự đặt **điểm lấy mẫu**. 90% ca "bus không chạy" ngoài đời là do bit timing lệch hoặc sample point sai so với độ trễ lan truyền.
2. **CAN FD** — ESP32-S3 chỉ có CAN cổ điển. STM32 dòng mới có **FDCAN** (payload 64 byte, pha dữ liệu nhanh hơn). Ô tô đang chuyển sang FD.
3. **Cần ≥2 node** mới thấy giành quyền ưu tiên. Hai hãng khác nhau nói chuyện với nhau — tương thích là vấn đề thật của CAN.
4. Đúng kỷ luật `SO-SÁNH`: **driver mức cao (TWAI) vs thanh ghi mức thấp (bxCAN/FDCAN)**, cùng bus, cùng bài toán.

**Và đây là chỗ Khối C trả lãi:** cắm logic analyzer vào chân TX/RX, **nhìn thấy từng bit** lúc hai node giành nhau — node thua im lặng đúng lúc nào, khung tin của node thắng vẫn nguyên ra sao. Đọc mười trang lý thuyết không bằng nhìn một lần.

**Gắn G1 sau Khối A**, không đứng độc lập. Chi phí thêm: **2 transceiver ~60–100k**.

> ### Lưu ý mua sắm cho Khối A — quyết định từ bây giờ
>
> Chọn STM32 **có FDCAN**: họ **G4** (**Nucleo-G474RE**, ~$20–25, cộng đồng đã chạy thật tới 8 Mb/s) hoặc H7. Nucleo có **ST-LINK tích hợp**, không cần mua thêm mạch nạp, và đưa ra gần hết chân.
>
> **Đừng mua:** Blue Pill F103 / Black Pill F411 (chỉ bxCAN cổ điển, nhiều board không đưa chân CAN ra tử tế) · **F7 Discovery** (~$82 — đắt gấp 3–4 lần, chỉ có bxCAN, LCD/SDRAM chiếm gần hết chân, và Cortex-M7 có cache gây thêm hố mạch lạc DMA khi đang học bare-metal).
>
> F7/H7 Discovery vẫn đáng mua — nhưng là **board thứ hai**, khi bạn muốn làm HMI có màn hình ngay trên vi điều khiển hoặc chạy inference trên MCU.

## G2 — OPC UA sâu

P3 ở Chặng 1 chỉ cho mức **dùng được**: dựng server, tạo node, đọc/ghi. "Sâu" là bốn thứ:

| | Nội dung |
|---|---|
| **Mô hình thông tin** | Linh hồn của OPC UA. Modbus chỉ có *một con số ở một địa chỉ*. OPC UA có **đối tượng**: một cái bơm có thuộc tính, có **phương thức** (Start/Stop), có quan hệ với thiết bị khác. Máy tự mô tả chính nó |
| **Companion specification** | Mô hình chuẩn hoá theo ngành — máy công cụ, robot, PackML, umati. Máy của hai hãng khác nhau phơi ra **cùng một cấu trúc**. Đây là lời hứa thật của Industry 4.0 |
| **Bảo mật** | Chứng chỉ X.509, security policy, danh sách tin cậy. Chỗ triển khai thật hay sa lầy nhất |
| **PubSub** | OPC UA chạy trên MQTT/UDP — ghép mô hình ngữ nghĩa của OPC UA với kiểu truyền của MQTT |

**Nếu chỉ được chọn một thứ trong G, chọn cái này.** CAN và an toàn chức năng đều bị khoá theo ngành, còn OPC UA **khuếch đại thẳng** vị trí "người bắc cầu IT↔OT" — không phụ thuộc bạn rơi vào nhà máy nào. ~3 tuần.

## G3 — An toàn chức năng (IEC 61508 / ISO 13849)

**Là gì:** bộ chuẩn cho hệ thống mà **hỏng là có người bị thương**. IEC 61508 là chuẩn gốc (mức SIL 1–4), ISO 13849 cho máy móc (mức PL a–e), ISO 26262 cho ô tô, IEC 62304 cho phần mềm y tế.

**Nó đổi cái gì:** không phải thêm kiến thức, mà **đổi cách bạn được phép viết phần mềm**. Đánh giá rủi ro trước → ra mức toàn vẹn cần đạt → rồi mới tới thiết kế: dư thừa, tự chẩn đoán, quy trình phát triển có hồ sơ, truy vết từ yêu cầu xuống tận test, MISRA C, **không được "code thông minh"**. Không `pip install` một thư viện lạ vào đường an toàn được.

Nó cũng giải thích vì sao code MFC đời cũ sống dai: **chi phí chứng nhận lại** đắt hơn chi phí bảo trì.

Học đầy đủ chỉ đáng khi vào y tế, ô tô, hoặc an toàn máy. ~3 tuần cho mức đọc-hiểu.

> ### Phần miễn phí của G3 — học ngay hôm nay, không tốn tuần nào
>
> Hệ thống AI của bạn **không bao giờ được nằm trong đường an toàn**. AI phân loại sản phẩm lỗi thì được. AI dừng máy để cứu tay người thì **không** — việc đó thuộc về relay an toàn hoặc PLC an toàn **đã được chứng nhận**.
>
> Nói đúng một câu đó trong phỏng vấn là tín hiệu trưởng thành rất mạnh.

---

## Những thứ vẫn nằm ngoài, kể cả Chặng 2

**MFC / Win32** — thị trường **bảo trì** phần mềm thiết bị cũ (nhiều ở Nhật), không phải thị trường mới. Chỉ cần đọc hiểu khi thấy trong JD.

**Qt** — ở ngành khác (panel Linux nhúng: ô tô, y tế). Không thay thế C#. Điều kiện lật lại: rẽ sang HMI y tế/ô tô.

**WinCC** — sản phẩm bản quyền đắt, vendor-lock. Chỉ mở khi có JD đòi đích danh. Nhưng nên **đọc được JD**: WinCC V7 dùng VBScript + ANSI-C · WinCC Comfort/Advanced dùng VBScript · **WinCC Unified dùng JavaScript** (thế hệ mới, nền HTML5) · WinCC OA dùng ngôn ngữ riêng **CTRL**.

**Profinet, EtherCAT** — cần phần cứng hãng và license.
