# Báo cáo đợt 1: 20 tranh Phục Hưng, giao diện mới

Mọi nội dung mới đều ở trạng thái **nháp** (`status: "draft"`). App bình thường không hiện nội dung nháp; nhóm duyệt xong mới bật lên.

## 1. Tiến độ từng tranh

| # | Tranh (thư mục) | Thông tin tranh | Kịch bản chatbot | Ghi chú |
|---|---|---|---|---|
| 1–5 | mona-lisa, arnolfini, madonna-pinks, red-turban, st-jerome | đã duyệt | đã duyệt | giữ nguyên, Mona Lisa không đổi một byte |
| 6 | leal-souvenir | đã duyệt | nháp, 118 câu | QA 0 lỗi |
| 7 | birth-of-venus | nháp | nháp, 111 câu / 390 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 8 | last-supper | nháp | nháp, 107 câu / 366 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 9 | the-ambassadors | nháp | nháp, 101 câu / 335 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 10 | creation-of-adam | nháp | nháp, 98 câu / 329 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 11 | school-of-athens | nháp | nháp, 100 câu / 329 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 12 | lady-with-an-ermine | nháp | nháp, 99 câu / 326 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 13 | primavera | nháp | nháp, 101 câu / 332 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 14 | netherlandish-proverbs | nháp | nháp, 98 câu / 321 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 15 | sistine-madonna | nháp | nháp, 97 câu / 321 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 16 | madonna-rolin | nháp | nháp, 96 câu / 320 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 17 | virgin-of-the-rocks | nháp | nháp, 96 câu / 320 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 18 | holy-trinity | nháp | nháp, 95 câu / 320 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 19 | flagellation-of-christ | nháp | nháp, 97 câu / 321 lựa chọn | QA 0 lỗi 0 cảnh báo |
| 20 | hunters-in-the-snow | chưa có | chưa có | chưa tải được, xem mục 3 |

**Tổng:** 19/20 tranh đã có đủ thông tin và kịch bản. Chạy `python tools/qa_script.py` cho cả 19 kịch bản: tất cả ĐẠT, 0 lỗi. 13 kịch bản mới không còn cảnh báo nào; các cảnh báo còn lại thuộc 4 kịch bản cũ viết tay (arnolfini, madonna-pinks, red-turban, st-jerome), nội dung các kịch bản ấy không bị đụng tới.

Mỗi kịch bản mới:
- Đi theo đúng luồng của Mona Lisa và Thánh Jerome: 4 chặng, các nhánh 2A–2E và 3A–3E, câu hỏi nối giữa các nhánh, thẻ tư liệu.
- Có 11–12 thẻ tư liệu. Mỗi thẻ ghi nguồn; những ý còn tranh cãi được đánh dấu `contested`.
- Đã chạy 500 lượt mô phỏng: 100% lượt đi tới kết thúc, không có lượt nào bị kẹt.

Thư mục mỗi tranh có `build_script.py`. Đó là file nguồn để sửa: sửa câu chữ trong file, rồi chạy `python content/paintings/<id>/build_script.py` để dựng lại `script.json` và chạy QA.

## 2. Việc cần nhóm kiểm tra

1. **Đọc lại kịch bản**, nhất là các thẻ tư liệu (`brief.json`): đối chiếu với `sources.json`.
2. **virgin-of-the-rocks** là bản ở **Louvre**: thiên thần chỉ tay, không có vầng hào quang. Bản ở London khác bản này.
3. **Toạ độ chi tiết và điểm chạm** của 13 tranh mới là tôi tự ước lượng khi xem ảnh. Mở app với chế độ hiện nháp rồi bấm thử từng số.
4. Phần phản hồi trong kịch bản mới đang ngắn hơn Mona Lisa (trung bình khoảng 60 ký tự so với 90). Đợt sau sẽ làm dày lên.

## 3. Lệnh cần chạy

```powershell
# Tải nốt tranh thứ 20 (tìm theo tên không ra vì Wikidata đặt tên khác)
python tools/crawl_paintings.py fetch --qids Q500985 --id hunters-in-the-snow

# Kiểm tra toàn bộ nội dung + thu nhỏ ảnh vào assets/
python tools/check_content.py

# Xem app có cả tranh nháp
$env:AURA_SHOW_DRAFTS = "1"; flet run main.py
```

**Duyệt một tranh:**
1. Trong `painting.json`, đổi `"status": "draft"` thành `"approved"`.
2. Với kịch bản: mở `script.json` và đặt `meta.reviewed = true`.
3. Chạy `python tools/make_script.py install <id>`. Lệnh này chỉ chạy được khi QA không có lỗi.

## 4. Giao diện (đã ghi vào máy)

- **Kho tranh:**
  - Lưới 2 cột kiểu tường tranh: tranh giữ tỉ lệ thật, dấu trang nổi trên ảnh, một màn xem được 4–6 tranh.
  - Nút **Lưới / Danh sách** cạnh số tác phẩm; app nhớ lựa chọn.
  - Đổi tab hoặc tìm kiếm thì danh sách chuyển bằng hiệu ứng mờ.
  - Phần đầu trang và dải "Tranh nổi bật" gọn hơn.
- **Highlight** (`aura/highlight.py`): tự động, không cần sửa dữ liệu.
  - Tên người và địa danh: đỏ rượu đậm.
  - Năm và thế kỷ: nền vàng như bút dạ quang.
  - Tên tác phẩm trong ngoặc kép: in nghiêng.
  - Muốn nhấn mạnh thêm chữ nào thì bọc trong `**…**`.
  - Áp dụng cho thẻ tư liệu, câu trả lời của AURA, Hỏi Aura, trang tác phẩm và trang chi tiết.
- **Animation:**
  - Chữ của AURA hiện từng đoạn, mờ dần rồi rõ và trượt nhẹ lên. Hiệu ứng do trình duyệt tự vẽ, nên mượt cả khi máy chủ chậm. Muốn dùng lại kiểu gõ từng chữ thì đặt `TYPEWRITER = True` trong `aura/screens/chat.py`.
  - Chạm vào tranh mở trang nhanh hơn: 90 ms thay vì 170 ms.
  - Trên máy tính, rê chuột lên thẻ tranh thì thẻ nhích nhẹ lên.
- Đã dựng thử Kho tranh (Lưới, Danh sách, Đã lưu), 19 trang tranh và 80 trang chi tiết bằng mô phỏng, không lỗi. **Chưa xem tận mắt trên Flet:** cần chạy app để duyệt giao diện.

## 5. Còn tồn đọng

- Xoá thư mục cũ `Chatbot/scripts/` sau khi thử app xong, vì nội dung đã chuyển sang `content/paintings/`.
- Mã kịch bản đã đổi tên theo thư mục, nên cuộc trò chuyện đang dở trên trình duyệt sẽ bắt đầu lại một lần.
- `aura/topics.py` (chủ đề Hỏi Aura) vẫn viết cứng trong code, chưa chuyển sang `content/`.
- `chat_branches` trong `painting.json` của tranh mới chưa có; sẽ thêm khi kịch bản được duyệt.
