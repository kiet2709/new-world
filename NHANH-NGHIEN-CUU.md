# Nhánh nghiên cứu và hành trang ra nước ngoài

> Thêm ngày 2026-12-26. **Sửa 2026-12-29:** lộ trình IT/OT đã đóng gói vào [luu-tru/lo-trinh-it-ot/](luu-tru/lo-trinh-it-ot/). Giờ đây là mục tiêu chính.
> Việc đang làm trước N0 là [nen-tang/](nen-tang/): lấp nền tảng tự code Python và ML.

---

## Mục tiêu

**Ra nước ngoài trong khoảng 12–18 tháng** — bằng cửa **tiến sĩ có tài trợ** hoặc cửa **việc làm**, cửa nào mở trước thì đi. Nhật ưu tiên, nhưng nước nào nhận cũng đi.

Hành trang đã có: sắp xong thạc sĩ khoa học máy tính · bài báo đã đăng về distillation cho phát hiện bất thường (model dạng tái tạo, MVTec AD) · đã triển khai lên thiết bị edge · tiếng Anh B2 · JLPT N4.

---

## Ba trục nghiên cứu

| Trục | Nội dung | Vì sao |
|---|---|---|
| **A — Phát hiện bất thường hiệu quả trên edge, từ 2D lên 3D** | Nối tiếp bài đã đăng. Model nhẹ, học từ ảnh tốt, ít ảnh lỗi. Sau đó lên 3D: lỗi mà ảnh 2D không thấy (móp, vênh, lệch chiều cao) | Đã có bài báo ở đây · là bài toán lõi của kiểm tra ngoại quan nhà máy · có vị trí tuyển thật ở châu Âu và nhóm nghiên cứu làm đúng hướng này ở Nhật |
| **B — TinyML trên vi điều khiển** | Đưa model xuống ESP32-S3 / STM32: lượng tử hoá, distillation, đo độ trễ và điện năng thật. Cả ảnh lẫn rung động | Phần cứng rẻ, thử nghiệm nhanh · ghép thẳng với trục A: **phát hiện bất thường chạy ngay trên MCU** · hợp làm sản phẩm khi ra làm riêng |
| **C — Multi-view geometry** | Đạc tam giác, hình học epipolar, dựng point cloud từ nhiều ảnh 2D | Nền toán cho trục A phần 3D · **dựng 3D bằng camera rẻ** biến giới hạn phần cứng thành câu hỏi nghiên cứu: *3D giá rẻ có đủ tốt để bắt lỗi không?* |

**Để dành, chưa làm:** Scientific ML, robot, mạng Lagrangian, rung động khi phay bằng robot. Có nghiên cứu, nhưng học thuật nhiều hơn công nghiệp và cần robot thật. Mở ra khi vào được một lab có sẵn thiết bị.

---

## Các mốc

**N0 bắt đầu sau khi xong [nen-tang/](nen-tang/)** (G1–G6), và làm theo cùng quy tắc ở đó: tự gõ, không AI. Thí nghiệm chạy trên PC trước (GPU miễn phí của Colab/Kaggle khi cần), lên Pi hoặc Jetson ở N2.

| | Nội dung | Ra cái gì | Ước lượng |
|---|---|---|---|
| **N0** | **Tái lập bài đã đăng, không vibe code.** Tập trung vào **cơ chế**: vì sao model trò phát hiện được bất thường, điểm bất thường tính từ đâu, vì sao cần edge loss, khi nào model tái tạo "tái tạo luôn cả lỗi". **Ablation:** bỏ từng thành phần loss, đo lại | Trả lời được mọi câu hỏi sâu về bài của chính mình | ~3–4 tuần |
| **N1** | **Chuẩn hoá hướng cho vật nhỏ, hướng ngẫu nhiên** (screw và vài lớp khác của MVTec AD). Thí nghiệm nghiêm túc, có baseline, có số liệu | Nội dung cho bài báo mới | ~6–8 tuần |
| **N2** | **Phát hiện bất thường trên MCU** (trục A + B): đưa model nhỏ nhất của N1 xuống ESP32-S3 hoặc STM32, đo trên camera thật. So Pi/Jetson với MCU | Thử nghiệm trên hệ thật — thứ phần lớn bài cùng mảng không có | ~6–8 tuần |
| **N3** | **3D giá rẻ** (trục C): toán (SVD, hình học xạ ảnh, epipolar, đạc tam giác) → dựng point cloud từ nhiều ảnh → thử phát hiện bất thường 3D trên dữ liệu tự dựng và trên bộ dữ liệu 3D công khai | Hướng đề tài tiến sĩ | ~8–10 tuần |
| **N4** | **Hồ sơ:** research statement · CV nghiên cứu · chọn 15–25 nơi (tiến sĩ và việc làm) · đọc bài của giáo sư, viết email · nộp | Hồ sơ đã nộp | liên tục từ tháng 6 |

N0 **phải xong trước khi viết email cho giáo sư nào** — để khi bị hỏi sâu về bài cũ thì trả lời chắc.

---

## Ngôn ngữ

| | Mục tiêu trước khi đi | Ghi chú |
|---|---|---|
| **Tiếng Anh** | **C1** — nhắm IELTS 7.0 | Chìa khoá chung cho mọi nước. Ưu tiên số một. Phần khó thường là **nói và viết học thuật** |
| **Tiếng Nhật** | **N3 → N2** | Tiến sĩ chương trình tiếng Anh ở Nhật không cần N1; đi làm ở Nhật thường cần N2. **N1 làm tiếp sau khi sang** — đừng để N1 thành điều kiện phải có trước khi đi |

---

## Lịch 18 tháng

| Tháng | Việc chính |
|---|---|
| **0–6** | Ngoại ngữ mỗi ngày · nền tảng G1–G6 · N0 · C++ triển khai (ONNX Runtime, INT8) · chọn nước, đọc bài của 10–15 giáo sư |
| **6–12** | N1 → N2 · thi IELTS · research statement · bắt đầu viết email · C nhúng và TinyML cho N2 |
| **12–18** | N3 · nộp hồ sơ, phỏng vấn · song song nộp đơn việc làm bằng portfolio (N0–N2) · cửa nào mở trước thì đi |

**Lộ trình IT/OT cũ** (Docker, MQTT, ESP32, HMI, SCADA, server, cloud) nằm trong [luu-tru/lo-trinh-it-ot/](luu-tru/lo-trinh-it-ot/). Lấy lại từng phần khi cần, ví dụ Docker khi triển khai, ESP32 khi làm N2.

---

## Manh mối đã dò (2026-12-26 — kiểm tra lại trước khi dùng)

- **Nhật:** nhóm PGS. Phan Xuân Tấn, Shibaura Institute of Technology — phát hiện bất thường công nghiệp không giám sát, có model "hiệu quả và tiết kiệm bộ nhớ" (2025) và framework point cloud 3D (2026). Chưa xác nhận chương trình tiến sĩ bằng tiếng Anh.
  [nguồn 1](https://www.shibaura-it.ac.jp/en/headline/detail/20250731_3727.html) · [nguồn 2](https://www.shibaura-it.ac.jp/en/headline/detail/20260227_7070_002.html)
- **Bỉ:** imec + KU Leuven, tiến sĩ thị giác máy kiểm lỗi bán dẫn, tài trợ tối đa 4 năm.
  [nguồn](https://www.jobteaser.com/en/job-offers/21824e09-4a80-4ed8-b279-51288d2d0bc5-imec-computer-vision-for-defect-inspection-and-metrology-solving-semiconductor-manufacturing-challenges-towards-advanced-process-control-using-machine-learning)
- **Đức:** Bosch Renningen, tiến sĩ phát hiện bất thường cho sản xuất.
  [nguồn](https://www.arbeitsagentur.de/jobsuche/jobdetail/15986-REF284404H-3-S)
- **Tổng quan mảng 3D:** survey 2025 về phát hiện bất thường 3D trong sản xuất; bài 2026 nhận xét dữ liệu point cloud công nghiệp phần lớn vẫn là đồ chơi hoặc tổng hợp — tức là còn khoảng trống.
  [survey](https://link.springer.com/article/10.1007/s42524-025-4189-9) · [Open-Industry](https://arxiv.org/html/2604.01171v1)

---

## Ba tín hiệu

**Đúng hướng:** N0 xong, tự tin trả lời câu hỏi sâu về bài của mình · có một giáo sư trả lời email.
**Cảnh báo:** ba tháng liền không tăng điểm tiếng Anh · N1 kéo quá 3 tháng mà chưa có kết quả âm hay dương rõ ràng.
**Trượt ray:** lại thêm hướng mới vào danh sách thay vì làm xong hướng đang có. Năm hướng cùng lúc thì không hướng nào đủ sâu.
