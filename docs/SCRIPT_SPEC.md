# Đặc tả kịch bản Socratic AURA

Đặc tả này được rút ra từ **2 kịch bản viết tay làm chuẩn**:
- `Mona_Lisa.json`: chân dung, 121 câu hỏi, 433 lựa chọn, 9 mục tư liệu.
- `Landscape_with_St_Jerome.json`: phong cảnh có nhân vật, 153 câu hỏi, 640 lựa chọn, 13 mục tư liệu.

Các quy tắc định tuyến lấy từ `Chatbot/engine.py`. Mọi kịch bản sinh tự động phải theo đúng đặc tả này.

**Hai kịch bản trên chỉ là VÍ DỤ để học cách viết, không phải nguồn để chép.** Mỗi kịch bản mới viết nội dung của
chính bức tranh đó; không câu hỏi, lựa chọn hay tư liệu nào của tranh ví dụ được đưa sang. Phần khung dùng chung
(luật, câu "nhập tự do", câu chuyển chặng Q2.F, khung Stage 4…) nằm trong file khuôn trung tính
`content/templates/script_template.json` (mục `skeleton`), cùng danh sách tranh ví dụ (`examples`) và ngưỡng QA
(`qa_thresholds`). Đổi hay thêm tranh ví dụ = sửa file khuôn, không sửa code. `tools/qa_script.py` kiểm tra tự động từng điểm có đánh dấu **[QA]**.

> Ghi chú về số lượng: "hơn 400" là số *lựa chọn* (options), không phải số câu hỏi. Mỗi kịch bản chuẩn có khoảng **120–150 câu hỏi** và **430–640 lựa chọn**.

---

## 1. Khung tổng thể

```
OPENING (engine tự tạo: "bạn mong muốn tìm hiểu gì?")
  └─► STAGE_1  Ấn tượng đầu     Q1 (cảm xúc) ─► Q1.1_X (chi tiết gợi cảm xúc đó) ─► nhánh Stage 2
  └─► STAGE_2  Khám phá thị giác 5 nhánh 2A–2E, mỗi nhánh = 1 vùng / khía cạnh nhìn thấy được
         │        mọi lần rời nhánh 2 để sang nhánh 3 → engine buộc đi qua Q2.F (exit hook)
         └─ Q2.F  6 lựa chọn cố định: đào sâu / chi tiết khác / so sánh / ý nghĩa / quay lại Q1 / kết thúc
  └─► STAGE_3  Diễn giải & bối cảnh  5 nhánh 3A–3E
  └─► STAGE_4  Nhìn lại            Q4.1 ─► Q4.2_X … ─► Q4.5 ─► END AUTO_ASSESSMENT
```

Khóa gốc bắt buộc **[QA]**: `meta`, `general_rules`, `ai_behavior`, `navigation_schema`, `context_database`, `stages`, `end_nodes`.

## 2. Điều hướng (theo engine)

- Mọi `next` có dạng `{type, id}`. `type` là một trong `question | branch | stage | end | dynamic`; riêng `dynamic` dùng khóa `rule`. **[QA]** Mọi đích phải tồn tại.
- Thứ tự ưu tiên khi chuyển câu: `option.next` → `conditional_next` (AI nhận ra điều kiện) → `alternative_next` → `routing_rules` → `default_next` → lựa chọn gần nghĩa nhất → `Q2.F`.
- **[QA]** Mỗi câu hỏi phải có đường đi tiếp. Nghĩa là: hoặc có `default_next`, hoặc **mọi** lựa chọn đều có `next`. Câu có lựa chọn thiếu `next` mà không có `default_next` sẽ bị engine đẩy về Q2.F, đây là lỗi luồng.
- Dynamic rules hợp lệ: `return_current_branch`, `open_unexplored_branch_list`, `cross_branch_questions`, `pending_stage3_branch`, `q1_1_by_emotion`, `branch_by_detail_in_free_input`, `revisit_branch_of_selected_detail`, `explore_new_detail_or_3c`.
- Engine tự lo các việc sau, kịch bản **không** cần viết:
  - Chèn Q2.F khi đi từ nhánh 2 sang nhánh 3.
  - Không hỏi lại câu đã trả lời.
  - Quay về Stage 4 sau khi người dùng quay lại một nhánh (revisit).
  - Câu thứ hai khi người xem "bí".

## 3. Stage 1: Ấn tượng đầu

| Nút | Quy tắc |
|---|---|
| `Q1` | `choice_with_free_input`, **8–9 lựa chọn** (có `max_options_exception`). 6–7 cảm xúc *đặc thù của bức tranh* (Mona Lisa: bình yên, bí ẩn, buồn…; St Jerome: hùng vĩ, hoang vu, "như đang kể chuyện"…), sau đó **1 lựa chọn "Không có cảm xúc đặc biệt"** và **cuối cùng là "Cảm nhận khác (free input)"**. **[QA]** Engine nhận diện hai lựa chọn này bằng regex `không có cảm xúc\|khó xác định\|chưa rõ` và `free input\|nhập tự do`. Mỗi lựa chọn có `next → Q1.1_<chữ>` và `feedback` riêng. |
| `Q1.1_<cảm xúc>` | `condition: "Q1 == X"`. Mở đầu bằng một câu đồng cảm với cảm xúc vừa chọn, rồi hỏi *chi tiết nào gợi ra cảm xúc ấy*. 4–5 lựa chọn, **mỗi lựa chọn → một nhánh 2A–2E**. Lựa chọn về màu sắc/ánh sáng → `BRANCH_2E` kèm `entry_hint: "color_light"`. |
| `Q1.1_<không cảm xúc>` | "Nếu được chọn một phần để nhìn kỹ…": **5 lựa chọn ứng với đủ 5 nhánh**. |
| `Q1.1_<free>` | `free_text`, `routing_rules` = `[branch_by_detail_in_free_input, q1_1_by_emotion, → Q1.1_<không cảm xúc>]`. |

**[QA]** Mỗi nhánh 2A–2E phải được ít nhất một Q1.1 dẫn tới.

## 4. Stage 2: Khám phá thị giác

- **[QA]** Có đúng 5 nhánh `BRANCH_2A`–`BRANCH_2E`. Mỗi nhánh có `title`, `entry_question` và `questions`.
- **2A–2D** là 4 vùng hoặc khía cạnh **nhìn thấy được** của bức tranh. Chọn theo bức tranh:
  - Chân dung (Mona Lisa): gương mặt, tư thế/tay, trang phục, phong cảnh.
  - Phong cảnh (St Jerome): phong cảnh, tiền cảnh/nhân vật, hậu cảnh, quan hệ người và thiên nhiên.
- **2E luôn là "Bố cục, màu sắc (và ánh sáng)"**. Có `entry_rules`: `[{start_at: <câu về ánh sáng>}, {start_at: Q2E.1}]`.
- **Mẫu bên trong một nhánh** (giống nhau ở cả 2 kịch bản chuẩn):
  ```
  Q2X.1  "Khi nhìn vào <vùng>, điều gì thu hút bạn đầu tiên?"   3–6 lựa chọn, mỗi lựa chọn → Q2X.2_<nhánh con>
    Q2X.2_A  quan sát chậm một chi tiết       (default_next → Q2X.3_A)
    Q2X.3_A  "điều gì tạo nên cảm nhận ấy?"   (default_next → …)
    Q2X.4_A  thí nghiệm thị giác / tưởng tượng / so sánh  (lựa chọn rẽ nhánh)
    …        câu cuối của nhánh con → BRANCH_3* (thường 3A hoặc 3C)
  ```
  - Đuôi `_A`, `_B`… là nhánh con. Hai lựa chọn có thể dùng chung một nhánh con (ví dụ `_BC`, `_CD`).
  - Mỗi nhánh con dài **2–7 câu**. Mỗi nhánh dài **7–19 câu**.
  - Câu về kỹ thuật có `context_trigger: {condition, context: [Cx]}`, khi người xem nhắc tới kỹ thuật thì hiện thẻ tư liệu.
  - Có thể có vòng "Bạn có muốn quan sát lại không? → Có: quay về một câu trước". Vòng lặp **phải có lối ra**. **[QA]**
- `exit_hook: {question: "Q2.F", …}`.
- `exit_revisit.questions.Q2.F`: **6 lựa chọn cố định**, giống hệt ở cả 2 kịch bản chuẩn **[QA]**:
  `return_current_branch`, `open_unexplored_branch_list`, `cross_branch_questions`, `pending_stage3_branch`, `Q1` (kèm `revisit: true`), `STAGE_4`.
- `cross_branch_questions`: danh sách nhóm `{if_explored: [2 nhánh], questions: [2 câu so sánh], input_type: "free_text_or_options", next_after_answer: dynamic return_current_branch}`. Phủ các cặp nhánh có ý nghĩa.

## 5. Stage 3: Diễn giải và bối cảnh

| Nhánh | Mona Lisa | St Jerome | Quy tắc chung |
|---|---|---|---|
| 3A | Phân tích cảm xúc | Cảm xúc và ý nghĩa cá nhân | Ghép các quan sát lại thành cảm xúc hoặc ý nghĩa. Nhiều nhánh con, kết thúc → `STAGE_4` hoặc `BRANCH_3E` |
| 3B | Liên hệ bản thân | Quan hệ người, động vật, sự sống | Mối quan hệ (người xem và nhân vật, hoặc giữa các chủ thể) |
| 3C | Ảnh hưởng của phong cảnh | Ý nghĩa của phong cảnh | Vai trò của không gian/nền. **[QA]** Phải có, engine dùng `BRANCH_3C` làm đích mặc định |
| 3D | Kiến thức hội họa và bối cảnh lịch sử | (giống) | `Q3D.1` = menu câu hỏi. Mỗi lựa chọn có `context: [Cx]` → `Q3D.2_X`. Cuối menu là "vấn đề khác" → `Q3D.F` (free_text → `Q3D.1`) |
| 3E | Tìm hiểu, cân nhắc góc nhìn khác | (giống) | Theo khuôn: có muốn nhìn theo hướng khác không → thử → `STAGE_4` |

## 6. Stage 4: Nhìn lại (theo khuôn, 14 câu)

`entry_question: Q4.1`. Q4.1 có 5 lựa chọn A–E: thay đổi đáng kể, một phần, giữ nguyên, nhiều cảm nhận mới, chưa kết luận. Từ đó đi `Q4.2_X → Q4.3_X (→ Q4.4_X) → Q4.5`.
- `Q4.4_B` "Có" → `dynamic revisit_branch_of_selected_detail`.
- `Q4.4_C` "Có" → `dynamic open_unexplored_branch_list`.
- `Q4.3_E` có lựa chọn quay lại **từng nhánh 2A–2E** và `BRANCH_3D`.
- `Q4.5` `free_text` → `end AUTO_ASSESSMENT`. **[QA]** Bắt buộc có.
- `revisit_rule` giữ nguyên câu chữ.

Nhãn lựa chọn của Q4.3_B và Q4.3_E dùng **tên 5 chi tiết của bức tranh**.

## 7. Tư liệu (`context_database`)

- `items`: `C1…Cn` (**9–13 mục**), mỗi mục `{topic, content, trigger_condition}`. Thường gồm: danh tính nhân vật, lịch sử sáng tác, thời kỳ, 2–3 kỹ thuật thấy được trên tranh, bố cục, bối cảnh, danh tiếng hoặc nơi lưu giữ, họa sĩ.
- `rules`: `[{if_user_asks_about: "<các cụm từ khóa người dùng hay gõ, ngăn bằng dấu phẩy>", show: [Cx]}]`.
- **[QA]** Mọi mã `Cx` được nhắc tới (ở `option.context`, `context_trigger`, `rules`) phải tồn tại. Mỗi `Cx` nên được dùng ít nhất một lần.
- **Nội dung chỉ lấy từ nguồn đã duyệt.** Điều còn tranh cãi phải viết "có giả thuyết cho rằng…".

## 8. Văn phong (lấy từ 2 kịch bản chuẩn)

- AURA xưng "mình", gọi người xem là "bạn", gọi nhân vật là "cô ấy", "ông ấy", "người đàn ông"…
- **Câu hỏi**: 1 câu dẫn (đồng cảm, hoặc mời "Bạn thử nhìn…") rồi **đúng 1 câu hỏi**. **[QA]** Có dấu "?" và chỉ một câu hỏi chính.
- **Hỏi từ mắt nhìn trước, kiến thức sau.** Stage 1–2 không nêu năm, tên kỹ thuật hay danh tính trong câu hỏi. Tư liệu chỉ hiện qua `context`.
- **Lựa chọn**: ngắn (tối đa khoảng 60 ký tự), không trùng nhau trong một câu. Câu Có/Không được phép có 2–3 lựa chọn.
- **`feedback` của lựa chọn**: 1–2 câu, ghi nhận và **nối với một điều nhìn thấy được trên tranh**. **[QA]** Không mở đầu bằng phán xét ("Đúng", "Sai", "Chính xác", "Tuyệt vời", "Bạn nói đúng"…), không kết luận thay người xem.
- `feedback` của câu: một câu chung khi người xem gõ tự do.

## 9. `meta` và `ai_behavior`

- `meta`:
  - `app_name: "AURA"`, `target_artwork`, `artist`, `language: "vi"`, `version`, `purpose`.
  - `entry_point: {type: "question", id: "Q1"}`.
  - `opening_question`: "Chào bạn, mình là AURA. Hôm nay mình cùng nhau nhìn chậm bức <tên> của <họa sĩ> nhé. Trước khi bắt đầu, bạn mong muốn tìm hiểu gì về bức tranh này?"
  - `starter_prompts`: 4 câu, câu đầu luôn là "Mình muốn tự cảm nhận bức tranh trước".
  - `conventions`: lấy từ file khuôn (`skeleton.conventions`).
  - `artwork`: do `sync_artwork.py` sinh, không viết tay.
- `general_rules`, `navigation_schema`, `ai_behavior.{response_format, tone, context_policy, do_not, state_tracking}`: lấy từ file khuôn (`skeleton`), không chép từ kịch bản của tranh khác.
- `ai_behavior.free_input_keyword_routing`: `{BRANCH_2A…2E, BRANCH_3D: [5–8 từ khóa]}` **[QA]**. Từ khóa của các nhánh không được trùng nhau.

## 10. Ngưỡng thống kê dùng trong QA

Lấy từ khoảng của 2 kịch bản ví dụ, nới thêm khoảng 25%. Số dùng thật nằm ở `qa_thresholds` trong file khuôn:

| Chỉ số | Mona Lisa | St Jerome | Ngưỡng chấp nhận |
|---|---|---|---|
| Tổng câu hỏi | 121 | 153 | 90–200 |
| Tổng lựa chọn | 433 | 640 | 320–800 |
| Câu mỗi nhánh Stage 2 | 7–18 | 9–19 | 5–24 |
| Câu mỗi nhánh Stage 3 | 5–16 | 6–15 | 4–20 |
| Mục tư liệu | 9 | 13 | 7–16 |
| Stage 4 | 14 | 14 | 12–16 |
