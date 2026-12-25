# P6 — Lên production

> Chặng 1 · Dự án 6/6 · Mảng mới: **C++ nâng cao, hardening, CI** · Ước lượng ~3 tuần
> Đầu vào: toàn bộ hệ P1–P5 · Cách làm mỗi mốc: [docs/cach-hoc.md](../../docs/cach-hoc.md)

## Hệ cần dựng

Không thêm thành phần mới. Biến toàn bộ hệ P1–P5 từ **"demo chạy được"** thành **"dám cắm vào dây chuyền"**.

## Mốc

1. **C++ hiện đại cho nhúng:** RAII, smart pointer, `optional`, `span`, không cấp phát trong vòng lặp nóng.
2. **Viết lại phần nóng** bằng C++ — chỉ khi số liệu nói là đáng.
3. **Cross-compile arm64;** ESP32 bằng C++ và bài toán điện năng.
4. **Hardening:** mất điện, mất mạng, dữ liệu bẩn.
5. **Bảo mật tối thiểu.**
6. **CI, đo lường, đóng gói:** GitHub Actions, báo cáo chạy dài ngày, README cho người lạ.
7. **Phát hành và quay lui:** gắn phiên bản cho mỗi lần phát hành, rollback về bản trước, theo dõi sức khoẻ hệ bằng Prometheus + Grafana (đã có từ P3). Server tại xưởng, cloud và CI/CD nhiều môi trường để dành cho Q5–Q7 ở Chặng 2.
8. **Panel cảm ứng gắn ở máy** *(tuỳ chọn, ~3–4 ngày, thêm ngày 2026-12-25)*: màn hình cảm ứng 7 inch cho Pi (~1.5–2 triệu, **mua ở dự án này, không mua sớm hơn**). Pi khởi động thẳng vào trang Blazor ở **chế độ kiosk** — trình duyệt chiếm toàn màn hình, người dùng không thoát ra được. Làm lại giao diện cho đúng kiểu panel đứng máy: nút to, ít chữ, thao tác nguy hiểm phải xác nhận.

## Đặc tả nghiệm thu

**C++:**
- [ ] Viết lại một module Python sang C++ sạch; `valgrind` không báo leak
- [ ] Bảng số liệu viết lại phần nóng, kèm kết luận trung thực — **kể cả khi kết luận là "không đáng viết lại"**
- [ ] Binary build trên PC chạy được trên Pi, và trên Pi không có gcc/cmake nào
- [ ] Đo được mA của ESP32 khi chạy và khi ngủ; giảm điện năng có số liệu chứng minh

**Hardening và bảo mật:**
- [ ] **Bảng kiểm tra phá hoại** — mỗi dòng là một cách cố tình phá và kết quả hệ chịu được — đưa vào README
- [ ] Không còn mật khẩu nào trong Git; MQTT từ chối client không có chứng chỉ
- [ ] Nói được ba rủi ro bảo mật lớn nhất còn lại của hệ

**Giao hàng:**
- [ ] Badge CI xanh; một lần push tự ra image chạy được trên Pi
- [ ] Mỗi lần phát hành có tag phiên bản (`v1.2.0`); image trên Pi gắn đúng phiên bản đó, không dùng `latest`
- [ ] Cố tình phát hành một bản lỗi → **một lệnh quay về bản trước**, có ghi thời gian thật
- [ ] Dashboard sức khoẻ hệ: CPU, RAM, ổ đĩa, số lần container khởi động lại; có cảnh báo khi một service chết
- [ ] Báo cáo số liệu của **ít nhất 72 giờ chạy liên tục**
- [ ] Một người lạ clone repo về và chạy được mà không cần hỏi bạn câu nào

**Panel cảm ứng (chỉ khi làm mốc 8):**
- [ ] Cắm điện Pi → tự vào màn hình HMI, không thấy desktop, không thoát ra được bằng thao tác thường
- [ ] Bấm được mọi nút bằng **ngón tay đeo găng** (nút đủ to, đủ xa nhau)
- [ ] Lệnh bật tắt relay phải xác nhận; bấm nhầm một lần không gây ra gì
- [ ] Rút dây mạng → màn hình báo rõ "mất kết nối", không đứng hình ở số liệu cũ
- [ ] Bảng ngắn: cùng một màn hình, bản trên laptop và bản trên panel khác nhau những gì, vì sao

## Đầu ra Chặng 1

Khi P6 xong, toàn bộ "Đầu ra Chặng 1" trong [CHANG-1-BAN-DO.md](../../CHANG-1-BAN-DO.md) phải đúng. Lúc đó: **vẽ lại sơ đồ hệ thống bằng tay, không nhìn tài liệu**, rồi so với bức vẽ đầu tiên (commit `b89f27a`, lấy lại bằng `git show b89f27a:lessons/00-buc-tranh-tong-the/lession0.drawio.png > ve-lan-1.png`).
