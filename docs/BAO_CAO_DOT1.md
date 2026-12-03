# Báo cáo đợt 1: 20 tranh Phục Hưng, giao diện mới

Cập nhật 2026-12-03: **19 tranh đã duyệt và hiện trong app**, mỗi tranh có kịch bản chatbot riêng. Chỉ còn tranh 20 chưa tải được.

## 1. Tiến độ từng tranh

| # | Tranh (thư mục) | Thông tin tranh | Kịch bản chatbot | Ghi chú |
|---|---|---|---|---|
| 1–5 | mona-lisa, arnolfini, madonna-pinks, red-turban, st-jerome | đã duyệt | đã duyệt | giữ nguyên kịch bản, 2 câu quiz |
| 6 | leal-souvenir | đã duyệt | đã duyệt, 119 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 7 | birth-of-venus | đã duyệt | đã duyệt, 114 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 8 | last-supper | đã duyệt | đã duyệt, 110 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 9 | the-ambassadors | đã duyệt | đã duyệt, 104 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 10 | creation-of-adam | đã duyệt | đã duyệt, 101 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 11 | school-of-athens | đã duyệt | đã duyệt, 103 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 12 | lady-with-an-ermine | đã duyệt | đã duyệt, 102 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 13 | primavera | đã duyệt | đã duyệt, 104 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 14 | netherlandish-proverbs | đã duyệt | đã duyệt, 101 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 15 | sistine-madonna | đã duyệt | đã duyệt, 100 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 16 | madonna-rolin | đã duyệt | đã duyệt, 100 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 17 | virgin-of-the-rocks | đã duyệt | đã duyệt, 99 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 18 | holy-trinity | đã duyệt | đã duyệt, 99 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 19 | flagellation-of-christ | đã duyệt | đã duyệt, 101 câu | QA 0 lỗi 0 cảnh báo, 2 câu quiz |
| 20 | hunters-in-the-snow | chưa có | chưa có | chưa tải được, xem mục 3 |

**Tổng:** 19/20 tranh đã duyệt (`python tools/check_content.py`: 19 ✓, mọi kịch bản QA đạt).

Mỗi kịch bản mới:
- Lấy Mona Lisa và Thánh Jerome làm mẫu về **cách hỏi** (4 chặng, nhánh 2A–2E và 3A–3E, câu hỏi nối giữa các nhánh, thẻ tư liệu), nội dung viết riêng cho từng tranh.
- Có 11–12 thẻ tư liệu, mỗi thẻ ghi nguồn; ý còn tranh cãi được đánh dấu `contested`.
- 500 lượt mô phỏng: 100% đi tới kết thúc, không lượt nào kẹt. Phản hồi trung bình 75–90 ký tự, ngang Mona Lisa.
- `meta.artwork` có đủ dữ kiện viết tay: tên gốc, năm sinh–mất họa sĩ, chất liệu, kích thước, số kiểm kê, đặc điểm nhận diện. Tranh Flagellation chưa xác minh được số kiểm kê của bảo tàng Urbino. Bích họa không có số kiểm kê riêng.
- Nhận diện bằng camera: thử với ảnh giả lập chụp nghiêng, mờ, nén JPEG thì nhận đúng cả 19/19.

Thư mục mỗi tranh có `build_script.py` (riêng Léal là `build_leal.py`). Đây là file nguồn để sửa: sửa câu chữ trong file, rồi chạy `python content/paintings/<id>/build_script.py` để dựng lại `script.json` và chạy QA. Dựng lại vẫn **giữ trạng thái đã duyệt và khối `meta.artwork`**. Sau đó chạy `python -m Chatbot.sync_artwork` nếu có sửa toạ độ trong `painting.json`.

## 2. Việc nhóm nên xem lại

1. **virgin-of-the-rocks** là bản ở **Louvre**: thiên thần chỉ tay, không có vầng hào quang. Bản ở London khác bản này.
2. **Toạ độ chi tiết và điểm chạm** đã được soát trên ảnh. Nên bấm thử thêm trên điện thoại thật.
3. Cả 19 tranh đều có 2 câu quiz (`quiz` trong `painting.json`); câu nào có `why_crop` thì phần "Vì sao?" hiện vùng ảnh minh hoạ (khung khoảng 1,9 : 1, giữ mép trên).

## 3. Lệnh cần chạy

```powershell
# Tải nốt tranh thứ 20 (tìm theo tên không ra vì Wikidata đặt tên khác)
python tools/crawl_paintings.py fetch --qids Q500985 --id hunters-in-the-snow

# Kiểm tra toàn bộ nội dung + thu nhỏ ảnh vào assets/
python tools/check_content.py
```

**Duyệt một tranh mới:**
1. Với kịch bản: mở `script.json` và đặt `meta.reviewed = true`.
2. Chạy `python tools/make_script.py install <id>`. Lệnh này chỉ chạy được khi QA không có lỗi, và tự đổi `painting.json` sang `approved`.
3. Chạy `python -m Chatbot.sync_artwork` và `python -m aura.vision` (dữ liệu nhận diện camera).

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

- Tranh 20 (hunters-in-the-snow) chưa tải được.
- `aura/topics.py` (chủ đề Hỏi Aura) vẫn viết cứng trong code, chưa chuyển sang `content/`.
- Kịch bản đã dựng lại nên mã kịch bản đổi: cuộc trò chuyện đang dở về các tranh này trên trình duyệt sẽ bắt đầu lại một lần.
