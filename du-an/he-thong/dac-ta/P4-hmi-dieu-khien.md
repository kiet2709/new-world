# P4 — HMI điều khiển

> Chặng 1 · Nấc 4/6 của hệ thống · Mảng mới: **C#, Blazor, WPF** (+ nếm thử PLC, tuỳ chọn) · Ước lượng ~4 tuần (+2–3 ngày nếu làm mốc 7)
> Đầu vào: hệ ở nấc P3 (tag `v0.3`) · Cách làm mỗi mốc: [docs/cach-hoc.md](../../../docs/cach-hoc.md)

## Hệ cần dựng

```
                 ┌── Blazor (trình duyệt, điện thoại) ──┐
core library C# ─┤                                      ├──▶ gateway P3 ──▶ ESP32 ──▶ relay
                 └── WPF (app desktop Windows) ─────────┘
```

App WPF và trang Blazor **dùng chung một core library**, xem số liệu từ P3 và **bật tắt relay trên ESP32**. Đây là lần đầu hệ có **chiều điều khiển** — và chiều này khó hơn chiều đo nhiều.

*Vì sao HMI đứng trước vision (P5): có đường điều khiển chạy ổn trước, tới P5 AI chỉ việc cắm vào.*

## Mốc

1. **C# nền** cho người đã biết PHP: kiểu tĩnh, async/await, LINQ, quản lý tài nguyên.
2. **.NET thật:** solution nhiều project, chạy bằng CLI, có test, cấu hình theo môi trường.
3. **Tách lõi khỏi vỏ:** core library không biết gì về giao diện.
4. **Blazor:** trang giám sát + nút điều khiển.
5. **WPF:** app desktop dùng cùng core.
6. **So sánh hai mặt tiền** bằng số đo và bằng trải nghiệm.
7. **Nếm thử PLC** *(tuỳ chọn, ~2–3 ngày, thêm ngày 2026-12-25)*: cài **CODESYS** (PLC mềm miễn phí) lên chính con Pi, viết một đoạn **ladder** nhỏ — bấm nút thì bật đèn, tự tắt sau 10 giây (timer). Cho CODESYS làm **Modbus TCP slave**, đứng cạnh ESP32. HMI điều khiển được **cả hai**.

   ```
   WPF / Blazor ──▶ gateway P3 ──┬──▶ ESP32 ──▶ relay
                                 └──▶ CODESYS trên Pi (PLC mềm, ladder)
   ```

   Mục đích: chạm PLC sớm để thấy nó **khác vi điều khiển ở đâu**, không phải học PLC. Ladder, Structured Text, PackML để dành cho Q3 ở Chặng 2.

## Đặc tả nghiệm thu

**Hệ chạy:**
- [ ] Bấm nút trên cả WPF lẫn Blazor → relay ESP32 đóng
- [ ] Mở Blazor trên điện thoại cùng mạng → thấy số liệu cập nhật, bấm nút → relay kêu
- [ ] **Gửi lệnh hai lần thì relay không gạt hai lần**
- [ ] Mạng rớt giữa chừng → giao diện báo đúng trạng thái thật, không báo "đã bật" khi lệnh chưa tới

**C# và .NET:**
- [ ] Nói được ba lỗi kiểu tĩnh bắt được mà PHP để lọt tới lúc chạy
- [ ] Giải thích được `async/await` thật ra làm gì; viết được vòng đọc dữ liệu có thể huỷ giữa chừng
- [ ] Không có chuỗi kết nối nào nằm trong code

**Kiến trúc và giao diện:**
- [ ] Core library chạy và test được **hoàn toàn không có giao diện**
- [ ] WPF binding chạy đúng, không gọi tay hàm cập nhật; giải thích được vì sao chặn luồng UI làm app đơ
- [ ] Giải thích được Blazor Server giữ kết nối SignalR và render ở đâu
- [ ] Bảng so sánh Blazor vs WPF bằng số đo thật, và trả lời được: *"với nhà máy X tôi chọn cái nào, vì sao"*

**Nếm thử PLC (chỉ khi làm mốc 7):**
- [ ] HMI bật tắt được cả relay ESP32 lẫn đầu ra của PLC mềm, qua cùng một core library
- [ ] Giải thích được **scan cycle** (đọc đầu vào → chạy logic → ghi đầu ra, lặp mãi) khác vòng `loop()` của ESP32 ở đâu
- [ ] Trả lời được: *"vì sao nhà máy dùng PLC chứ không dùng ESP32 cho máy thật"* — ít nhất ba lý do

## Phá thử

- Bấm nút liên tục 50 lần. Hai người bấm cùng lúc từ hai giao diện.
- Rút điện ESP32 khi relay đang đóng — sau khi bật lại, relay ở trạng thái nào, và giao diện nói gì?
