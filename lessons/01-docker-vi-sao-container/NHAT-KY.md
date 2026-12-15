# Nhật ký — Bài 01: Docker: vì sao container tồn tại

**Ngày làm:**
10/12/2026 và 15/12/2026
**Số giờ thực tế:**
5 tiếng cho 2 ngày
---

## 1. Tôi kẹt ở đâu



## 2. Tôi hiểu ra điều gì mà trước đó không biết
tôi hiểu hơn các lệnh của docker
tuy nhiên tôi chưa nhớ hết, tôi nghĩ dùng sau này hoặc tra cứu thêm sẽ tiện hơn

lần này tôi đã hỏi về docker run -it và docker exec -it
tôi đã hiểu -it là gì
cũng như 2 lệnh kia khác nhau sao, nên bài này khá dễ và đã nắm

câu 1:
container là 1 tiến trình đặc biệt trong đó nó có mạng riêng dùng chung nhân với hệ điều hành máy thật còn máy ảo thì hệ điều hành riêng, nhân riêng
câu 2:
image tạo được nhiều container, xóa thì phải xóa container trước mới xóa được image không là nó sẽ báo lỗi conflict: unable to delete
câu 3:
khi container dừng thì nó chỉ đơn giản là dừng lại, start là bật lại là có đủ file đã tạo nhưng nếu rm container thì nó sẽ xóa hẳn và file trong đó mất luôn dù có đặt trùng tên cũng không có lại được

## 3. Số liệu đo được

| Chỉ số | Giá trị | Điều kiện đo |
|---|---|---|
|  |  |  |

D:\project\new_world>docker images
REPOSITORY   TAG             IMAGE ID       CREATED         SIZE
alpine       latest          694479177966   11 days ago     13MB

D:\project\new_world>docker rmi alpine
Error response from daemon: conflict: unable to delete alpine:latest (must be forced) - container 6d274a6bdcc2 is using its referenced image 694479177966


## 4. Câu tôi chưa trả lời được

_(ghi lại — đây chính là danh sách ôn phỏng vấn của bạn)_

Dữ liệu muốn giữ lâu thì để ở đâu, khi container bị rm là mất?

## 5. Phép thử tắt AI

- [ ] Đã thử tự làm lại, không dùng AI

Kết quả trung thực (chọn một):
hiểu và gõ được / hiểu nhưng gõ chậm / nhìn mà không hiểu vì sao nó chạy


