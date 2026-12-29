# new_world

Repo học tập của mình. Hướng hiện tại: **AI hiệu quả cho edge công nghiệp**. Đó là phát hiện lỗi bằng ảnh (anomaly detection), nén model, rồi đưa model chạy trên thiết bị bằng C++. Mục tiêu: đi làm hoặc học PhD ở nước ngoài, ưu tiên Nhật.

## Đang làm

| | Vai trò |
|---|---|
| [nen-tang/](nen-tang/) | **Đang học.** Python → numpy → dữ liệu → ML tự viết → PyTorch → anomaly detection, rồi tự viết lại model trong bài báo của mình (N0). Tự gõ, không AI |
| [NHANH-NGHIEN-CUU.md](NHANH-NGHIEN-CUU.md) | Mục tiêu lớn: các trục nghiên cứu, mốc N0–N4, ngôn ngữ, lịch 18 tháng |
| [docs/tu-vung.md](docs/tu-vung.md) | Sổ thuật ngữ Việt · English · 日本語, ghi dần khi gặp khái niệm mới |

## Thứ tự

```
nen-tang (G1–G6, ~9 tuần) → N0: model của chính mình (~4 tuần)
   → C++ triển khai: ONNX Runtime, INT8, chạy trên Jetson / Pi
   → C nhúng và TinyML trên MCU
```

Song song mỗi ngày: một khối giờ cố định cho tiếng Nhật hoặc tiếng Anh.

## Lưu trữ

[luu-tru/lo-trinh-it-ot/](luu-tru/lo-trinh-it-ot/): lộ trình kỹ sư bắc cầu IT↔OT cũ (Docker, MQTT, ESP32, HMI, SCADA, server và cloud), đóng gói ngày 2026-12-29. Có thể lấy lại từng phần khi cần, ví dụ Docker khi triển khai, ESP32 khi làm TinyML. README cũ nằm ở `luu-tru/lo-trinh-it-ot/README-goc-cu.md`.

`private/` là việc riêng, không đưa lên repo.
