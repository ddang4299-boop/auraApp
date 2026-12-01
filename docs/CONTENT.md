# Kho tranh AURA: cách lưu và cách thêm tranh

**Mỗi bức tranh là một thư mục** trong `content/paintings/`. App đọc thư mục khi khởi động.
**Thêm, sửa hay gỡ một bức tranh không cần sửa bất kỳ file code nào.**

```
content/paintings/
├── mona-lisa/
│   ├── painting.json        thông tin tranh, chi tiết + tọa độ, quiz, câu hỏi nhanh   (BẮT BUỘC)
│   ├── script.json          kịch bản hội thoại Socrates                               (tuỳ chọn)
│   └── script.hints.json    chip gợi ý cho kịch bản                                   (tuỳ chọn)
├── leal-souvenir/
│   ├── painting.json
│   ├── image.jpg            ảnh tranh (app tự thu nhỏ, chép sang assets/paintings/)
│   ├── script.json
│   ├── sources.json         nguồn đã crawl: Wikidata, Wikipedia, bảo tàng (app không đọc)
│   └── brief.json           hồ sơ biên soạn kịch bản (app không đọc)
└── <tranh mới>/ …
```

| Ai đọc | Đọc gì |
|---|---|
| Kho tranh, Tổng quan, Chi tiết, Quiz, Scan, Hỏi Aura | `painting.json` + ảnh (qua `aura/data.py`) |
| Chatbot | `script.json`, `script.hints.json` (qua `Chatbot/library.py`) |
| Không ai (chỉ để biên soạn, kiểm chứng) | `sources.json`, `brief.json`, `qa_report.json` |

## Thêm một bức tranh

1. **Lấy dữ liệu + ảnh**:
   `python tools/crawl_paintings.py fetch --search "Tên tranh" --id ten-tranh`
   (hoặc tự tạo thư mục `content/paintings/ten-tranh/`, chép ảnh vào `image.jpg`, viết `painting.json`).
2. **Viết nội dung** trong `painting.json` (mô tả, điểm quan sát, chi tiết + tọa độ...). Có thể dùng hồ sơ + kịch bản
   (`brief.json`, `script.json`) theo `docs/SCRIPT_SPEC.md`.
3. **Kiểm tra**: `python tools/check_content.py ten-tranh`.
4. **Duyệt**: đổi `"status": "draft"` thành `"status": "approved"` trong `painting.json`
   (kịch bản: `python tools/make_script.py install ten-tranh` sau khi đã đọc thử).
5. **Đưa lên**: chạy `python tools/check_content.py` cho cả kho, commit, push. Render tự deploy.

Gỡ một tranh: đổi `status` thành `archived` (giữ lại dữ liệu) hoặc xoá thư mục.
Xem thử bản nháp trên máy mình: đặt biến môi trường `AURA_SHOW_DRAFTS=1` rồi chạy app.

## painting.json

```json
{
  "id": "leal-souvenir",                 // = tên thư mục (chữ thường, gạch ngang)
  "status": "approved",                  // draft | approved | archived. App chỉ hiện approved
  "order": 50,                           // thứ tự trong Kho tranh (nhỏ trước). Bỏ trống = cuối danh sách
  "title": "Chân dung một người đàn ông",
  "artist": "Jan van Eyck",
  "year": "1432",
  "museum": "National Gallery, London",
  "image": "image.jpg",                  // ảnh trong thư mục tranh, hoặc đường dẫn trong assets/ (vd images/x.jpg)
  "aspect": 0.5563,                      // rộng / cao; check_content.py tự điền nếu thiếu
  "tag": "Viên ngọc ẩn",                 // nhãn trên thẻ tranh
  "filters": ["Viên ngọc ẩn", "Phục Hưng phương Bắc"],   // nhóm lọc; nhóm mới tự thành tab mới
  "read_time": "2 phút",
  "teaser": "Một dòng chữ khắc trên đá: lời nhắn gửi cho ai?",
  "seeing": "Mô tả những gì nhìn thấy (2–4 câu)",
  "look_points": [{"title": "Đọc bờ tường", "text": "Gợi ý quan sát…"}],
  "story": "Câu chuyện phía sau bức tranh",
  "word": ["Một từ mới: trompe-l'œil", "Giải thích…"],
  "footnote": ["[1] Nguồn…", "nationalgallery.org.uk ↗"],
  "url": "https://…",                    // trang tác phẩm của bảo tàng
  "aliases": ["Léal Souvenir", "Timotheos"],   // tên khác để Hỏi Aura nhận ra (không trùng giữa các tranh)
  "quick_prompts": ["“Leal Souvenir” nghĩa là gì?"],
  "details": {                           // vùng chi tiết; tọa độ [x0, y0, x1, y1] theo tỉ lệ 0..1 của ảnh
    "parapet": {"title": "Dòng chữ trên bờ tường", "crop": [0.05, 0.74, 0.95, 0.98],
                "location": "Bờ tường đá ở phần dưới bức tranh.", "note": "Hãy đọc chậm từng chữ…",
                "kicker": "Nhìn kỹ một chút", "chat_crop": null}
  },
  "hotspots": [{"n": 1, "x": 0.50, "y": 0.85, "detail": "parapet"}],
  "quiz": [{"text": "…?", "options": ["A", "B", "C"], "correct": 1, "why": ["…"], "why_crop": null, "source": ""}],
  "chat_branches": {"BRANCH_2D": "parapet"},   // nhánh kịch bản -> chi tiết, để chat tự đính kèm ảnh vùng đó
  "chat_focus": {}                             // câu hỏi kịch bản -> ảnh chuyên biệt (thí nghiệm thị giác)
}
```

Chỉ `id`, `title`, `artist` và ảnh là bắt buộc. Các trường khác thiếu thì app hiện phần đó trống.
Trường lạ (vd `wikidata_qid`, `image_source` do crawl ghi) được giữ lại, app bỏ qua.
Một `painting.json` lỗi chỉ làm app **bỏ qua bức đó** (in cảnh báo), các bức khác vẫn chạy.

## Kịch bản

`script.json` theo đúng cấu trúc trong `docs/SCRIPT_SPEC.md`. `meta.status = "draft"` thì app chưa dùng: tranh chạy
bằng engine chung (`Chatbot/generic.py`), dựng lộ trình từ `painting.json`.
Kiểm thử: `python tools/qa_script.py content/paintings/<id>/script.json`.

## Không còn dùng

- `aura/data.py` không còn chứa nội dung tranh; nó chỉ ĐỌC thư mục trên.
- `Chatbot/scripts/` (kiểu cũ): kịch bản đã chuyển vào thư mục từng tranh. Nếu folder cũ còn, app chỉ dùng nó cho
  tranh chưa có `script.json` mới; có thể xoá folder này.
