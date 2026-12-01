"""
Crawl dữ liệu tranh Phục Hưng từ nguồn mở để mở rộng Kho tranh của AURA.

Nguồn:
  - Wikidata (SPARQL)       : tên, họa sĩ, năm, bảo tàng, trào lưu, mức độ nổi tiếng (số trang wiki liên kết)
  - Wikimedia Commons (API) : ảnh tranh (bản thu nhỏ), kích thước, giấy phép, tác giả ảnh
  - Wikipedia (API)         : văn bản nguồn tiếng Anh / tiếng Việt, dùng làm TƯ LIỆU khi viết nội dung
                              (giấy phép CC BY-SA: phải ghi nguồn; không hiện nguyên văn cho người dùng)

Hai bước, có người chọn ở giữa:

  1) Tìm ứng viên -> content/candidates.csv (xếp theo độ nổi tiếng)
       python tools/crawl_paintings.py discover --limit 400
       python tools/crawl_paintings.py discover --from-year 1400 --to-year 1600 --min-links 5

     Mở candidates.csv, đặt cột `pick` = 1 cho các bức muốn lấy (hoặc xoá dòng không muốn).

  2) Tải dữ liệu các bức đã chọn -> content/paintings/<id>/
       python tools/crawl_paintings.py fetch                     # các dòng pick = 1
       python tools/crawl_paintings.py fetch --all --max 200     # lấy luôn 200 dòng đầu, không cần chọn
       python tools/crawl_paintings.py fetch --qids Q12418 Q5582 # lấy đúng vài bức
       python tools/crawl_paintings.py fetch --search "Léal Souvenir" --id leal-souvenir
       python tools/crawl_paintings.py fetch --batch content/batch_01.txt    # cả danh sách, mỗi dòng: id | tên | họa sĩ
                                                                 # tìm theo tên; --id: đặt đúng id tranh trong app

  Mỗi bức tạo ra:
       content/paintings/<id>/painting.json   thông tin + các ô nội dung để trống (status = "draft")
       content/paintings/<id>/sources.json    văn bản Wikipedia (en/vi) + nguồn + giấy phép
       content/paintings/<id>/image.jpg       ảnh, cạnh dài tối đa --width px (mặc định 1600)

  Chạy lại an toàn: bức đã crawl rồi thì bỏ qua (thêm --refresh để cập nhật phần thông tin
  từ nguồn mà KHÔNG xoá nội dung nhóm đã viết: seeing, look_points, details, ...).
  Thư mục đã có sẵn painting.json chưa crawl (vd tạo bằng `make_script.py from-app`) thì được GỘP:
  giữ nội dung của nhóm, thêm thông tin + ảnh + văn bản nguồn; sources.json giữ các văn bản cũ.

Yêu cầu: Python 3.10+, httpx (đã có trong requirements). Wikimedia yêu cầu User-Agent có thông tin
liên hệ: đặt biến môi trường CRAWL_CONTACT (email nhóm), vd  set CRAWL_CONTACT=nhom@example.com
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import re
import sys
import time
import unicodedata
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import unquote

import httpx

try:                                    # đọc CRAWL_CONTACT từ file .env nếu có (python-dotenv đã có trong dự án)
    from dotenv import load_dotenv
    load_dotenv(Path(__file__).resolve().parent.parent / ".env")
except ImportError:
    pass

ROOT = Path(__file__).resolve().parent.parent
CONTENT = ROOT / "content"
PAINTINGS = CONTENT / "paintings"
CANDIDATES = CONTENT / "candidates.csv"

WDQS = "https://query.wikidata.org/sparql"
COMMONS_API = "https://commons.wikimedia.org/w/api.php"
WIKI_API = "https://{lang}.wikipedia.org/w/api.php"
WDAPI = "https://www.wikidata.org/w/api.php"

PAUSE = 1.0            # giây nghỉ giữa các lượt gọi API (lịch sự với máy chủ Wikimedia)
MAX_TEXT = 30_000      # cắt văn bản Wikipedia quá dài (ký tự)

# Các ô nội dung của Painting (aura/data.py) mà nhóm / LLM sẽ viết sau. Giữ nguyên khi --refresh.
CONTENT_FIELDS = {
    "tag": "", "filters": [], "read_time": "", "seeing": "", "look_points": [], "story": "",
    "word": ["", ""], "teaser": "", "hotspots": [], "details": {}, "quiz": [],
    "chat_branches": {}, "chat_focus": {}, "quick_prompts": [],
}

SPARQL = """
SELECT ?item
       (SAMPLE(?lbl_en) AS ?title_en) (SAMPLE(?lbl_vi) AS ?title_vi)
       (SAMPLE(?creator) AS ?creator) (SAMPLE(?creator_en) AS ?artist)
       (MIN(?year) AS ?year)
       (SAMPLE(?coll_en) AS ?museum)
       (GROUP_CONCAT(DISTINCT ?mov_en; separator=" | ") AS ?movements)
       (SAMPLE(?img) AS ?image)
       (MAX(?links) AS ?sitelinks)
       (SAMPLE(?enwiki) AS ?enwiki) (SAMPLE(?viwiki) AS ?viwiki)
WHERE {
  ?item wdt:P31 wd:Q3305213 ;          # là một bức tranh (painting)
        wdt:P18 ?img ;                 # có ảnh trên Commons
        wdt:P571 ?date ;               # có năm sáng tác
        wikibase:sitelinks ?links .
  FILTER(?links >= %(min_links)d)
  BIND(YEAR(?date) AS ?year)
  FILTER(?year >= %(from_year)d && ?year <= %(to_year)d)
  OPTIONAL { ?item rdfs:label ?lbl_en FILTER(LANG(?lbl_en) = "en") }
  OPTIONAL { ?item rdfs:label ?lbl_vi FILTER(LANG(?lbl_vi) = "vi") }
  OPTIONAL { ?item wdt:P170 ?creator .
             ?creator rdfs:label ?creator_en FILTER(LANG(?creator_en) = "en") }
  OPTIONAL { ?item wdt:P195 ?coll .
             ?coll rdfs:label ?coll_en FILTER(LANG(?coll_en) = "en") }
  OPTIONAL { ?item wdt:P135 ?mov .
             ?mov rdfs:label ?mov_en FILTER(LANG(?mov_en) = "en") }
  OPTIONAL { ?enwiki schema:about ?item ; schema:isPartOf <https://en.wikipedia.org/> }
  OPTIONAL { ?viwiki schema:about ?item ; schema:isPartOf <https://vi.wikipedia.org/> }
}
GROUP BY ?item
ORDER BY DESC(?sitelinks)
LIMIT %(limit)d
"""

SPARQL_QIDS = SPARQL.replace(
    "  ?item wdt:P31 wd:Q3305213 ;",
    "  VALUES ?item { %(values)s }\n  ?item wdt:P31 ?_type ;",
).replace("FILTER(?links >= %(min_links)d)", "").replace(
    "FILTER(?year >= %(from_year)d && ?year <= %(to_year)d)", "")

CSV_COLS = ["pick", "qid", "id", "title_en", "title_vi", "artist", "year", "museum", "movements",
            "sitelinks", "image_file", "enwiki", "viwiki"]


# ----------------------------------------------------------------------------- tiện ích

def client() -> httpx.Client:
    contact = os.environ.get("CRAWL_CONTACT", "").strip()
    if "@" not in contact:
        sys.exit("Chưa có email liên hệ (CRAWL_CONTACT). Wikimedia sẽ chặn (lỗi 403) nếu thiếu. Cách đặt:\n"
                 "  - Ghi một lần vào file .env của dự án một dòng:  CRAWL_CONTACT=email_cua_ban@gmail.com\n"
                 "  - hoặc PowerShell:  $env:CRAWL_CONTACT=\"email_cua_ban@gmail.com\"\n"
                 "  - hoặc Command Prompt (cmd):  set CRAWL_CONTACT=email_cua_ban@gmail.com")
    ua = f"AURA-MuseumApp-crawler/0.1 (educational project; {contact}) httpx/{httpx.__version__}"
    return httpx.Client(headers={"User-Agent": ua}, timeout=60, follow_redirects=True)


def get_json(c: httpx.Client, url: str, params: dict, tries: int = 4) -> dict:
    body = ""
    for i in range(tries):
        try:
            r = c.get(url, params=params)
            if r.status_code == 429 or r.status_code >= 500:
                body = re.sub(r"\s+", " ", r.text or "")[:300]
                wait = int(r.headers.get("Retry-After", "0") or 0) or 5 * (i + 1)
                print(f"  máy chủ bận ({r.status_code}), chờ {wait}s...")
                time.sleep(wait)
                continue
            if r.status_code == 403:
                sys.exit(f"Bị máy chủ từ chối (403) tại {url}.\n"
                         "Thường do thiếu / sai email liên hệ (CRAWL_CONTACT) hoặc gửi quá nhiều yêu cầu.\n"
                         f"Máy chủ trả lời: {r.text[:200]}")
            r.raise_for_status()
            return r.json()
        except (httpx.TransportError, json.JSONDecodeError) as e:
            if i == tries - 1:
                raise
            print(f"  lỗi mạng ({e.__class__.__name__}), thử lại...")
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"Không gọi được {url} sau {tries} lần. Máy chủ trả lời: {body or '(trống)'}")


def slugify(text: str) -> str:
    s = unicodedata.normalize("NFKD", text.replace("đ", "d").replace("Đ", "D"))
    s = "".join(ch for ch in s if not unicodedata.combining(ch)).lower()
    s = re.sub(r"[^a-z0-9]+", "-", s).strip("-")
    return s[:50].strip("-") or "painting"


def qid_of(uri: str) -> str:
    return uri.rsplit("/", 1)[-1]


def page_title(url: str) -> str:
    return unquote(url.rsplit("/wiki/", 1)[-1]).replace("_", " ") if url else ""


def commons_file(url: str) -> str:
    # http://commons.wikimedia.org/wiki/Special:FilePath/Mona%20Lisa.jpg -> "Mona Lisa.jpg"
    return unquote(url.rsplit("/", 1)[-1]) if url else ""


def strip_html(s: str) -> str:
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def existing_ids() -> dict[str, str]:
    """qid -> id của các bức đã có trong content/paintings (để không tạo trùng)."""
    out = {}
    for p in PAINTINGS.glob("*/painting.json"):
        try:
            d = json.loads(p.read_text(encoding="utf-8"))
            if d.get("wikidata_qid"):
                out[d["wikidata_qid"]] = d["id"]
        except (OSError, json.JSONDecodeError):
            pass
    return out


# ----------------------------------------------------------------------------- bước 1: discover

def rows_from_sparql(data: dict) -> list[dict]:
    rows, used = [], set()
    known = existing_ids()
    for b in data["results"]["bindings"]:
        v = {k: x.get("value", "") for k, x in b.items()}
        qid = qid_of(v["item"])
        title_en = v.get("title_en") or qid
        pid = known.get(qid) or slugify(title_en)
        if pid in used:                               # trùng tên (vd nhiều bức "Madonna and Child")
            pid = f"{pid}-{qid.lower()}"
        used.add(pid)
        rows.append({
            "pick": "", "qid": qid, "id": pid, "title_en": title_en, "title_vi": v.get("title_vi", ""),
            "artist": v.get("artist", ""), "year": v.get("year", ""), "museum": v.get("museum", ""),
            "movements": v.get("movements", ""), "sitelinks": v.get("sitelinks", ""),
            "image_file": commons_file(v.get("image", "")),
            "enwiki": v.get("enwiki", ""), "viwiki": v.get("viwiki", ""),
        })
    return rows


def discover(args) -> None:
    q = SPARQL % {"min_links": args.min_links, "from_year": args.from_year,
                  "to_year": args.to_year, "limit": args.limit}
    print(f"Truy vấn Wikidata: tranh {args.from_year}–{args.to_year}, >= {args.min_links} trang wiki...")
    with client() as c:
        data = get_json(c, WDQS, {"query": q, "format": "json"})
    rows = rows_from_sparql(data)
    CONTENT.mkdir(parents=True, exist_ok=True)
    with CANDIDATES.open("w", encoding="utf-8-sig", newline="") as f:    # utf-8-sig: Excel mở đúng dấu
        w = csv.DictWriter(f, fieldnames=CSV_COLS)
        w.writeheader()
        w.writerows(rows)
    print(f"Đã ghi {len(rows)} ứng viên vào {CANDIDATES.relative_to(ROOT)}")
    print("Lưu ý: lọc theo NĂM nên có thể lẫn tranh không thuộc Phục Hưng; xem cột movements/artist khi chọn.")
    print("Đặt pick = 1 cho các bức muốn lấy, rồi chạy: python tools/crawl_paintings.py fetch")


# ----------------------------------------------------------------------------- bước 2: fetch

def commons_info(c: httpx.Client, filename: str, width: int) -> dict:
    d = get_json(c, COMMONS_API, {
        "action": "query", "format": "json", "formatversion": 2, "titles": f"File:{filename}",
        "prop": "imageinfo", "iiprop": "url|size|extmetadata", "iiurlwidth": width,
    })
    page = (d.get("query", {}).get("pages") or [{}])[0]
    ii = (page.get("imageinfo") or [{}])[0]
    meta = ii.get("extmetadata", {})
    val = lambda k: strip_html(meta.get(k, {}).get("value", ""))             # noqa: E731
    return {
        "file": filename,
        "page": ii.get("descriptionurl", ""),
        "download_url": ii.get("thumburl") or ii.get("url", ""),
        "width": ii.get("thumbwidth") or ii.get("width"),
        "height": ii.get("thumbheight") or ii.get("height"),
        "original_width": ii.get("width"), "original_height": ii.get("height"),
        "license": val("LicenseShortName"), "license_url": val("LicenseUrl"),
        "credit": val("Artist") or val("Credit"),
    }


def wiki_text(c: httpx.Client, lang: str, url: str) -> dict | None:
    title = page_title(url)
    if not title:
        return None
    d = get_json(c, WIKI_API.format(lang=lang), {
        "action": "query", "format": "json", "formatversion": 2, "redirects": 1,
        "prop": "extracts|info", "explaintext": 1, "inprop": "url", "titles": title,
    })
    page = (d.get("query", {}).get("pages") or [{}])[0]
    text = (page.get("extract") or "").strip()
    if not text:
        return None
    return {"lang": lang, "title": page.get("title", title), "url": page.get("fullurl", url),
            "license": "CC BY-SA 4.0", "retrieved_at": now(), "text": text[:MAX_TEXT],
            "truncated": len(text) > MAX_TEXT}


def download(c: httpx.Client, url: str, dest: Path) -> None:
    tmp = dest.with_suffix(".part")
    with c.stream("GET", url) as r:
        r.raise_for_status()
        with tmp.open("wb") as f:
            for chunk in r.iter_bytes(1 << 16):
                f.write(chunk)
    tmp.replace(dest)


def build_painting(row: dict, img: dict, old: dict | None) -> dict:
    w, h = img.get("width") or 0, img.get("height") or 0
    title_vi = row.get("title_vi") or ""
    aliases = sorted({t for t in (row.get("title_en"), title_vi) if t and t != (title_vi or row["title_en"])})
    facts = {
        "id": row["id"],
        "wikidata_qid": row["qid"],
        "status": "draft",                    # draft -> approved sau khi người duyệt
        "tier": "generic",                    # generic (engine chung) | scripted (có script.json)
        "title": title_vi or row["title_en"],
        "title_en": row["title_en"],
        "title_needs_vi": not bool(title_vi),
        "artist": row.get("artist", ""),
        "year": str(row.get("year", "")),
        "museum": row.get("museum", ""),
        "movements": [m for m in row.get("movements", "").split(" | ") if m],
        "image": "image.jpg",                 # ảnh trong thư mục tranh; app tự chép sang assets/
        "aspect": round(w / h, 4) if w and h else None,
        "url": f"https://www.wikidata.org/wiki/{row['qid']}",
        "aliases": aliases,
        "popularity_sitelinks": int(row["sitelinks"]) if str(row.get("sitelinks", "")).isdigit() else None,
        "image_source": {k: img.get(k) for k in ("file", "page", "license", "license_url", "credit",
                                                 "original_width", "original_height")},
        "retrieved_at": now(),
    }
    out = dict(facts)
    for k, default in CONTENT_FIELDS.items():
        out[k] = (old or {}).get(k, default)
    if old:                                    # giữ trạng thái / tên / nội dung đã có của nhóm
        for k in ("status", "tier", "title", "aliases", "story", "url"):
            if old.get(k):
                out[k] = old[k]
        out["aliases"] = sorted(set(old.get("aliases") or []) | set(aliases))
        for k in ("order", "tag", "read_time"):
            if k in old:
                out[k] = old[k]
        if old.get("image") and old["image"] != out["image"]:
            out["image"] = old["image"]        # giữ ảnh đang dùng (tọa độ details/hotspots đo trên ảnh này);
            out["image_crawled"] = "image.jpg"  # ảnh mới tải nằm ở image.jpg, đổi "image" sang đó nếu muốn dùng
    return out


def fetch_one(c: httpx.Client, row: dict, args) -> str:
    folder = PAINTINGS / row["id"]
    pj = folder / "painting.json"
    old = json.loads(pj.read_text(encoding="utf-8")) if pj.exists() else None
    if old and old.get("wikidata_qid") and not args.refresh:
        return "đã crawl (bỏ qua; thêm --refresh để cập nhật)"
    folder.mkdir(parents=True, exist_ok=True)

    img = commons_info(c, row["image_file"], args.width) if row.get("image_file") else {}
    time.sleep(PAUSE)
    img_path = folder / "image.jpg"
    if img.get("download_url") and (not img_path.exists() or args.refresh):
        download(c, img["download_url"], img_path)
        time.sleep(PAUSE)

    texts = []
    for lang in ("vi", "en"):
        t = wiki_text(c, lang, row.get(f"{lang}wiki", ""))
        if t:
            texts.append(t)
        time.sleep(PAUSE)

    painting = build_painting(row, img, old)
    pj.write_text(json.dumps(painting, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    sp = folder / "sources.json"
    if sp.exists():                            # giữ văn bản nguồn đã có (vd nội dung nhóm từ data.py)
        try:
            prev = json.loads(sp.read_text(encoding="utf-8")).get("texts", [])
        except (OSError, json.JSONDecodeError):
            prev = []
        have = {(t.get("lang"), t.get("title")) for t in texts}
        texts = [t for t in prev if (t.get("lang"), t.get("title")) not in have] + texts
    sources = {
        "wikidata": {"qid": row["qid"], "url": painting["url"], "license": "CC0", "retrieved_at": now()},
        "image": painting["image_source"],
        "texts": texts,
        "note": "Tư liệu để biên soạn nội dung. Wikipedia là CC BY-SA: ghi nguồn khi dùng, "
                "viết lại bằng lời của nhóm, không hiện nguyên văn cho người dùng.",
    }
    (folder / "sources.json").write_text(json.dumps(sources, ensure_ascii=False, indent=2) + "\n",
                                         encoding="utf-8")
    langs = "+".join(t["lang"] for t in texts) or "không có"
    note = ""
    if painting.get("image_crawled"):
        note = f" | giữ ảnh đang dùng ({painting['image']}); ảnh mới tải: image.jpg"
    return f"xong (ảnh {img.get('width')}x{img.get('height')}, {len(texts)} văn bản nguồn: {langs}){note}"


def search_qid(c: httpx.Client, text: str, artist: str = "") -> str:
    d = get_json(c, WDAPI, {"action": "wbsearchentities", "search": text, "language": "en", "uselang": "en",
                            "type": "item", "limit": 15, "format": "json"})
    hits = d.get("search", [])
    if not hits:
        sys.exit(f"Wikidata không tìm thấy '{text}'")
    print("Kết quả tìm trên Wikidata:")
    for h in hits:
        print(f"  {h['id']:>10}  {h.get('label', '')}  ({h.get('description', '')})")
    desc = lambda h: (h.get("description") or "").lower()                                   # noqa: E731
    if artist:                       # nhiều tranh trùng tên (Last Supper, Primavera...): lọc theo họa sĩ trong mô tả
        hits = [h for h in hits if artist.lower() in desc(h)] or sys.exit(
            f"Không có kết quả nào cho '{text}' có họa sĩ '{artist}' trong mô tả. Dùng --qids <mã> thay thế.")
    pick = next((h for h in hits if any(w in desc(h) for w in ("painting", "fresco", "mural", "altarpiece"))), hits[0])
    print(f"-> chọn {pick['id']} ({pick.get('label')}). Sai bức thì chạy lại với --qids <mã đúng>.")
    return pick["id"]


def _claim_values(ent: dict, prop: str) -> list:
    """Giá trị của một thuộc tính Wikidata, ưu tiên rank 'preferred', bỏ 'deprecated'."""
    cl = [x for x in ent.get("claims", {}).get(prop, []) if x.get("rank") != "deprecated"]
    cl.sort(key=lambda x: x.get("rank") != "preferred")
    out = []
    for x in cl:
        v = ((x.get("mainsnak") or {}).get("datavalue") or {}).get("value")
        if v is not None:
            out.append(v)
    return out


def _labels(c: httpx.Client, ids: list) -> dict:
    out = {}
    ids = [i for i in dict.fromkeys(ids) if i]
    for k in range(0, len(ids), 50):
        d = get_json(c, WDAPI, {"action": "wbgetentities", "ids": "|".join(ids[k:k + 50]), "props": "labels",
                                "languages": "en|vi", "format": "json"})
        for i, e in (d.get("entities") or {}).items():
            lb = e.get("labels") or {}
            out[i] = (lb.get("en") or lb.get("vi") or {}).get("value", i)
        time.sleep(PAUSE)
    return out


def rows_from_entities(c: httpx.Client, qids: list) -> list[dict]:
    """Lấy thông tin tranh qua API thường của Wikidata (wbgetentities), không cần máy chủ SPARQL."""
    ents = {}
    for k in range(0, len(qids), 50):
        d = get_json(c, WDAPI, {"action": "wbgetentities", "ids": "|".join(qids[k:k + 50]),
                                "props": "labels|claims|sitelinks", "languages": "en|vi", "format": "json"})
        for q, e in (d.get("entities") or {}).items():
            if "missing" in e:
                print(f"  ! {q}: không có trên Wikidata")
            else:
                ents[q] = e
        time.sleep(PAUSE)
    refs = []
    for e in ents.values():
        for prop in ("P170", "P195", "P135"):
            refs += [v.get("id") for v in _claim_values(e, prop) if isinstance(v, dict)]
    names = _labels(c, refs)
    rows, used, known = [], set(), existing_ids()
    for q in qids:
        e = ents.get(q)
        if not e:
            continue
        lb = e.get("labels") or {}
        title_en = (lb.get("en") or {}).get("value") or q
        img = _claim_values(e, "P18")
        if not img:
            print(f"  ! {q} ({title_en}): Wikidata không có ảnh (P18), bỏ qua")
            continue
        years = [int(m.group(1)) for v in _claim_values(e, "P571")
                 if isinstance(v, dict) and (m := re.match(r"[+-]?(\d{3,4})", v.get("time", "")))]
        ids_of = lambda p: [v.get("id") for v in _claim_values(e, p) if isinstance(v, dict)]   # noqa: E731
        sl = e.get("sitelinks") or {}
        wiki = lambda site: ("https://%s.wikipedia.org/wiki/%s" % (site[:2], sl[site]["title"].replace(" ", "_"))  # noqa: E731
                             if site in sl else "")
        pid = known.get(q) or slugify(title_en)
        if pid in used:
            pid = f"{pid}-{q.lower()}"
        used.add(pid)
        rows.append({
            "pick": "", "qid": q, "id": pid, "title_en": title_en, "title_vi": (lb.get("vi") or {}).get("value", ""),
            "artist": ", ".join(names.get(i, i) for i in ids_of("P170")[:2]),
            "year": str(min(years)) if years else "",
            "museum": names.get((ids_of("P195") or [""])[0], ""),
            "movements": " | ".join(names.get(i, i) for i in ids_of("P135")),
            "sitelinks": str(len(sl)), "image_file": img[0],
            "enwiki": wiki("enwiki"), "viwiki": wiki("viwiki"),
        })
    return rows


def batch_rows(c: httpx.Client, path: Path) -> list[dict]:
    """Danh sách tranh: mỗi dòng `id | tên tìm trên Wikidata | họa sĩ` (dòng trống / bắt đầu bằng # bỏ qua)."""
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        parts = [x.strip() for x in line.split("|")]
        pid, text, artist = (parts + ["", "", ""])[:3]
        print(f"\n== {pid}: tìm '{text}'" + (f" (họa sĩ {artist})" if artist else ""))
        try:
            got = rows_from_entities(c, [search_qid(c, text, artist)])
        except SystemExit as e:
            print(f"  ! bỏ qua {pid}: {e}")
            continue
        if got:
            got[0]["id"] = pid
            rows.append(got[0])
    return rows


def load_rows(args, c: httpx.Client) -> list[dict]:
    if args.batch:
        return batch_rows(c, args.batch)
    if args.search:
        args.qids = [search_qid(c, args.search, args.artist or "")]
    if args.qids:
        rows = rows_from_entities(c, [q.strip().upper() for q in args.qids])
        if not rows:
            sys.exit(f"Wikidata không trả về bức nào dùng được cho {args.qids}")
        if args.id:
            if len(rows) != 1:
                sys.exit("--id chỉ dùng khi lấy đúng MỘT bức")
            rows[0]["id"] = args.id
        return rows
    if not CANDIDATES.exists():
        sys.exit("Chưa có content/candidates.csv. Chạy trước: python tools/crawl_paintings.py discover")
    with CANDIDATES.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if not args.all:
        rows = [r for r in rows if str(r.get("pick", "")).strip() in ("1", "x", "X", "yes", "y")]
    return rows[: args.max] if args.max else rows


def fetch(args) -> None:
    PAINTINGS.mkdir(parents=True, exist_ok=True)
    ok = fail = 0
    log = []
    with client() as c:
        rows = load_rows(args, c)
        if not rows:
            sys.exit("Không có bức nào để lấy (chưa đặt pick = 1? hoặc dùng --all).")
        print(f"Lấy {len(rows)} bức vào {PAINTINGS.relative_to(ROOT)}/ ...")
        for i, row in enumerate(rows, 1):
            try:
                msg = fetch_one(c, row, args)
                ok += 1
            except Exception as e:                                   # một bức lỗi không dừng cả mẻ
                msg = f"LỖI: {e.__class__.__name__}: {e}"
                fail += 1
            print(f"[{i}/{len(rows)}] {row['id']}: {msg}")
            log.append({"id": row["id"], "qid": row["qid"], "result": msg, "at": now()})
    (CONTENT / "crawl_log.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n",
                                           encoding="utf-8")
    print(f"\nXong: {ok} thành công, {fail} lỗi. Nhật ký: content/crawl_log.json")
    print("Bước tiếp theo: duyệt painting.json (tên tiếng Việt, bảo tàng), rồi viết / sinh nội dung.")


# ----------------------------------------------------------------------------- main

def main() -> None:
    ap = argparse.ArgumentParser(description="Crawl dữ liệu tranh từ Wikidata / Commons / Wikipedia.")
    sub = ap.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("discover", help="Tìm ứng viên -> content/candidates.csv")
    d.add_argument("--from-year", type=int, default=1400)
    d.add_argument("--to-year", type=int, default=1600)
    d.add_argument("--min-links", type=int, default=5, help="số trang wiki tối thiểu (độ nổi tiếng)")
    d.add_argument("--limit", type=int, default=400)
    d.set_defaults(func=discover)

    f = sub.add_parser("fetch", help="Tải dữ liệu các bức đã chọn -> content/paintings/<id>/")
    f.add_argument("--all", action="store_true", help="lấy mọi dòng trong candidates.csv, bỏ qua cột pick")
    f.add_argument("--max", type=int, default=0, help="chỉ lấy N dòng đầu")
    f.add_argument("--qids", nargs="+", help="lấy đúng các QID này (vd Q12418)")
    f.add_argument("--search", help="tìm một bức theo tên trên Wikidata (vd \"Léal Souvenir\")")
    f.add_argument("--batch", type=Path, help="file danh sách: mỗi dòng `id | tên tranh | họa sĩ`")
    f.add_argument("--artist", help="chỉ nhận kết quả có tên họa sĩ này trong mô tả (vd Botticelli)")
    f.add_argument("--id", help="đặt id thư mục (nên trùng id tranh trong aura/data.py, vd leal-souvenir)")
    f.add_argument("--width", type=int, default=1600, help="cạnh rộng của ảnh tải về (px)")
    f.add_argument("--refresh", action="store_true",
                   help="cập nhật lại thông tin từ nguồn, giữ nguyên nội dung nhóm đã viết")
    f.set_defaults(func=fetch)

    args = ap.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
