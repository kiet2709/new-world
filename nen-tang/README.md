# Nền tảng: Python → ML → model của chính mình

> Bắt đầu 2026-12-29. Đây là việc **đang làm**. Lộ trình IT/OT cũ đã đóng gói ở [luu-tru/lo-trinh-it-ot/](../luu-tru/lo-trinh-it-ot/).
> Mục tiêu lớn (đi nước ngoài, PhD hoặc việc làm, ngôn ngữ) vẫn ở [NHANH-NGHIEN-CUU.md](../NHANH-NGHIEN-CUU.md).

## Vì sao bắt đầu từ đây

Mình hiểu khái niệm, nhưng **không tự code được**: numpy, chia dataset, hồi quy tuyến tính, training loop. Bài báo đã đăng là "vibe code".
Phỏng vấn ở Việt Nam và Nhật có bài code trực tiếp, còn email xin PhD sẽ hỏi thẳng vào bài báo của mình. Cả hai đều cần **tự tay làm được**.

Đích của chặng này: **tự viết lại được model trong bài báo của mình mà không cần AI** (mốc N0), rồi xuất ra ONNX, sẵn sàng cho chặng C++ triển khai trên edge sau đó.

## Sáu giai đoạn (~9 tuần) rồi tới N0 (~4 tuần)

| | Giai đoạn | Học gì | Bài tập chính | Ước lượng |
|---|---|---|---|---|
| **G1** | **Python cốt lõi** | list, dict, set, vòng lặp, hàm, comprehension, đọc/ghi file CSV và JSON, class, exception, module, `venv` và `pip` | Đọc một file CSV số đo cảm biến, tính trung bình, min, max theo từng cảm biến, **không dùng pandas**. Viết class `CamBien` | ~1 tuần |
| **G2** | **numpy** | array, `shape`, `dtype`, indexing và slicing, boolean mask, broadcasting, vector hóa thay vòng `for`, `axis` | Đọc 2 ảnh thành array, tính **bản đồ sai số từng pixel**, đặt ngưỡng ra mặt nạ lỗi. Viết lại một vòng `for` bằng vector hóa rồi đo tốc độ | ~1 tuần |
| **G3** | **Dữ liệu** | Chia train/val/test, `seed`, xáo trộn, **stratified split**, k-fold, **rò rỉ dữ liệu** (data leakage), chuẩn hóa chỉ fit trên train. pandas ở mức `read_csv`, lọc, `groupby` | **Tự viết** hàm chia train/val/test có stratify và hàm k-fold bằng numpy, rồi đối chiếu với sklearn. Chia MVTec AD đúng kiểu anomaly detection: train **chỉ có ảnh tốt**, test có cả ảnh lỗi | ~1 tuần |
| **G4** | **ML cổ điển, tự viết** | Hồi quy tuyến tính bằng gradient descent (đạo hàm tay), logistic regression, overfitting, regularization. **Metric tự tính**: confusion matrix, precision, recall, F1, đường ROC, **AUROC** | Mỗi model viết bằng numpy trước, đối chiếu với sklearn sau. Tự tính AUROC bằng cách sắp xếp điểm và đếm | ~2 tuần |
| **G5** | **PyTorch** | tensor, autograd, `nn.Module`, `Dataset` và `DataLoader`, training loop, eval, lưu và nạp checkpoint, chạy trên GPU nếu có | Viết lại hồi quy tuyến tính của G4 bằng PyTorch để thấy `loss.backward()` thay đạo hàm tay. MLP rồi CNN nhỏ trên Fashion-MNIST | ~2 tuần |
| **G6** | **Anomaly detection** | Autoencoder, điểm bất thường từ sai số tái tạo, anomaly map, AUROC mức ảnh và mức pixel, chỗ yếu "tái tạo luôn cả lỗi" | Autoencoder trên **một class** MVTec AD (ví dụ bottle), ảnh nhỏ 128×128, chạy được trên CPU | ~2 tuần |
| **N0** | **Model của chính mình** | Teacher–student, các loss distillation, ablation, class screw + chuẩn hóa hướng xoay bằng OpenCV, xuất ONNX và kiểm tra khớp | Xem [NHANH-NGHIEN-CUU.md](../NHANH-NGHIEN-CUU.md) | ~4 tuần |

Ước lượng tính cho 1–2 giờ mỗi ngày. Giai đoạn nào thấy dễ thì đi nhanh. Thấy chưa chắc thì ở lại, không có hạn chót.

**Máy:** G1–G6 chạy được trên CPU của PC. Khi nào cần GPU (khoảng G6 và N0) thì dùng Colab hoặc Kaggle miễn phí trước, chưa cần mua gì.

## Cách học ở chặng này

Lỗ hổng là **không tự gõ được**, nên đọc bản mẫu không lấp được nó. Quy tắc riêng cho chặng nền:

1. **Tự gõ.** Được mở tài liệu chính thức (docs.python.org, numpy.org, pytorch.org). **Không hỏi AI, không copy code** trong lúc làm bài.
2. **Kẹt quá 30 phút** thì hỏi Claude **gợi ý hướng**, không xin code.
3. **Làm xong mới đưa Claude xem.** Claude chỉ ra chỗ sai và chỗ viết chưa gọn, không viết lại thay.
4. Claude làm mẫu **chỉ khi bạn xin**, và chỉ mẫu ngắn để thấy hình hài.
5. **Đều đặn hơn dồn cục:** 1–2 giờ mỗi ngày tốt hơn 8 giờ một buổi.
6. **Nhật ký** `NHAT-KY.md` trong thư mục này: **Claude ghi** sau mỗi lần chấm (bạn chọn vậy, 2026-12-29). Claude cũng commit luôn bài làm sau khi chấm xong.

**Một giai đoạn xong khi:** làm lại được bài tập chính của giai đoạn đó **từ trang trắng**, không AI, và giải thích được từng dòng mình viết.

## Thư mục

```
nen-tang/
├── README.md         # file này
├── NHAT-KY.md        # Claude ghi sau mỗi lần chấm
├── g1-python/        # DE-BAI.md (đề), DAP-SO.md (đáp số, không có code), du-lieu/ (dữ liệu mẫu), bài làm của bạn
├── g2-numpy/         # các giai đoạn sau: Claude tạo đề khi bạn bắt đầu giai đoạn đó
├── ...
└── du-lieu/          # dataset lớn tải về như MNIST, MVTec (không đưa lên git)
```

Mọi thứ của chặng này nằm gọn trong `nen-tang/`. Môi trường Python riêng: `python -m venv .venv` ngay trong thư mục này (`.venv/` đã được gitignore).
