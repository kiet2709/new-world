# Cách học — giao thức cho mỗi dự án

> Bản lộ trình nói *học gì*. File này nói *học thế nào*.
> Cùng một nội dung, làm theo giao thức này ra kỹ sư; bỏ qua nó ra người copy code chạy được.

> **Đổi ngày 2026-12-25.** Giao thức cũ là "tự làm 60–90 phút không AI trước, rồi mới hỏi", mỗi bài 4–6 giờ. Chạy thử bài 00–01 thấy chậm và không hợp: bài 01 mất 5 giờ cho vài khái niệm. Giao thức mới dưới đây do bạn chọn: **xem làm mẫu trước, hỏi cho thông, rồi tự làm lại**.

> **Chỉnh lần hai, ngày 2026-12-26 — bạn cầm lái từ bước 3 trở đi.** Claude làm mẫu toàn bộ (bước 1–2). Sau đó **bạn tự quyết** mốc đã qua hay chưa: phần nào thấy ổn thì đi tiếp, **không bắt buộc trả lời câu hỏi kiểm tra**. Phần nào thấy chưa ổn thì **bạn gọi**: tự làm lại rồi nhờ Claude xem, xin đề biến thể, hoặc nhờ Claude phá. Bước 3–6 bên dưới là **bộ công cụ bạn gọi khi cần**, không phải trạm bắt buộc. Nhật ký và commit (bước 7) vẫn giữ.
>
> **Chỉnh ngày 2026-12-26 — bạn chọn phần nào tự viết lại.** Các bước giữ nguyên, Claude vẫn làm mẫu **toàn bộ**. Cái đổi: ở bước 4–5, **bạn quyết định phần nào tự viết lại**, phần nào chỉ cần đọc hiểu và kiểm tra. Lý do: chỉ bạn biết mình yếu chỗ nào — có khi phần lõi đã nắm thì không cần viết lại, còn phần phụ lại chưa biết và muốn tìm hiểu. AI viết nhanh hơn và tốt hơn; cái cần giữ là **hiểu và kiểm soát được**, không phải gõ từng chữ.

---

## Vibe code là gì — định nghĩa dùng trong repo này

**Vibe code** = AI làm hết, bạn nhận kết quả mà không làm gì và không hiểu gì.

**Không phải vibe code** = xem một ví dụ làm mẫu hoàn chỉnh, hỏi cho tới khi giải thích được bằng lời của mình, rồi **tự làm lại mà không nhìn**.

Ranh giới nằm ở chỗ **hiểu và kiểm soát được**: phần nào bạn chọn không tự viết lại thì vẫn phải giải thích được từng dòng, và vẫn phải qua bước 6 (Claude phá, bạn gỡ). Bỏ cả hai thì giao thức này trượt thành vibe code ngay.

---

## Đơn vị học: dự án, không phải bài

Một **dự án** là một hệ hoàn chỉnh từ thiết bị lên giao diện. Danh sách dự án từng chặng ở `CHANG-N-BAN-DO.md`. **Mọi file của dự án nằm gọn trong thư mục của nó** (xem quy tắc thư mục ở CHANG-1-BAN-DO.md). Chặng 1 là **một dự án** `du-an/he-thong/`, lớn dần qua sáu **nấc** P1–P6 (kiểu xoắn ốc); đặc tả từng nấc ở `du-an/he-thong/dac-ta/`, xong nấc thì gắn git tag.

- Một dự án **chỉ xong khi đạt hết mục "Đặc tả nghiệm thu"** trong file đặc tả (Chặng 1: đặc tả của từng nấc).
- Mỗi dự án chia thành vài **mốc**. Vòng lặp dưới đây chạy cho từng mốc.
- **Không có lý thuyết đọc trước.** Cần học gì thì học đúng lúc dự án đòi — từ bản làm mẫu, tài liệu chính thức, và câu hỏi của bạn.

---

## Vòng lặp một mốc — 7 bước

### Bước 1 — Mục tiêu và đoán trước (1–2 phút)

Claude nói mốc này sẽ làm gì. Bạn **đoán kết quả trước khi thấy nó chạy**: *"sửa dòng này thì build lại mất bao lâu?"*, *"`rm` container xong file còn không?"*

Kể cả đoán sai — **nhất là khi đoán sai**. Khoảng cách giữa cái bạn đoán và cái thật sự xảy ra chính là thứ bạn vừa học được. Không có điểm neo thì cuối mốc bạn sẽ có cảm giác "à cái này hiển nhiên mà" — cảm giác đó là ảo giác.

### Bước 2 — Claude làm mẫu

Code thật, **chạy thật**, giải thích từng dòng: dòng này làm gì, bỏ đi thì hỏng thế nào. Bản mẫu nằm trong thư mục riêng (`du-an/he-thong/mau/`, mỗi nấc một thư mục trọn vẹn), tách khỏi phần bạn tự làm.

### Bước 3 — Hỏi qua hỏi lại

Bạn hỏi cho tới khi **giải thích lại được bằng lời của mình**. Sau đó Claude hỏi ngược 2–3 câu để kiểm tra.

**Coi chừng ảo giác hiểu:** xem người khác làm và nghe giải thích trôi chảy rất dễ tạo cảm giác đã hiểu. Cảm giác đó chưa phải bằng chứng. Bằng chứng là bước 4 và 5.

### Bước 4 — Làm lại bài mẫu, không nhìn

**Bạn chọn phần nào làm lại.** Trước bước này, nói ra một câu: *"phần A, B tôi tự viết lại; phần C tôi chỉ đọc hiểu, vì ..."*. Nếu câu hỏi kiểm tra ở bước 3 lộ ra chỗ bạn hiểu lệch, Claude sẽ **gợi ý** thêm phần đó vào danh sách — nhưng quyết định vẫn là của bạn.

Với phần đã chọn: tự làm lại **đúng bài mẫu**, không mở bản của Claude. Làm **nhanh và gọn** — mục đích chỉ là kiểm tra bạn đã nắm cái vừa xem chưa. Chỗ nào quên là chỗ chưa hiểu thật: quay lại bước 3 ngay, khi còn nhớ.

### Bước 5 — Làm đề biến thể

Claude đưa một đề **hơi khác** bài mẫu: thêm một ràng buộc, đổi một chi tiết. Không chép theo trí nhớ được; phải hiểu mới làm được.

Phần nào bạn chọn tự viết thì tự viết. Phần còn lại có thể để AI viết — nhưng bạn **giải thích được từng dòng** và **tự nghĩ cách thử cho nó hỏng**.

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

Nhật ký **3–5 dòng** cho mốc, ghi vào `NHAT-KY.md` trong thư mục dự án (Chặng 1: `du-an/he-thong/NHAT-KY.md`): đoán gì, thật ra thế nào, số đo thật, câu còn chưa trả lời được, và **phần nào tự viết lại, phần nào chỉ đọc hiểu**. Rồi **bạn tự commit**.

**Quy tắc:** bạn tự quyết mốc đã xong hay chưa. Thứ duy nhất bắt buộc là **nhật ký và commit** — không commit = chưa xong. Thước đo cuối cùng vẫn là mục "Đặc tả nghiệm thu" của dự án: tới đó, mọi ô phải tích được bằng việc đã làm thật.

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

Vai 1 là vai Claude viết code đầy đủ cho bạn — và nó luôn đi kèm bước 4–6: bạn tự viết lại phần đã chọn, giải thích được phần còn lại, và gỡ được lỗi Claude cài vào.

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
