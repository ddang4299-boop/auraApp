"""Kiểm thử end-to-end AURA: bấm thật trên giao diện web, như một người dùng mới.

    .venv\\Scripts\\python.exe -m pytest tests/e2e -v

Bao phủ: hướng dẫn 4 bước, đăng nhập (khách / Google dùng thử), hồ sơ, đăng xuất, kho tranh (lọc, lưu),
trang tranh, trò chuyện Socratic (chọn lựa chọn + gõ tự do), Hỏi Aura, quiz, dòng thời gian, cài đặt, mở bằng link.
"""
NAV = ["Khám phá", "Kho tranh", "Quét tranh", "Hỏi Aura", "Cài đặt"]


# ---------------------------------------------------------------- làm quen + đăng nhập

def test_onboarding_tour_4_steps(aura):
    """Người mới thấy hướng dẫn 4 bước; đi hết thì vào màn chào."""
    aura.open(skip_tour=False)
    for _ in range(3):
        aura.tap("Tiếp theo")
    aura.tap("Bắt đầu khám phá")
    aura.see("Tiếp tục với Google")


def test_skip_login_as_guest(aura):
    """Bỏ qua đăng nhập: vào Khám phá với thanh điều hướng 5 mục, hồ sơ là Khách."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.see("Vào kho tranh")
    for item in NAV:
        aura.see(item)
    aura.tap("Cài đặt")
    aura.see("Đang dùng chế độ khách")
    aura.see("Đăng nhập với Google")


def test_google_login_demo_profile(aura):
    """Nút Google: máy chưa có khoá Google thì app hiện hộp thoại, "Dùng thử" đăng nhập bằng hồ sơ mẫu."""
    aura.open()
    aura.tap("Tiếp tục với Google")
    aura.see("Đóng")
    aura.tap("Dùng thử")
    aura.see("Vào kho tranh")
    aura.tap("NA")                                     # avatar chữ cái đầu của "Người xem AURA"
    aura.see("Người xem AURA")
    aura.see("demo.google@aura.app")


def test_account_info_shows_linked_google(aura):
    """Thông tin tài khoản hiện đúng tên, email và liên kết Google."""
    aura.open()
    aura.demo_login()
    aura.tap("NA")
    aura.tap_text("Thông tin tài khoản")
    aura.at("/profile")
    aura.see("Người xem AURA")
    aura.see("demo.google@aura.app")


def test_sign_out_returns_to_welcome(aura):
    """Đăng xuất (có hỏi lại) thì về màn chào, hồ sơ bị xoá."""
    aura.open()
    aura.demo_login()
    aura.tap("Cài đặt")
    aura.tap("Đăng xuất")
    aura.see("Huỷ")                                    # hộp thoại xác nhận
    aura.tap("Đăng xuất", nth=-1)                       # nút trong hộp thoại (nút cuối cùng cùng tên)
    aura.see("Tiếp tục với Google")
    aura.tap("Bỏ qua")
    aura.tap("Cài đặt")
    aura.see("Đang dùng chế độ khách")


# ---------------------------------------------------------------- kho tranh + trang tranh

def test_gallery_lists_paintings(aura):
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Kho tranh")
    aura.see("Bộ sưu tập")
    aura.see("Mona Lisa")
    aura.see("The Arnolfini Portrait")


def test_gallery_filter_northern_renaissance(aura):
    """Lọc "Phục Hưng phương Bắc": chỉ còn tranh phương Bắc (van Eyck...), không còn Leonardo."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Kho tranh")
    aura.tap("Phục Hưng phương Bắc")
    aura.see("Jan van Eyck")
    aura.gone("Leonardo da Vinci ·")


def test_save_painting_appears_in_saved(aura):
    """Bấm lưu một tranh: tab "Đã lưu" tăng lên 1 và có tranh đó."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Kho tranh")
    aura.see("Đã lưu · 0")
    aura.tap("Lưu / bỏ lưu tác phẩm")
    aura.see("Đã lưu · 1")
    aura.tap("Đã lưu · 1")
    aura.see("Mona Lisa")


def test_painting_page_opens_chat(aura):
    """Từ kho tranh mở Mona Lisa, rồi bấm trò chuyện với AURA về bức tranh."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Kho tranh")
    aura.tap_text("NỔI TIẾNG\nMona Lisa")              # thẻ Mona Lisa trong Phòng trưng bày
    aura.at("/painting/mona-lisa")
    aura.see("Bảo tàng Louvre")
    aura.tap("Bạn tò mò điều gì? Trò chuyện với AURA")
    aura.at("/chat/mona-lisa")
    aura.see("ĐANG CÙNG KHÁM PHÁ")


def test_profile_journey_counts_opened_painting(aura):
    """Mở một bức tranh (bước "Ngắm tranh") rồi vào trang cá nhân: hành trình qua các chặng ghi nhận bức đó."""
    aura.open()
    aura.demo_login()
    aura.tap("NA")
    aura.tap_text("Thông tin tài khoản")
    from aura.data import ALL_PAINTINGS                 # số tranh đang hiện: đếm theo dữ liệu, không ghi cứng
    from aura.progress import period_of
    n = len(ALL_PAINTINGS)
    mona = next(p for p in ALL_PAINTINGS if p.id == "mona-lisa")
    in_period = sum(period_of(p) == period_of(mona) for p in ALL_PAINTINGS)
    aura.see("Bạn đã đi được bao xa?")
    aura.see(f"0/{n}")                                  # chưa gặp bức nào
    aura.goto("/painting/mona-lisa")
    aura.see("Trò chuyện với AURA")
    aura.goto("/profile")
    aura.see(f"1/{n}")                                  # 1 bức đã gặp
    aura.see(f"1/{in_period} tranh đã gặp")             # chặng của Mona Lisa (Phục Hưng đỉnh cao)
    aura.see("BƯỚC TIẾP THEO")


def test_deep_link_opens_painting(aura):
    """Mở thẳng đường dẫn của một tranh (vd link được chia sẻ)."""
    aura.open("/painting/arnolfini")
    aura.at("/painting/arnolfini")
    aura.see("Trò chuyện với AURA")


# ---------------------------------------------------------------- trò chuyện + hỏi đáp

def test_chat_choose_options(aura):
    """Chat Socratic: chọn "tự cảm nhận" thì AURA hỏi cảm xúc; chọn một cảm xúc thì sang câu hỏi mới."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.goto("/chat/mona-lisa")
    aura.tap("Mình muốn tự cảm nhận bức tranh trước")
    aura.see("Bình yên, nhẹ nhàng")
    aura.see("Không có cảm xúc đặc biệt")
    aura.see("Tạm dừng & Đánh giá")
    aura.tap("Bình yên, nhẹ nhàng")
    aura.see("Gương mặt và nụ cười")                   # câu hỏi tiếp theo: chi tiết nào tạo cảm giác đó
    aura.see("Khung cảnh phía sau")


def test_chat_free_text_answer(aura):
    """Chat: người dùng gõ câu trả lời của riêng mình, AURA vẫn đi tiếp kịch bản."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.goto("/chat/mona-lisa")
    aura.tap("Mình muốn tự cảm nhận bức tranh trước")
    aura.see("Bí ẩn, khó nắm bắt")
    before = set(aura.buttons())
    aura.type("Mình thấy bà ấy rất bình thản")
    aura.see("Mình thấy bà ấy rất bình thản")          # tin nhắn của người dùng
    aura.new_buttons(before)                           # AURA trả lời kèm các lựa chọn mới


def test_ask_aura_identifies_painting(aura):
    """Hỏi Aura: tả một bức tranh, AURA nhận ra Mona Lisa và mở được trang tranh."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Hỏi Aura")
    aura.at("/ask")
    aura.tap("Bức tranh có người phụ nữ nở nụ cười bí ẩn, hai tay đặt lên nhau")
    aura.tap("Xem tranh")
    aura.at("/painting/mona-lisa")


def test_quiz_scores_answers(aura):
    """Quiz của Mona Lisa: trả lời đúng cả 2 câu thì được chấm 2/2."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.goto("/quiz/mona-lisa")
    aura.see("Ở Florence, khoảng hai năm sau.")
    aura.tap("Ở Florence, khoảng hai năm sau.")
    aura.see("Sfumato.")
    aura.tap("Sfumato.")
    aura.see("Bạn đúng 2/2 câu")


# ---------------------------------------------------------------- khám phá + cài đặt

def test_home_timeline(aura):
    """Khám phá → "Xem toàn bộ 13 mốc": dòng thời gian từ 1341 tới 1600."""
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Xem toàn bộ 13 mốc")
    aura.at("/timeline")
    aura.see("Petrarch được trao vòng nguyệt quế")
    aura.see("Masaccio vẽ Chúa Ba Ngôi")


def test_settings_about_and_privacy(aura):
    aura.open()
    aura.tap("Bỏ qua")
    aura.tap("Cài đặt")
    aura.tap_text("Giới thiệu")
    aura.at("/about")
    aura.page.go_back()
    aura.at("/settings")
    aura.tap_text("Chính sách quyền riêng tư")
    aura.at("/privacy")
