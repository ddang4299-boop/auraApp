# Đề xuất: đưa ảnh tranh ra khỏi Git khi kho lên ~1000 bức

**Tình trạng: ĐỀ XUẤT.** Phần ngắn hạn đã làm (12/2026): thẻ Kho tranh dùng WebP w400 trong
`assets/paintings/w400/`, do `tools/check_content.py` tạo. Phần dài hạn (kho ảnh ngoài Git) chưa làm: chưa tạo
tài khoản, chưa upload ảnh. Chờ nhóm quyết định khi kho tiến tới vài trăm bức.
Đã có sẵn công cụ chuẩn bị ảnh: `python tools/make_thumbs.py` (tạo WebP vào `build/images/`, không commit).

## 1. Vì sao cần

Hiện mỗi bức tranh có hai ảnh nằm trong Git: ảnh gốc `content/paintings/<id>/image.jpg` và bản app dùng
`assets/paintings/<id>.<mã>.jpg` (cạnh dài 1400 px). Số đo thật:

| | 19 bức (hiện tại) | 1000 bức (đo trên kho giả) |
|---|---|---|
| Ảnh gốc | 15,8 MB (~0,83 MB/bức) | ~831 MB |
| Bản JPEG app đang dùng | 6,3 MB (~336 KB/bức) | ~330 MB |
| **WebP w1600** (xem lớn) | 5,9 MB | 309 MB |
| **WebP w400** (thẻ Kho tranh) | 0,4 MB (~21 KB/bức) | 23,6 MB |
| Thời gian tạo WebP | 4,4 s | 98 s (8 nhân CPU) |

Hệ quả nếu giữ nguyên cách cũ với 1000 bức:
- Repo vượt ~1,2 GB, và **lớn mãi**: mỗi lần thay ảnh, bản cũ vẫn nằm trong lịch sử Git. GitHub khuyên giữ repo dưới
  1 GB. Mỗi lần deploy, Render phải tải cả khối này.
- Ảnh do chính máy chủ Render (gói miễn phí, 0,1 CPU) phát, không có CDN.
- Thẻ ở Kho tranh tải ảnh 336 KB cho một ô rộng ~170 px. **Chỉ riêng việc dùng WebP w400 cho thẻ**: trang đầu
  Kho tranh (48 thẻ) từ ~16 MB xuống ~1 MB.

## 2. Các phương án

Giá lấy từ trang chính thức của từng dịch vụ (tháng 12/2026), tính cho 1000 bức (~1,2 GB cả ảnh gốc lẫn WebP).
Ước lượng lưu lượng: một lượt xem ~3 MB (trang đầu Kho tranh với w400 + vài ảnh w1600).

| Phương án | Chi phí ước tính / tháng | Ưu | Nhược |
|---|---|---|---|
| **A. Giữ trong Git** (như hiện nay) | 0 đ | Không đổi gì | Repo > 1 GB và lớn mãi; deploy chậm; ảnh phát từ máy chủ yếu |
| **B. Git LFS** (GitHub) | 0 đ nếu dưới 10 GiB lưu + 10 GiB tải/tháng; vượt thì $0,07/GiB lưu, $0,0875/GiB tải | Vẫn "thêm tranh = thêm thư mục"; ít đổi quy trình | Mỗi lần Render deploy **tải toàn bộ ảnh LFS** (~1,2 GiB), tính vào hạn mức tải: ~8 lần deploy là hết 10 GiB. Tài khoản chưa gắn thẻ thì hạn mức trả tiền mặc định là $0, nên **hết hạn mức là deploy hỏng**. Ảnh vẫn do máy chủ Render phát |
| **C. Cloudflare R2** (kho ảnh + CDN) | 0 đ: miễn phí 10 GB lưu, 10 triệu lượt đọc/tháng, **không tính phí tải ra** | Ảnh phát qua CDN, máy chủ Render nhẹ hẳn; không sợ hết lưu lượng | Thêm một bước upload khi thêm tranh; cần tài khoản Cloudflare (có thể phải gắn phương thức thanh toán khi bật R2) |
| **D. Amazon S3** | ~0,03 USD lưu ($0,023/GB); 100 GB tải ra/tháng miễn phí, sau đó $0,09/GB | Phổ biến, nhiều tài liệu | Tải ra tính tiền khi vượt 100 GB (~33.000 lượt xem); cấu hình IAM/bucket phức tạp hơn |
| **E. Cloudinary** (gói Free) | 0 đ trong 25 "credit"/tháng (1 credit = 1 GB lưu hoặc 1 GB tải hoặc 1000 lần biến đổi ảnh) | Tự tạo cỡ ảnh theo URL (không cần `make_thumbs.py`), có CDN | ~1,2 credit cho lưu trữ, còn lại ~24 GB tải/tháng (~8.000 lượt xem); vượt thì phải lên gói trả phí; URL ảnh gắn chặt với Cloudinary |

## 3. Đề xuất

**Ngắn hạn (kho còn nhỏ, dưới ~200 bức):** giữ ảnh trong Git, nhưng cho app dùng WebP w400 ở Kho tranh (chỉ ~21 KB/bức,
thêm 1000 bức cũng chỉ ~24 MB vào repo). Việc này không cần dịch vụ ngoài.

**Khi kho tiến tới 1000 bức: phương án C (Cloudflare R2)**, vì miễn phí ở quy mô này, không tính phí lưu lượng (không
lo "hết hạn mức" như LFS/Cloudinary), có CDN, và dùng chuẩn S3 nên sau này đổi sang S3 cũng dễ.
- `content/paintings/<id>/` **vẫn là nguồn gốc** cho `painting.json`, `script.json`. Ảnh gốc chuyển lên một bucket
  riêng (không công khai); WebP w400 / w1600 lên một bucket công khai.
- "Thêm tranh = thêm thư mục" vẫn giữ: thêm thư mục như cũ, rồi chạy thêm **một lệnh** upload ảnh.

## 4. Các bước nếu chọn R2 (chưa làm)

1. Tạo tài khoản Cloudflare, bật R2; tạo bucket `aura-originals` (riêng tư) và `aura-images` (công khai, bật
   domain `r2.dev` hoặc tên miền riêng).
2. Tạo API token R2 (quyền ghi 2 bucket). Lưu vào `.env` của người biên soạn và biến môi trường của Render,
   **không commit**.
3. Viết `tools/upload_images.py`: đọc `build/images/manifest.json` (do `make_thumbs.py` tạo), upload file mới
   (tên đã chứa mã ảnh nên không bao giờ ghi đè), ảnh gốc lên bucket riêng.
4. App: thêm biến `AURA_IMAGE_BASE=https://<bucket>.r2.dev`. Có biến thì ảnh lấy từ R2 (cột `thumb_key` trong
   `catalog.db` đã chờ sẵn cho w400), không có thì dùng `assets/` như hiện nay. Chạy trên máy không cần mạng vẫn được.
5. Sau khi chạy ổn: bỏ ảnh khỏi Git (`git rm` các ảnh, thêm vào `.gitignore`). Muốn repo nhỏ lại thật sự thì phải
   **viết lại lịch sử Git** (`git filter-repo`): cả nhóm phải clone lại. Việc này nên làm một lần, có báo trước.
6. Cập nhật `docs/CONTENT.md` (bước upload khi thêm tranh) và `render.yaml`.

Nếu chọn LFS thay vì R2: `git lfs track "content/paintings/*/image.*" "assets/paintings/*"`, chuyển ảnh cũ bằng
`git lfs migrate import` (cũng viết lại lịch sử), theo dõi hạn mức ở GitHub Settings → Billing, và nên gắn
phương thức thanh toán + đặt ngân sách để deploy không hỏng khi vượt 10 GiB tải.

## 5. Cần nhóm quyết định

1. Chọn phương án (đề xuất: ngắn hạn dùng w400 trong Git, dài hạn R2).
2. Ai giữ tài khoản dịch vụ và API key.
3. Có đồng ý viết lại lịch sử Git (bước 5) không, và vào lúc nào.

Nguồn giá: GitHub Docs (Git LFS billing), Cloudflare R2 pricing, Cloudinary pricing/credits, AWS S3 pricing,
Render community (LFS khi clone). Số đo ảnh: `tools/make_thumbs.py` trên 19 bức thật và kho giả 1000 bức
(`tools/fake_corpus.py --images`).
