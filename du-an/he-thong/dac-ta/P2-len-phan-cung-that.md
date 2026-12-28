# P2 — Lên phần cứng thật

> Chặng 1 · Nấc 2/6 của hệ thống · Mảng mới: **C++, Raspberry Pi, Linux nhúng** · Ước lượng ~4–5 tuần
> Đầu vào: hệ ở nấc P1 (tag `v0.1`) · Cách làm mỗi mốc: [docs/cach-hoc.md](../../../docs/cach-hoc.md)

## Hệ cần dựng

Đúng hệ P1, nhưng **cảm biến giả thay bằng cảm biến I2C thật trên Pi**, cả stack chạy trên Pi như một dịch vụ tự phục hồi, phần đọc cảm biến có bản C++.

**Phần cứng:** Raspberry Pi, một cảm biến I2C (ví dụ nhiệt/ẩm), nút bấm + LED, dây cắm. Đọc mục "7 quy tắc" trong [docs/dien-tu-toi-thieu.md](../../../docs/dien-tu-toi-thieu.md) **trước khi cắm dây**.

## Mốc

1. **C++ trên PC.** Biên dịch, liên kết, stack và heap, class, RAII, STL. Giải **cùng một bài toán** bằng Python và C++, có CMake và pytest.
2. **Tiếp quản và dựng Pi.** Khảo sát Pi đang có như người nhận bàn giao; dựng thẻ mới headless, SSH bằng key, user không root.
3. **Linux cho nhúng.** "Mọi thứ là file", quyền thiết bị, tín hiệu và tắt sạch.
4. **GPIO và I2C thật.** Nút bấm chống nhiễu; đọc cảm biến I2C thay cảm biến giả của P1.
5. **Stack P1 trên Pi.** Image arm64, truyền thiết bị I2C vào container không cần `--privileged`.
6. **Tự phục hồi.** systemd cho dịch vụ; rút điện, cắm lại, hệ tự lên.
7. **C++ đọc cảm biến.** Đo so với Python trên chính Pi.

## Đặc tả nghiệm thu

**Hệ chạy:**
- [ ] Rút điện Pi giữa chừng, cắm lại → hệ tự chạy tiếp, không đụng tay
- [ ] `kill -9` tiến trình → vài giây sau tự sống lại; `journalctl` thấy log
- [ ] Số đọc đúng thực tế (hà hơi vào cảm biến, số phải nhảy); rút dây cảm biến → báo lỗi rõ ràng và **không chết**
- [ ] Bấm nút 20 lần → LED đổi trạng thái đúng 20 lần, không nhiều hơn

**Pi và Linux:**
- [ ] `docs/pi-hien-trang.md` — tài liệu bàn giao Pi đang có: service nào, cổng nào, thiết bị nào, rủi ro gì nếu cài thêm
- [ ] User thường đọc được `/dev/i2c-1`; giải thích được vì sao không chạy mọi thứ bằng root
- [ ] Cùng một image chạy được trên cả PC và Pi; giải thích được vì sao image amd64 không chạy trên Pi
- [ ] Container đọc cảm biến **không cần `--privileged`**, và viết được vì sao `--privileged` là nợ bảo mật

**C++:**
- [ ] Đọc được lỗi compiler và linker mà không hoảng; nói được biến của mình nằm ở stack hay heap
- [ ] `make test` xanh; hiểu vì sao đo hiệu năng trên bản Debug là vô nghĩa
- [ ] Bảng so sánh Python vs C++ **trên cùng máy, cùng bài toán**: số dòng code · thời gian chạy · RAM đỉnh · thứ ngôn ngữ làm hộ · thứ nó bắt tự làm — kèm kết luận *"với bài này tôi chọn X vì Y"*

## Phá thử

- Rút dây I2C khi đang đọc. Cắm ngược dây (sau khi đã chắc không cháy — xem 7 quy tắc).
- Đầy thẻ nhớ. Mất mạng khi đang đẩy dữ liệu.

*P2 là nấc lớn nhất Chặng 1. Thấy dài thì tách: P2a (C++ trên PC, mốc 1) và P2b (Pi, mốc 2–7).*
