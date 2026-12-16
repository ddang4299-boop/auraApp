# Nội dung AURA: cách lưu, thêm tranh, sửa trang Khám phá

**Mọi nội dung nằm trong thư mục `content/`.** App đọc thư mục này khi khởi động.
**Thêm, sửa hay gỡ một bức tranh, một mốc thời gian, một khái niệm đều không cần sửa file code nào.**
Khi kho lớn (hàng trăm, hàng nghìn bức), app đọc nhanh hơn qua `catalog.db`, một bản tổng hợp dựng từ chính các
thư mục này (xem [catalog.db](#catalogdb-cho-kho-lớn)). Thư mục `content/` vẫn là dữ liệu gốc.

```
content/
├── paintings/                       KHO TRANH: mỗi bức tranh một thư mục
│   ├── mona-lisa/
│   │   ├── painting.json            thông tin tranh, chi tiết + tọa độ, quiz, câu hỏi nhanh   (BẮT BUỘC)
│   │   ├── image.jpg                ảnh tranh (ảnh gốc, càng nét càng tốt)                    (BẮT BUỘC)
│   │   ├── script.json              kịch bản hội thoại Socrates                               (tuỳ chọn)
│   │   └── script.hints.json        chip gợi ý cho kịch bản                                   (tuỳ chọn)
│   ├── leal-souvenir/
│   │   ├── …                        như trên, cộng thêm:
│   │   ├── sources.json             nguồn đã crawl: Wikidata, Wikipedia, bảo tàng (app không đọc)
│   │   └── brief.json               hồ sơ biên soạn kịch bản (app không đọc)
│   └── <tranh mới>/ …
├── templates/
│   └── script_template.json         khuôn chung cho kịch bản mới + danh sách tranh làm ví dụ (xem docs/SCRIPT_SPEC.md)
└── explore/                         TRANG KHÁM PHÁ
    ├── page.json                    tiêu đề lớn, lời giới thiệu, "Phục Hưng là gì?", nguồn tham khảo
    ├── periods.json                 các chặng của Phục Hưng
    ├── timeline.json                dòng thời gian
    ├── concepts.json                khái niệm chính
    ├── facts.json                   thẻ "Bạn có biết?"
    └── images/                      ảnh minh hoạ cho các mục trên
```

| Ai đọc | Đọc gì |
|---|---|
| Kho tranh, Tổng quan, Chi tiết, Quiz, Scan, Hỏi Aura | `painting.json` + ảnh (qua `aura/catalog.py` → `aura/data.py`) |
| Chatbot | `script.json`, `script.hints.json` (qua `Chatbot/library.py`; danh sách + nội dung kịch bản lấy từ `catalog.db` nếu có) |
| Trang Khám phá, Dòng thời gian, Khái niệm, màn chờ khi Scan | `content/explore/` (qua `aura/topics.py`) |
| Không ai (chỉ để biên soạn, kiểm chứng) | `sources.json`, `brief.json`, `qa_report.json`, `team_script.json`, `team_import.json`, `feedback.json` |

**Sau mỗi lần sửa nội dung**, chạy `python tools/check_content.py`. Công cụ báo lỗi (nếu có) và tạo bản ảnh
thu nhỏ cho app trong `assets/paintings/`, `assets/explore/`. Commit cả thư mục `content/` lẫn hai thư mục ảnh đó.

### Ảnh: vì sao có hai bản

App web chỉ phát được file trong `assets/`, nên ảnh gốc trong `content/` có một "bản phát hành" thu nhỏ ở
`assets/<nhóm>/<tên>.<mã>.jpg` (`<mã>` = 8 ký tự đầu mã sha1 của ảnh gốc, ví dụ `mona-lisa.baea7494.jpg`).
- Bạn chỉ làm việc với ảnh trong `content/`. Thư mục `assets/paintings/` và `assets/explore/` do công cụ tạo:
  **không sửa tay**.
- Thay ảnh gốc thì mã đổi, tên bản phát hành đổi theo: app không bao giờ dùng nhầm ảnh cũ. Bản cũ được
  `check_content.py` tự xoá.
- Quên chạy công cụ thì app vẫn hiện ảnh (tạm dùng nguyên ảnh gốc, nặng hơn) và in nhắc nhở lúc khởi động.
- Tranh còn có **ảnh thẻ** `assets/paintings/w400/<tên>.<mã>.webp` (WebP rộng 400 px, ~26 KB thay vì ~400 KB),
  dùng cho thẻ ở Kho tranh (lưới, danh sách, Tranh nổi bật). Xem lớn, phóng chi tiết, quiz, Scan vẫn dùng bản
  phát hành. `check_content.py` tạo và dọn ảnh thẻ như bản phát hành; chưa có thì thẻ dùng bản phát hành như cũ.

## Thêm một bức tranh

1. **Lấy dữ liệu + ảnh**:
   `python tools/crawl_paintings.py fetch --search "Tên tranh" --id ten-tranh`
   (hoặc tự tạo thư mục `content/paintings/ten-tranh/`, chép ảnh vào `image.jpg`, viết `painting.json`).
2. **Viết nội dung** trong `painting.json` (mô tả, điểm quan sát, chi tiết + tọa độ...). Có thể dùng hồ sơ + kịch bản
   (`brief.json`, `script.json`) theo `docs/SCRIPT_SPEC.md`.
3. **Kiểm tra**: `python tools/check_content.py ten-tranh`.
4. **Cấu hình chatbot**: mục `"chatbot"` trong `painting.json` (xem bên dưới). Sinh kịch bản bằng `make_script.py` /
   `script_kit.py` thì công cụ tự ghi gợi ý; xem lại bằng `python tools/make_script.py chatbot ten-tranh`
   (`--force` để ghi đè bằng gợi ý mới). Gợi ý chỉ là điểm xuất phát: đọc lại danh sách tư liệu `C1…Cn` và sửa.
5. **Duyệt**: đổi `"status": "draft"` thành `"status": "approved"` trong `painting.json`
   (kịch bản: `python tools/make_script.py install ten-tranh` sau khi đã đọc thử).
6. **Scan**: `python -m aura.vision` để tính sẵn điểm nhận diện cho tranh mới (không chạy thì máy chủ tự tính
   lúc khởi động, chậm hơn).
7. **Catalog** (nếu đang dùng `catalog.db` trên máy): `python tools/build_catalog.py`. Không chạy cũng được: app trên
   máy tự build tăng dần lúc khởi động khi đã có `catalog.db`.
8. **Đưa lên**: chạy `python tools/check_content.py` cho cả kho, commit, push. Render tự deploy và tự dựng
   `catalog.db` ở bước build (`render.yaml`). **Không commit `catalog.db`** (đã có trong `.gitignore`).

Gỡ một tranh: đổi `status` thành `archived` (giữ lại dữ liệu) hoặc xoá thư mục.
Xem thử bản nháp trên máy mình: đặt biến môi trường `AURA_SHOW_DRAFTS=1` rồi chạy app.

## catalog.db cho kho lớn

`catalog.db` (SQLite, ở thư mục gốc dự án) là bản tổng hợp của `content/paintings/`: thông tin tranh, nhóm lọc, chi
tiết, nguồn, kịch bản đã kiểm tra, bảng tìm kiếm không dấu. Nhờ nó, app không phải đọc từng thư mục và tính mã từng
ảnh mỗi lần khởi động (1000 bức: nạp dữ liệu 3,6 s → 0,5 s; mở chat lần đầu 5 s → 0,08 s).

```
python tools/build_catalog.py            # build tăng dần: chỉ xử lý thư mục mới / đã sửa, xoá bức đã mất (vài trăm ms)
python tools/build_catalog.py --full     # build lại từ đầu
python tools/build_catalog.py --drafts   # gồm cả bản nháp (dùng cùng AURA_SHOW_DRAFTS=1)
```

- **Không bắt buộc.** Chưa có `catalog.db` thì app đọc thẳng thư mục như trước. Hai cách cho cùng dữ liệu.
- **Không commit** `catalog.db`: nó được dựng lại từ `content/` bất cứ lúc nào. Render dựng nó ở bước build.
- **Trên máy mình**: đã có `catalog.db` thì mỗi lần app khởi động sẽ tự build tăng dần cho kịp thư mục tranh. Tắt:
  `AURA_CATALOG_AUTOBUILD=0`. Không dùng catalog: `AURA_CATALOG=off`. Dùng file khác: `AURA_CATALOG=<đường dẫn>`.
- **Khi app không dùng catalog** (in lý do lúc khởi động, rồi đọc thư mục): file hỏng, catalog dựng bằng phiên bản
  công cụ khác, dựng cho thư mục tranh khác, hoặc khác tuỳ chọn bản nháp (`AURA_SHOW_DRAFTS`). Trên máy mình app tự
  build lại; trên máy chủ thì đọc thư mục cho tới lần deploy sau.
- **Lỗi khi build**: `painting.json` lỗi → bỏ qua bức đó; `script.json` lỗi → vẫn giữ bức tranh, chat dùng kịch bản
  chung (giống khi đọc thư mục). Mỗi lần build đều in lại các lỗi còn tồn tại.
- Dữ liệu của người dùng (tranh đã lưu, tiến độ, cảm nhận) **không** nằm trong `catalog.db`.
- **Năm sinh, năm mất họa sĩ** (bảng `artists`: `born`, `died`, `lifespan`) lấy từ `content/artists.json`, khoá là
  tên họa sĩ đúng như trường `artist` trong `painting.json`. Thêm tranh của họa sĩ mới thì thêm một dòng vào file
  này; build sẽ in tên họa sĩ còn thiếu.

Ảnh WebP w400 cho thẻ Kho tranh đã nằm trong `assets/paintings/w400/` (xem phần Ảnh ở trên). Chuẩn bị cho kho rất
lớn: `python tools/make_thumbs.py` tạo thêm WebP w1600 (và w400) vào `build/images/` (không commit, app chưa dùng). Đề xuất đưa ảnh ra khỏi Git: [DE_XUAT_ANH.md](DE_XUAT_ANH.md).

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
  "image": "image.jpg",                  // tên file ảnh trong thư mục tranh (bỏ trống = image.jpg)
  "aspect": 0.5563,                      // rộng / cao; check_content.py tự điền nếu thiếu
  "tag": "Viên ngọc ẩn",                 // nhãn trên thẻ tranh
  "filters": ["Viên ngọc ẩn", "Phục Hưng phương Bắc"],   // nhóm lọc; nhóm mới tự thành tab mới
  "read_time": "2 phút",
  "teaser": "Một dòng chữ khắc trên đá: lời nhắn gửi cho ai?",   // câu hỏi ở mục "Câu hỏi hôm nay"
  "crops": {"teaser": [0.0, 0.1, 1.0, 0.5]},   // (tuỳ chọn) vùng ảnh cho "Câu hỏi hôm nay"; thiếu = chi tiết đầu tiên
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
  "chat_focus": {},                            // câu hỏi kịch bản -> ảnh chuyên biệt (thí nghiệm thị giác)
  "chatbot": {                                 // cấu hình chatbot RIÊNG của tranh này (xem mục bên dưới)
    "background_contexts": ["C1", "C2", "C11"],
    "technique_contexts": ["C6", "C8", "C11"],
    "technique_keywords": ["như khắc", "chữ khắc", "tỉ mỉ"]
  }
}
```

Chỉ `id`, `title`, `artist` và ảnh là bắt buộc. Các trường khác thiếu thì app hiện phần đó trống.
Tranh có `order` nhỏ nhất là **tranh mặc định**: màn chào và hướng dẫn lần đầu dùng ảnh của nó, với vùng ảnh
`crops.welcome` và `crops.onboarding` (thiếu thì dùng `crops.teaser`). Hướng dẫn lần đầu cũng hiện 3 bức kế tiếp.
Trường lạ (vd `wikidata_qid`, `image_source` do crawl ghi) được giữ lại, app bỏ qua.
Một `painting.json` lỗi chỉ làm app **bỏ qua bức đó** (in cảnh báo), các bức khác vẫn chạy.

## Kịch bản

`script.json` theo đúng cấu trúc trong `docs/SCRIPT_SPEC.md`. `meta.status = "draft"` thì app chưa dùng: tranh chạy
bằng engine chung (`Chatbot/generic.py`), dựng lộ trình từ `painting.json`.
Kiểm thử: `python tools/qa_script.py content/paintings/<id>/script.json`.

### Kịch bản do nhóm tự viết (`team_script.json`)

Lady with an Ermine, School of Athens và Landscape with the Fall of Icarus dùng kịch bản nhóm tự viết theo định dạng
riêng. Trong thư mục tranh:

| File | Là gì |
|---|---|
| `team_script.json` | Kịch bản gốc của nhóm, **nguồn duy nhất để sửa** câu hỏi, lựa chọn, đường đi, tư liệu |
| `team_import.json` | Cấu hình chuyển đổi: chỗ chỉnh đường đi, tên tiếng Việt của thẻ tư liệu (`context_topics`), từ khoá gọi tư liệu (`context_rules`), câu gợi ý mở đầu |
| `feedback.json` | Câu phản hồi cho từng lựa chọn (`"Q2A.1#B"`) và từng câu (`"Q2A.1"`); do Claude viết, nhóm nên đọc lại |
| `script.json` | **Sinh tự động**, đừng sửa tay (lần chuyển sau sẽ ghi đè) |

Sửa xong một trong ba file đầu thì chạy:

```
python tools/import_team_script.py <id>          # hoặc --all; thêm --check để chỉ xem, không ghi
python -m Chatbot.sync_artwork                    # chép lại toạ độ ảnh vào kịch bản
python tools/check_content.py
```

Kịch bản loại này có `meta.source.kind = "team_script"`: `qa_script.py` chỉ cảnh báo (không báo lỗi) khi nó khác
khuôn kịch bản sinh tự động (số nhánh, lối ra ở Q2.F, Q4.5…), và engine không tự bỏ qua câu mở nhánh khi người
xem bấm một lựa chọn.

### Cấu hình chatbot riêng của từng tranh (`"chatbot"`)

Mỗi kịch bản có danh sách tư liệu `C1…Cn` riêng, và số thứ tự **không** mang nghĩa chung (C8 của Mona Lisa là
"Danh tiếng", của Các vị sứ thần là "Sàn nhà khảm"). Vì vậy mỗi tranh tự khai báo, code chung không đoán theo số:

| Khoá | Dùng để | Cách chọn |
|---|---|---|
| `background_contexts` | Mục tư liệu **luôn gửi kèm AI** khi người xem gõ câu hỏi tự do, để AI trả lời câu như "cô ấy là ai", "tranh giờ ở đâu" bằng điều có thật | Theo thứ tự: ai / cái gì → ai vẽ, khi nào → tranh đang ở đâu. Hai mục đầu gửi nguyên văn, các mục sau chỉ gửi câu đầu, nên mục cuối nên có câu đầu nói nơi lưu giữ |
| `technique_contexts` | Thẻ tư liệu được tính cho tiêu chí **"Kỹ thuật & Bút pháp"** khi người xem đã mở | Các mục nói về cách vẽ của chính bức này (chất liệu, phối cảnh, ánh sáng, nét vẽ…) |
| `technique_keywords` | Từ người xem nói ra cho thấy đã để ý cách vẽ (cũng tính cho tiêu chí trên) | Từ đặc trưng của bức này; các từ chung (bóng, ánh sáng, bố cục, màu, chiều sâu) đã có sẵn cho mọi tranh |

- Để ở `painting.json` chứ không ở `script.json`: sửa cấu hình **không làm mất** các cuộc trò chuyện người dùng đã lưu.
- Thiếu mục `"chatbot"` thì app tự chọn theo **chủ đề** các mục tư liệu (vd chủ đề có "danh tính", "nơi lưu giữ"),
  nhưng có thể chọn sai hoặc không ra thẻ kỹ thuật nào: `check_content.py` sẽ nhắc. Nên khai báo khi thêm tranh.
- Tranh chưa có kịch bản (dùng engine chung) chỉ dùng `technique_keywords`.

Tọa độ trong `painting.json` cũng được chép vào `meta.artwork` của kịch bản: sửa tọa độ xong chạy
`python -m Chatbot.sync_artwork`. Lưu ý: ghi lại kịch bản làm mất các cuộc trò chuyện người dùng đã lưu về
bức tranh đó (app nhận ra kịch bản đã đổi), nên gom thay đổi lại rồi mới chạy.

## Trang Khám phá (`content/explore/`)

Mỗi file có vài dòng chữ chung ở đầu và danh sách `"items"`. **Thứ tự trên màn hình = thứ tự trong danh sách.**
Khoá bắt đầu bằng `_` (như `_ghi_chu`) là ghi chú cho người sửa, app bỏ qua.

| File | Chữ chung | Mỗi mục trong `items` |
|---|---|---|
| `page.json` | `headline` (tiêu đề lớn, `\n` = xuống dòng), `subtitle`, `intro` {`title`, `short`, `more`: [đoạn…]}, `reference` | (không có) |
| `periods.json` | `title` (tiêu đề khối), `kind_name` (nhãn trên trang chi tiết) | một chặng |
| `timeline.json` | `title`, `kind_name`, `range` ("1300 – 1600"), `summary`, `page_intro` (`{n}` = số mốc) | một mốc; `"on_home": true` = hiện trên khối đỏ |
| `concepts.json` | `title`, `kind_name`, `page_title`, `page_intro` | một khái niệm; `"on_home": true` = hiện ngay trên trang Khám phá |
| `facts.json` | `title` ("Bạn có biết?") | `{"title": câu hỏi, "short": trả lời ngắn, "more": giải thích thêm}` |

Một mục (chặng / mốc / khái niệm):

```json
{
  "id": "t-1503",                       // duy nhất trong cả 3 file; là đường dẫn /topic/t-1503 (đổi id = đổi đường dẫn)
  "label": "1503",                      // nhãn nhỏ; ở dòng thời gian, năm 4 chữ số trong nhãn hiện trên khối đỏ
  "title": "Leonardo bắt đầu vẽ Mona Lisa",
  "short": "Một câu tóm tắt cho thẻ nhỏ.",
  "body": ["Đoạn 1 của trang chi tiết.", "Đoạn 2."],
  "look": "Gợi ý \"Nhìn kỹ\" (quan sát chính ảnh minh hoạ).",
  "image": "trinity.jpg",               // ảnh trong content/explore/images/ …
  "painting": "mona-lisa",              // … HOẶC dùng ảnh của một bức trong Kho tranh (chọn một trong hai)
  "aspect": 0.62,                       // rộng / cao; check_content.py tự điền
  "crop": [0.0, 0.1, 1.0, 0.55],        // vùng ảnh cho thẻ nhỏ, [x0, y0, x1, y1] theo tỉ lệ 0..1
  "caption": "Tác giả, tên tranh, năm, nơi lưu giữ.",
  "link": {"text": "Xem Mona Lisa", "to": "/painting/mona-lisa"},   // (tuỳ chọn) nút ở cuối trang chi tiết
  "on_home": true,
  "years": [1400, 1489]                 // (chỉ chặng) khoảng năm: tranh có năm vẽ đầu tiên trong khoảng này
}                                       //   thuộc chặng đó (% khám phá theo chặng ở trang cá nhân)
```

Chỉ `id` và `title` là bắt buộc. Mục dẫn tới một bức tranh chưa `approved` thì hiện không ảnh, không nút.
**Thêm một mốc thời gian**: chép một mục có sẵn trong `timeline.json`, dán vào đúng chỗ theo năm, đổi `id` và nội
dung, bỏ ảnh vào `content/explore/images/`, chạy `python tools/check_content.py`.
Một file lỗi cú pháp chỉ làm phần đó trống (app in cảnh báo), các phần khác vẫn chạy.

## Không còn dùng

- `aura/data.py`, `aura/topics.py` không còn chứa nội dung; chúng chỉ ĐỌC thư mục `content/`.
- `Chatbot/scripts/`, `assets/images/<tranh>.jpg`, `assets/images/home/` (kiểu cũ) đã chuyển vào `content/`.
