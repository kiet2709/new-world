# P5 — Mắt và não

> Chặng 1 · Dự án 5/6 · Mảng mới: **OpenCV, YOLO** · Ước lượng ~4–5 tuần
> Đầu vào: hệ của P4 · Cách làm mỗi mốc: [docs/cach-hoc.md](../../docs/cach-hoc.md)

## Hệ cần dựng

```
camera ──▶ Pi: OpenCV / YOLO ──▶ quyết định ──▶ đường điều khiển của P4 ──▶ ESP32 ──▶ cần gạt
                                      │
                                      └──▶ kết quả hiện trên HMI
```

Đây là lúc Chặng 1 **khép vòng**: hệ nhìn thấy, quyết định, và ra lệnh cho thiết bị vật lý.

**Phần cứng:** camera (USB, hoặc điện thoại qua RTSP), relay hoặc servo làm cần gạt.

## Mốc

1. **Ảnh số và OpenCV:** ảnh là ma trận, xử lý ảnh nền tảng, contour, đếm vật — **không cần AI**.
2. **Pipeline camera:** đọc luồng, đo FPS và độ trễ; bản C++ trên Pi, đo so với Python.
3. **AI ở mức dùng:** metric (FP/FN, precision, recall), YOLO.
4. **Chọn bài toán thật:** viết `docs/problem-statement.md`.
5. **Nén và ngưỡng:** lượng tử hoá FP32 → INT8; ngưỡng và chống nháy.
6. **Đóng gói và khép vòng:** AI service multi-stage image; camera → relay.

## Đặc tả nghiệm thu

**Hệ chạy:**
- [ ] Vật lỗi đi qua → thiết bị phản ứng **dưới 1 giây**; có bảng phân rã độ trễ từng chặng (camera, inference, mạng, ESP32)
- [ ] Chạy liên tục 4 giờ không cần can thiệp; kết quả hiện trên HMI của P4
- [ ] Rớt mạng camera không làm crash

**OpenCV:**
- [ ] Ảnh chụp thật trong ánh sáng xấu → chuỗi xử lý ra ảnh nhị phân sạch, **giải thích được từng bước**
- [ ] Đếm bằng contour đúng ≥95% trên bộ ảnh tự chụp, và biết **khi nào cách này gãy**
- [ ] Bảng Python vs C++ trên cùng pipeline, cùng ảnh, cùng máy, kèm kết luận phần nào đáng viết C++

**AI:**
- [ ] Cho bài toán cụ thể, nói được **sai kiểu nào đắt hơn và đắt hơn bao nhiêu lần**
- [ ] Nói được YOLO thắng contour ở đâu và **thua ở đâu**, trên cùng bộ ảnh
- [ ] `docs/problem-statement.md` đủ để người khác biết chính xác phải xây gì, đo thế nào là đạt — và trả lời: *bài này giải bằng contour được không?*
- [ ] Chọn cấu hình nén và **biện hộ bằng số**: mất bao nhiêu accuracy, nhanh gấp mấy lần, nhỏ hơn mấy lần
- [ ] Chạy thật 1 giờ, **đếm tay FP/FN**, chỉnh ngưỡng có căn cứ
- [ ] Image AI service nhỏ hơn bản ngây thơ ít nhất 3 lần, chạy trên Pi, không chạy bằng root — so với con số ghi ở P1

## Phá thử

- Đổi ánh sáng, che một nửa camera, đưa vật lạ chưa từng thấy.
- Pi nóng lên sau 30 phút — số đo có còn như 30 giây đầu không?
- Model chết giữa chừng — dây chuyền làm gì?

## Không làm ở dự án này

Tự train model, gán nhãn dữ liệu — để Q2 ở Chặng 2.
