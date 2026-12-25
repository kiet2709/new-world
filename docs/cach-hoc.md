# Cách học — giao thức cho mỗi dự án

> Bản lộ trình nói *học gì*. File này nói *học thế nào*.
> Cùng một nội dung, làm theo giao thức này ra kỹ sư; bỏ qua nó ra người copy code chạy được.

> **Đổi ngày 2026-12-25.** Giao thức cũ là "tự làm 60–90 phút không AI trước, rồi mới hỏi", mỗi bài 4–6 giờ. Chạy thử bài 00–01 thấy chậm và không hợp: bài 01 mất 5 giờ cho vài khái niệm. Giao thức mới dưới đây do bạn chọn: **xem làm mẫu trước, hỏi cho thông, rồi tự làm lại**.

---

## Vibe code là gì — định nghĩa dùng trong repo này

**Vibe code** = AI làm hết, bạn nhận kết quả mà không làm gì và không hiểu gì.

**Không phải vibe code** = xem một ví dụ làm mẫu hoàn chỉnh, hỏi cho tới khi giải thích được bằng lời của mình, rồi **tự làm lại mà không nhìn**.

Ranh giới nằm ở bước tự làm lại. Bỏ bước đó thì giao thức này trượt thành vibe code ngay.

---

## Đơn vị học: dự án, không phải bài

Một **dự án** là một hệ hoàn chỉnh từ thiết bị lên giao diện, gộp nhiều bài — không nhất thiết liền nhau. Dự án sau nâng cấp dự án trước (kiểu xoắn ốc). Danh sách dự án từng chặng: Chặng 1 ở `LO-TRINH-TUNG-BAI.md`, các chặng sau ở `CHANG-N-BAN-DO.md`.

- Bản đồ 64 bài trong `LO-TRINH-TUNG-BAI.md` **giữ nguyên làm danh sách kiểm tra.**
- Một dự án **chỉ xong khi đạt hết mục "Xong khi"** của mọi bài nó gộp.
- Mỗi dự án chia thành vài **mốc**. Vòng lặp dưới đây chạy cho từng mốc.
- `LY-THUYET.md` của từng bài **đọc khi cần**, không bắt buộc đọc trước: gặp chỗ không hiểu thì mở đúng mục đó.

---

## Vòng lặp một mốc — 7 bước

### Bước 1 — Mục tiêu và đoán trước (1–2 phút)

Claude nói mốc này sẽ làm gì. Bạn **đoán kết quả trước khi thấy nó chạy**: *"sửa dòng này thì build lại mất bao lâu?"*, *"`rm` container xong file còn không?"*

Kể cả đoán sai — **nhất là khi đoán sai**. Khoảng cách giữa cái bạn đoán và cái thật sự xảy ra chính là thứ bạn vừa học được. Không có điểm neo thì cuối mốc bạn sẽ có cảm giác "à cái này hiển nhiên mà" — cảm giác đó là ảo giác.

### Bước 2 — Claude làm mẫu

Code thật, **chạy thật**, giải thích từng dòng: dòng này làm gì, bỏ đi thì hỏng thế nào. Bản mẫu nằm trong thư mục riêng (`demo/`), tách khỏi bài bạn tự làm.

### Bước 3 — Hỏi qua hỏi lại

Bạn hỏi cho tới khi **giải thích lại được bằng lời của mình**. Sau đó Claude hỏi ngược 2–3 câu để kiểm tra.

**Coi chừng ảo giác hiểu:** xem người khác làm và nghe giải thích trôi chảy rất dễ tạo cảm giác đã hiểu. Cảm giác đó chưa phải bằng chứng. Bằng chứng là bước 4 và 5.

### Bước 4 — Làm lại bài mẫu, không nhìn

Tự làm lại **đúng bài mẫu**, không mở bản của Claude. Làm **nhanh và gọn** — mục đích chỉ là kiểm tra bạn đã nắm cái vừa xem chưa. Chỗ nào quên là chỗ chưa hiểu thật: quay lại bước 3 ngay, khi còn nhớ.

### Bước 5 — Làm đề biến thể

Claude đưa một đề **hơi khác** bài mẫu: thêm một ràng buộc, đổi một chi tiết. Không chép theo trí nhớ được; phải hiểu mới làm được.

Bước 4 kiểm tra **nắm được cái vừa xem**. Bước 5 kiểm tra **áp dụng được vào tình huống mới**. Tách hai bước ra thì khi sai, bạn biết mình sai vì loại nào. Dồn phần lớn công sức vào bước này.

### Bước 6 — Claude phá, bạn gỡ

Claude cài một lỗi hoặc một tình huống khó **vào chính bài biến thể của bạn**. Bạn tự tìm và sửa.

Bản mẫu luôn chạy trơn tru; ngoài đời thì toàn lỗi. Gỡ lỗi trên code mình tự viết là giống thật nhất. Kiểu phá tuỳ mảng:

- Input rác, input rỗng, input dài gấp 1000 lần.
- `kill -9` giữa chừng. Tắt mạng. Rút điện. Rút dây cảm biến.
- Đổi một dòng ở giữa, quên một file, sai quyền, sai phiên bản.
- Đo: nhanh bao nhiêu, tốn RAM bao nhiêu, ở *điều kiện nào*.

Ba mươi phút phá hoại dạy nhiều hơn ba giờ làm cho nó chạy. Và đây đúng là thứ nhà tuyển dụng hỏi mà 90% ứng viên không trả lời được.

### Bước 7 — Đóng sổ

Nhật ký **3–5 dòng** cho mốc: đoán gì, thật ra thế nào, số đo thật, câu còn chưa trả lời được. Rồi **bạn tự commit**.

**Quy tắc cứng:** chưa qua bước 4 và 5 thì mốc **chưa xong**, dù đã hiểu cảm giác tới đâu. Không commit = chưa xong.

---

## Về lâu dài — đảo dần thứ tự

Làm mẫu trước hiệu quả nhất khi mảng **còn mới**. Càng vững nền, càng nên đảo: **bạn thử trước, Claude chỉ làm mẫu chỗ bạn kẹt.** Xem lại chuyện này khoảng Khối 2 (ESP32, giao thức công nghiệp) — lúc đó kỹ năng gỡ lỗi quan trọng hơn kỹ năng đọc mẫu.

---

## Dùng AI như thế nào — năm vai

**1. Người làm mẫu** *(bước 2)*
> *"Làm mẫu mốc này. Chạy thật, giải thích từng dòng, đừng giấu bước nào."*

**2. Người kiểm tra hiểu** *(bước 3)*
> *"Hỏi tôi 3 câu về cái vừa làm. Đừng cho đáp án. Tôi trả lời xong thì chấm và chỉ chỗ tôi hiểu lệch."*

**3. Người ra đề biến thể** *(bước 5)*
> *"Cho tôi một biến thể của bài mẫu, thêm đúng một ràng buộc thực tế."*

**4. Người phá** *(bước 6)*
> *"Cài một lỗi vào bài của tôi, giống lỗi hay gặp ngoài đời. Đừng nói lỗi ở đâu."*

**5. Người review, không sửa hộ**
> *"Đọc code tôi vừa viết. Chỉ ra chỗ sai và chỗ dở, giải thích vì sao. KHÔNG viết code sửa."*

Vai 1 là vai duy nhất Claude viết code cho bạn — và nó luôn đi kèm bước 4–5, nơi bạn tự viết lại.

---

## Nhịp tuần (quỹ 20+ giờ)

| | |
|---|---|
| 4 buổi × 4–5 giờ | vài mốc mỗi buổi |
| 1 buổi 2–3 giờ | ôn lại tuần: đọc lại nhật ký, tự làm lại một mốc cũ không nhìn, dọn commit |
| 1–2 ngày | **nghỉ hẳn, không đụng** |

Đừng học 7 ngày. Chặng 2 và 3 là marathon; người bỏ cuộc ở tuần 6 thường là người chạy nhanh nhất ở tuần 1.

---

## Ba tín hiệu cần chú ý

**Tín hiệu tốt — bạn đang học đúng:** bắt đầu *dự đoán được* cái sắp hỏng trước khi nó hỏng, và đoán đúng ở bước 1 ngày càng nhiều.

**Tín hiệu cảnh báo — dừng lại và quay về:** làm lại bài mẫu ở bước 4 mà phải đoán mò, hoặc xong một mốc mà không giải thích nổi vì sao nó chạy. Đừng đi tiếp. Nợ hiểu biết cộng dồn nhanh hơn nợ kỹ thuật, và ở Khối 2 nó sẽ đòi.

**Tín hiệu trượt ray — cần chỉnh:** ba buổi liền chỉ loay hoay cài đặt/cấu hình, không chạm vào chip hay dữ liệu. Nhớ nguyên tắc 3 của la bàn: *cái bạn đang học lúc này là con chip, hay là cái công cụ?* Nếu là chip → chọn đường ít ma sát nhất, kể cả đường "bẩn", gỡ sau.
