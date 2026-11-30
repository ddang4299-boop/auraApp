"""Nội dung tĩnh của AURA: tranh, mốc thời gian, khái niệm, quiz.

Có thể thay bằng dữ liệu từ API/CSDL sau này. Giữ nguyên cấu trúc dataclass
để các màn hình không phải sửa.
"""
from __future__ import annotations

from dataclasses import dataclass, field

LOUVRE = "Bảo tàng Louvre, Paris"
NG = "National Gallery, London"
PRADO = "Bảo tàng Prado, Madrid"


@dataclass
class Detail:
    key: str
    kicker: str
    title: str
    crop: tuple[float, float, float, float]   # vùng ảnh ở mức phóng 2×
    location: str                             # mô tả vị trí trong tranh
    note: str                                 # gợi ý quan sát
    chat_crop: tuple[float, float, float, float] | None = None   # khung ngang khi đính kèm trong chat


@dataclass
class ChatFocus:
    """Ảnh chuyên biệt AURA tự mở trong chat khi tới đúng một câu hỏi của kịch bản (vd thí nghiệm che mắt:
    chỉ để lại vùng khóe miệng). crop = (x0, y0, x1, y1) theo tỉ lệ 0..1 của ảnh gốc."""
    key: str
    badge: str            # huy hiệu trên thẻ (viết hoa khi hiện)
    title: str            # tên vùng ảnh (nút phóng to, tiêu đề bảng phóng to)
    crop: tuple[float, float, float, float]
    caption: str          # lời dẫn quan sát dưới ảnh


@dataclass
class Hotspot:
    n: int
    x: float          # tâm điểm, tỉ lệ 0..1 theo ảnh
    y: float
    detail: str       # key của Detail khi chạm vào


@dataclass
class LookPoint:
    title: str
    text: str


@dataclass
class QuizQuestion:
    text: str
    options: list[str]
    correct: int
    why: list[str]
    why_crop: tuple[float, float, float, float] | None = None
    source: str = ""


@dataclass
class Painting:
    id: str
    title: str
    artist: str
    year: str
    image: str
    aspect: float                      # rộng / cao của ảnh
    tag: str                           # nhãn trên thẻ
    filters: tuple[str, ...]           # thuộc nhóm lọc nào
    read_time: str
    seeing: str
    look_points: list[LookPoint]
    story: str
    word: tuple[str, str]
    footnote: tuple[str, str]          # (trích dẫn, đường dẫn)
    url: str
    teaser: str
    hotspots: list[Hotspot] = field(default_factory=list)
    details: dict[str, Detail] = field(default_factory=dict)
    quiz: list[QuizQuestion] = field(default_factory=list)
    museum: str = ""
    # Nhánh trong kịch bản chatbot (Chatbot/scripts/*.json) -> key của Detail để đính kèm ảnh
    chat_branches: dict[str, str] = field(default_factory=dict)
    # Câu hỏi trong kịch bản chatbot -> ảnh chuyên biệt AURA tự mở khi hỏi câu đó (ưu tiên hơn chat_branches)
    chat_focus: dict[str, ChatFocus] = field(default_factory=dict)
    # Câu hỏi nhanh dưới ô chat (giọng người xem hỏi AURA), giúp người mới có chỗ bắt đầu.
    # Nên chọn câu mà kho tư liệu của tranh trả lời được.
    quick_prompts: list[str] = field(default_factory=list)
    # Tên khác người xem hay gõ (tiếng Anh, Pháp, Ý, tên tiếng Việt đặc trưng): để "Hỏi Aura" nhận ra bức
    # tranh và dẫn thẳng tới đây. Tránh tên quá chung (vd "chân dung một người đàn ông").
    aliases: tuple[str, ...] = ()


# Hội thoại của tranh này do kịch bản Chatbot/scripts/Mona_Lisa.json điều khiển.
MONA_LISA = Painting(
    id="mona-lisa",
    title="Mona Lisa",
    artist="Leonardo da Vinci", year="khoảng 1503–1519",
    image="images/mona_lisa.jpg", aspect=800 / 1192,
    tag="Nổi tiếng", filters=("Nổi tiếng", "Phục Hưng Ý"), read_time="3 phút",
    seeing=("Một người phụ nữ ngồi xoay người nhẹ về phía người xem, hai tay đặt chồng lên nhau. "
            "Khóe miệng cô hơi nhếch lên như đang mỉm cười. Phía sau là một phong cảnh có núi, "
            "sông và con đường uốn lượn, càng xa càng mờ dần."),
    look_points=[
        LookPoint("Nhìn vào gương mặt", "Đôi mắt và khóe miệng gợi cho bạn cảm giác gì? Cảm giác "
                  "đó có thay đổi khi bạn nhìn lâu hơn không?"),
        LookPoint("Quan sát đôi tay", "Hai bàn tay đang đặt thế nào? Tư thế ấy cho thấy sự thoải "
                  "mái hay trang trọng?"),
        LookPoint("Phong cảnh phía sau", "Hai bên phong cảnh có ở cùng một độ cao không? Hãy tách "
                  "điều bạn thấy và điều bạn đoán."),
    ],
    story=("Leonardo da Vinci bắt đầu vẽ bức tranh khoảng năm 1503 và tiếp tục hoàn thiện trong "
           "nhiều năm. Người phụ nữ thường được xác định là Lisa Gherardini, vợ của thương nhân "
           "Francesco del Giocondo ở Florence. Tranh hiện được lưu giữ tại Bảo tàng Louvre; vụ "
           "đánh cắp năm 1911 càng khiến tác phẩm được chú ý rộng rãi."),
    word=("Một từ mới: sfumato", "Là kỹ thuật tạo chuyển tiếp mềm giữa các vùng sáng, tối và "
          "đường nét, tránh ranh giới quá sắc nét — như ở khóe miệng và đôi mắt. [1]"),
    footnote=("[1] Musée du Louvre, “Portrait de Lisa Gherardini, dit La Joconde ou Monna Lisa”.",
              "collections.louvre.fr ↗"),
    url="https://collections.louvre.fr/en/ark:/53355/cl010062370",
    teaser="Một nụ cười khó nắm bắt: bạn sẽ nhìn thấy điều gì?",
    hotspots=[Hotspot(1, 0.47, 0.26, "face"), Hotspot(2, 0.45, 0.81, "hands"),
              Hotspot(3, 0.13, 0.30, "landscape")],
    details={
        "face": Detail("face", "Nhìn kỹ một chút", "Gương mặt và nụ cười", (0.28, 0.14, 0.66, 0.40),
                       "Gương mặt ở phần trên bức tranh, hơi xoay về phía người xem.",
                       "Hãy nhìn khóe miệng và đuôi mắt: ranh giới sáng tối mềm đến mức nào?",
                       chat_crop=(0.24, 0.20, 0.70, 0.36)),
        "hands": Detail("hands", "Nhìn kỹ một chút", "Đôi bàn tay", (0.22, 0.70, 0.62, 0.97),
                        "Hai bàn tay đặt chồng lên nhau trên tay ghế, ở phần dưới bức tranh.",
                        "Bàn tay nào đặt trên? Các ngón tay đang thả lỏng hay giữ chặt?",
                        chat_crop=(0.18, 0.73, 0.66, 0.89)),
        "dress": Detail("dress", "Nhìn kỹ một chút", "Trang phục", (0.30, 0.48, 0.66, 0.72),
                        "Phần cổ áo và lớp vải trên vai, ngay dưới gương mặt.",
                        "Hãy để ý đường thêu ở cổ áo và lớp voan mỏng phủ trên tóc.",
                        chat_crop=(0.26, 0.48, 0.70, 0.63)),
        "landscape": Detail("landscape", "Nhìn kỹ một chút", "Phong cảnh phía sau",
                            (0.0, 0.17, 0.36, 0.42),
                            "Phong cảnh bên trái gương mặt: núi, nước và con đường uốn lượn.",
                            "Vật ở xa trông mờ và xanh hơn: điều đó tạo cảm giác sâu ra sao?",
                            chat_crop=(0.0, 0.20, 0.42, 0.33)),
    },
    museum=LOUVRE,
    chat_branches={"BRANCH_2A": "face", "BRANCH_2B": "hands", "BRANCH_2C": "dress",
                   "BRANCH_2D": "landscape", "BRANCH_3C": "landscape"},
    # Thí nghiệm thị giác ở nhánh gương mặt: Q2A.4_A che mắt, chỉ để lại khóe miệng (vùng cắt bắt đầu dưới
    # đuôi mắt, kiểm tra trên ảnh images/mona_lisa.jpg); Q2A.5_A mở lại cả gương mặt để đối chiếu. Trả lời
    # "Không" ở Q2A.4_A thì đi thẳng tới Q2A.6_A (so hai phần của gương mặt): mở lại gương mặt ở đó
    # (đã mở ở Q2A.5_A thì adapter không mở lần nữa).
    chat_focus={
        "Q2A.4_A": ChatFocus("mouth", "Thí nghiệm thị giác · Tách riêng khóe miệng", "Khóe miệng",
                             (0.35, 0.27, 0.63, 0.36),
                             "Phần mắt đã được che đi, chỉ còn đôi môi và hai khóe miệng. Nhìn chậm vào chỗ khóe môi "
                             "tan vào bóng tối rồi tự hỏi: cảm xúc ban đầu còn ở đó không?"),
        "Q2A.5_A": ChatFocus("face-again", "Đối chiếu · Mở lại toàn cảnh gương mặt", "Gương mặt",
                             (0.24, 0.20, 0.70, 0.36),
                             "Đôi mắt đã hiện ra trở lại. Nhìn mắt và miệng cùng lúc, xem cảm nhận của bạn có "
                             "đổi khác so với lúc chỉ thấy khóe miệng không."),
        "Q2A.6_A": ChatFocus("face-again", "Đối chiếu · Mở lại toàn cảnh gương mặt", "Gương mặt",
                             (0.24, 0.20, 0.70, 0.36),
                             "Đôi mắt đã hiện ra trở lại. Đặt phần mắt cạnh phần miệng, xem mỗi phần gợi cho bạn "
                             "cảm giác gì."),
    },
    # mỗi câu khớp một thẻ trong kho tư liệu của kịch bản (C1, C2, C8, C4, C5, C9, C7)
    aliases=("Mona Lisa", "Monna Lisa", "La Gioconda", "Gioconda", "La Joconde", "Joconde"),
    quick_prompts=["Người phụ nữ trong tranh là ai?",
                   "Bức tranh được vẽ khi nào?",
                   "Vì sao bức tranh này nổi tiếng?",
                   "Sfumato là kỹ thuật gì?",
                   "Màu sắc trong tranh có ý nghĩa gì?",
                   "Phong cảnh phía sau có gì đặc biệt?",
                   "Leonardo da Vinci là người thế nào?",
                   "Trang phục nói gì về địa vị của bà?"],
)

# ---- Các tranh của National Gallery, London -------------------------------------
# (nội dung cần nhóm kiểm tra lại; chưa có kịch bản JSON riêng nên chatbot dùng engine chung)

HANDS_CROP = (0.39, 0.30, 0.99, 0.533)      # bàn tay + váy xanh (màn chào, chat)
DETAIL_HANDS = (0.30, 0.30, 0.96, 0.80)     # màn Chi tiết tranh
MIRROR_CROP = (0.34, 0.24, 0.64, 0.36)      # gương lồi (quiz)

ARNOLFINI = Painting(
    id="arnolfini",
    title="Chân dung vợ chồng Arnolfini",
    artist="Jan van Eyck", year="1434",
    image="images/arnolfini.jpg", aspect=586 / 800,
    tag="Nổi tiếng", filters=("Nổi tiếng", "Phục Hưng phương Bắc"), read_time="3 phút",
    seeing=("Một đôi vợ chồng giàu có đang đứng trong phòng tiếp khách. Người đàn ông và "
            "người phụ nữ đang nắm tay nhau, cả hai đều có vẻ mặt nghiêm túc. Trong phòng có "
            "giường, gương lồi và nhiều đồ trang trí."),
    look_points=[
        LookPoint("Nhìn vào đôi tay", "Hai người đang nắm tay, nhưng tay của họ ở vị trí ra sao? "
                  "Bạn có thấy sự thoải mái hay trang trọng trong tư thế đó?"),
        LookPoint("Đọc từ gương", "Gương lồi phản chiếu những gì? Bạn có thấy ai khác trong phòng "
                  "không? Gương có thể đang nói gì về bối cảnh?"),
        LookPoint("Quan sát chiếc áo xanh", "Chiếc áo xanh đang được nâng lên. Bạn có nghĩ rằng đây "
                  "là một chi tiết ngẫu nhiên hay có ý nghĩa gì? Hãy tách riêng việc bạn thấy và "
                  "việc bạn suy đoán."),
    ],
    story=("Tác phẩm được vẽ bằng sơn dầu trên gỗ vào năm 1434. Bức tranh hiện được trưng bày "
           "tại National Gallery ở London và là một trong những tác phẩm nổi tiếng nhất của "
           "thời kỳ Phục hưng phương Bắc. Những chi tiết nhỏ trong phòng cho thấy chủ nhân "
           "rất giàu có và có gu thẩm mỹ tinh tế."),
    word=("Một từ mới: sơn dầu", "Là loại sơn được làm từ bột màu trộn với dầu. Sơn dầu rất "
          "bền và cho phép họa sĩ tạo ra nhiều lớp màu sâu, mịn. Tác phẩm này được vẽ bằng sơn "
          "dầu trên gỗ. [1]"),
    footnote=("[1] National Gallery, “The Arnolfini Portrait”.",
              "nationalgallery.org.uk/paintings/jan-van-eyck-the-arnolfini-portrait ↗"),
    url="https://www.nationalgallery.org.uk/paintings/jan-van-eyck-the-arnolfini-portrait",
    teaser="Hai bàn tay nắm lấy nhau giữa căn phòng: bạn sẽ nhìn thấy điều gì?",
    hotspots=[Hotspot(1, 0.517, 0.399, "hands"), Hotspot(2, 0.496, 0.298, "mirror"),
              Hotspot(3, 0.698, 0.521, "dress"), Hotspot(4, 0.78, 0.23, "faces")],
    details={
        "hands": Detail("hands", "Nhìn kỹ một chút", "Bàn tay và những nếp vải", DETAIL_HANDS,
                        "Từ đôi tay ở giữa tranh đến bàn tay người phụ nữ đang gom những nếp váy xanh.",
                        "Hãy quan sát cử chỉ và nếp vải trước khi tìm một lời giải thích. Chi tiết "
                        "này chưa đủ để kết luận người phụ nữ mang thai.",
                        chat_crop=(0.20, 0.28, 0.76, 0.47)),
        "faces": Detail("faces", "Nhìn kỹ một chút", "Gương mặt hai vợ chồng", (0.16, 0.10, 0.90, 0.34),
                        "Phần trên bức tranh: người đàn ông đội mũ rộng vành bên trái, người phụ nữ đội khăn "
                        "voan trắng bên phải.",
                        "Hai người đang nhìn về đâu? Ánh mắt họ có gặp nhau không?",
                        chat_crop=(0.16, 0.11, 0.90, 0.32)),
        "mirror": Detail("mirror", "Nhìn kỹ một chút", "Chiếc gương lồi", (0.30, 0.20, 0.68, 0.40),
                         "Chiếc gương treo trên bức tường phía sau, ngay giữa hai nhân vật.",
                         "Gương phản chiếu cả căn phòng: lưng hai vợ chồng và thêm hai người khác "
                         "đứng ở phía cửa. Bạn thấy được bao nhiêu chi tiết trước khi đọc chú thích?",
                         chat_crop=(0.31, 0.21, 0.69, 0.38)),
        "dress": Detail("dress", "Nhìn kỹ một chút", "Chiếc váy xanh", (0.45, 0.42, 1.0, 0.97),
                        "Phần váy xanh của người phụ nữ, từ thắt lưng xuống sàn nhà.",
                        "Hãy để ý độ dày của lớp vải và cách nó được gom lên. Đó là điều bạn thấy, "
                        "hay điều bạn đoán?",
                        chat_crop=(0.52, 0.33, 1.0, 0.56)),
        "room": Detail("room", "Nhìn kỹ một chút", "Căn phòng và ánh sáng", (0.0, 0.0, 1.0, 0.60),
                       "Nửa trên bức tranh: cửa sổ mở bên trái, đèn chùm ở giữa, chiếc giường đỏ bên phải.",
                       "Ánh sáng từ cửa sổ chạm vào những đâu trong căn phòng?",
                       chat_crop=(0.0, 0.02, 1.0, 0.48)),
    },
    chat_branches={"BRANCH_2A": "hands", "BRANCH_2B": "faces", "BRANCH_2C": "dress",
                   "BRANCH_2D": "mirror", "BRANCH_2E": "room"},
    # Ảnh AURA tự mở khi kịch bản Chatbot/scripts/Arnolfini.json hỏi về một vật rất nhỏ (kiểm tra trên
    # images/arnolfini.jpg: gương lồi x 0.42-0.58, y 0.24-0.35; chuỗi hạt ngay bên trái gương)
    chat_focus={
        "Q2A.2_C": ChatFocus("gather", "Nhìn gần · Bàn tay gom váy", "Bàn tay và nếp váy",
                             (0.58, 0.30, 0.88, 0.52),
                             "Tay trái người phụ nữ đang giữ một khối vải xanh dày trước bụng. Nhìn nếp vải "
                             "trước, rồi hãy đoán vì sao chỗ ấy phồng lên."),
        "Q2A.3_A": ChatFocus("mirror-arm", "Đối chiếu · Bóng người trong gương", "Chiếc gương lồi",
                             (0.40, 0.225, 0.60, 0.36),
                             "Ở giữa gương, nơi cánh cửa mở ra, có hai bóng người rất nhỏ. Thử tìm xem có ai "
                             "đang giơ tay giống người đàn ông không."),
        "Q2B.2_A": ChatFocus("man-face", "Nhìn gần · Gương mặt người đàn ông", "Gương mặt người đàn ông",
                             (0.17, 0.11, 0.40, 0.31),
                             "Mí mắt nặng, ánh nhìn hơi chếch xuống. Nhìn lâu một chút trước khi gọi tên "
                             "biểu cảm này."),
        "Q2B.2_B": ChatFocus("woman-face", "Nhìn gần · Gương mặt người phụ nữ", "Gương mặt người phụ nữ",
                             (0.66, 0.17, 0.90, 0.33),
                             "Đầu cô hơi cúi, mắt nhìn xuống, mái tóc vấn thành hai búi dưới lớp khăn voan "
                             "gấp nếp."),
        "Q2D.2_A": ChatFocus("mirror", "Thí nghiệm thị giác · Đếm người trong gương", "Chiếc gương lồi",
                             (0.40, 0.225, 0.60, 0.36),
                             "Mình đã phóng to riêng chiếc gương. Đếm chậm từng bóng người bạn thấy, kể cả "
                             "những bóng rất nhỏ ở chỗ cánh cửa."),
        "Q2D.2_C": ChatFocus("signature", "Nhìn gần · Dòng chữ trên tường", "Dòng chữ phía trên gương",
                             (0.38, 0.17, 0.62, 0.245),
                             "Dòng chữ uốn lượn ngay phía trên chiếc gương. Đó là chữ viết tay, một câu tiếng "
                             "Latin kèm một con số."),
        "Q2D.2_D": ChatFocus("beads", "Nhìn gần · Chuỗi hạt bên gương", "Chuỗi hạt",
                             (0.33, 0.22, 0.52, 0.37),
                             "Chuỗi hạt màu hổ phách treo cạnh gương. Để ý chấm sáng nhỏ trên từng hạt và "
                             "cái bóng của chúng trên tường."),
        "Q2E.2_A": ChatFocus("chandelier", "Nhìn gần · Chiếc đèn chùm", "Đèn chùm",
                             (0.36, 0.04, 0.68, 0.20),
                             "Chiếc đèn chùm bằng đồng ở trên đầu hai người. Bạn đếm được mấy cây nến, và cây "
                             "nào đang cháy?"),
        "Q2E.2_B": ChatFocus("dog", "Nhìn gần · Chú chó nhỏ", "Chú chó",
                             (0.34, 0.82, 0.62, 0.99),
                             "Chú chó đứng giữa hai người, nhìn thẳng ra phía bạn. Từng sợi lông được vẽ "
                             "riêng."),
        "Q2E.2_C": ChatFocus("pattens", "Nhìn gần · Đôi guốc gỗ", "Đôi guốc",
                             (0.0, 0.84, 0.22, 1.0),
                             "Đôi guốc gỗ nằm lăn lóc ở góc trái, còn dính bùn. Chúng là của ai, và vì sao lại "
                             "bị cởi ra?"),
        "Q2E.2_D": ChatFocus("oranges", "Nhìn gần · Những quả cam", "Quả cam",
                             (0.0, 0.40, 0.18, 0.58),
                             "Một quả cam trên bậu cửa sổ, vài quả khác trên chiếc rương ngay bên dưới."),
    },
    quiz=[
        QuizQuestion(
            "Chi tiết nào trong bức tranh gợi giả thuyết về sự hiện diện của chính họa sĩ Jan "
            "van Eyck tại căn phòng này?",
            ["Chiếc gương lồi phản chiếu bóng dáng họa sĩ ở hậu cảnh.",
             "Chữ ký được viết cách điệu trên khung cửa sổ.",
             "Đôi giày gỗ vứt ngổn ngang dưới sàn nhà."],
            0,
            ["Gương lồi ở trung tâm bức tranh phản chiếu toàn bộ căn phòng và hai nhân vật đứng "
             "từ phía cửa vào — một trong số đó có thể là Jan van Eyck. Đây là một giả thuyết được "
             "nhiều nhà nghiên cứu đề xuất, dù chưa được xác nhận tuyệt đối."],
            why_crop=MIRROR_CROP,
        ),
        QuizQuestion(
            "Theo một cách diễn giải trước đây, việc họa sĩ tự ký tên và vẽ bóng mình làm nhân "
            "chứng trên tường từng được liên hệ với ý nghĩa gì?",
            ["Chỉ là thói quen khoe kỹ thuật vẽ tranh chân thực.",
             "Biến bức tranh thành một \"hợp đồng hôn nhân\" hoặc giấy chứng nhận hợp pháp.",
             "Xác nhận đây là một bức chân dung tự họa."],
            1,
            ["Dòng chữ \"Johannes de Eyck fuit hic\" (Jan van Eyck ở đây) và bóng dáng trong gương "
             "từng được các nhà nghiên cứu liên hệ với vai trò nhân chứng — tương tự một giấy "
             "chứng nhận pháp lý. Tuy nhiên, National Gallery London hiện không còn coi đây là "
             "cảnh lễ hôn nhân; cách diễn giải này vẫn còn là chủ đề tranh luận học thuật."],
        ),
    ],
    museum=NG,
    aliases=("Arnolfini", "The Arnolfini Portrait", "Arnolfini Portrait", "Arnolfini Wedding",
             "vợ chồng Arnolfini"),
    quick_prompts=["Chiếc gương lồi phản chiếu điều gì?",
                   "Sơn dầu là gì?",
                   "Vì sao bức tranh này nổi tiếng?",
                   "Chiếc váy xanh có ý nghĩa gì?",
                   "Jan van Eyck là ai?",
                   "Bức tranh có phải cảnh đám cưới không?"],
)

RED_TURBAN = Painting(
    id="red-turban",
    title="Người đàn ông đội khăn đỏ",
    artist="Jan van Eyck", year="1433",
    image="images/red_turban.jpg", aspect=800 / 1022,
    tag="Tự họa?", filters=("Nổi tiếng", "Phục Hưng phương Bắc"), read_time="2 phút",
    seeing=("Một người đàn ông lớn tuổi nhìn thẳng ra ngoài, đầu quấn một chiếc khăn đỏ với rất "
            "nhiều nếp gấp. Nền tối khiến khuôn mặt và chiếc khăn nổi bật. Khung tranh có những "
            "dòng chữ được vẽ như khắc vào gỗ."),
    look_points=[
        LookPoint("Nhìn vào ánh mắt", "Ông đang nhìn về đâu? Bạn có cảm giác mình đang bị quan sát "
                  "không?"),
        LookPoint("Đếm nếp khăn", "Những nếp gấp đỏ được vẽ ra sao? Ánh sáng đến từ phía nào?"),
        LookPoint("Đọc chữ trên khung", "Dòng chữ trên khung có thể cho biết điều gì về người vẽ? "
                  "Hãy tách điều bạn đọc được và điều bạn đoán."),
    ],
    story=("Tranh được vẽ bằng sơn dầu trên gỗ năm 1433. Khung tranh ghi khẩu hiệu “Als ich can” "
           "(Hết khả năng của tôi) và ngày hoàn thành. Nhiều người cho rằng đây là tự họa của "
           "Jan van Eyck, vì người mẫu nhìn thẳng như đang soi gương — nhưng điều này chưa được "
           "xác nhận."),
    word=("Một từ mới: tự họa", "Là bức chân dung họa sĩ vẽ chính mình, thường nhờ một chiếc "
          "gương. Với bức tranh này, “tự họa” vẫn là một giả thuyết. [1]"),
    footnote=("[1] National Gallery, “Portrait of a Man (Self Portrait?)”.",
              "nationalgallery.org.uk ↗"),
    url="https://www.nationalgallery.org.uk/paintings/jan-van-eyck-portrait-of-a-man-self-portrait",
    teaser="Một ánh mắt nhìn thẳng về phía bạn: ai đang quan sát ai?",
    hotspots=[Hotspot(1, 0.50, 0.50, "face"), Hotspot(2, 0.55, 0.28, "turban"),
              Hotspot(3, 0.50, 0.03, "frame")],
    details={
        "face": Detail("face", "Nhìn kỹ một chút", "Ánh mắt và nếp nhăn", (0.25, 0.32, 0.80, 0.72),
                       "Khuôn mặt ở giữa tranh, ngay dưới chiếc khăn đỏ.",
                       "Hãy nhìn đôi mắt và từng nếp nhăn trước khi đoán người này là ai.",
                       chat_crop=(0.22, 0.35, 0.72, 0.58)),
        "turban": Detail("turban", "Nhìn kỹ một chút", "Chiếc khăn đỏ", (0.15, 0.10, 0.90, 0.48),
                         "Phần khăn quấn trên đầu người đàn ông.",
                         "Những nếp gấp được tạo bằng nhiều lớp đỏ đậm nhạt khác nhau.",
                         chat_crop=(0.14, 0.12, 0.82, 0.44)),
        "collar": Detail("collar", "Nhìn kỹ một chút", "Cổ áo lông và trang phục", (0.15, 0.46, 0.86, 0.89),
                         "Phần dưới gương mặt: cổ áo cao viền lông nâu và chiếc áo choàng tối màu.",
                         "Bạn có thấy mép áo sơ mi trắng rất nhỏ ở cổ không?",
                         chat_crop=(0.20, 0.47, 0.80, 0.70)),
        "frame": Detail("frame", "Nhìn kỹ một chút", "Dòng chữ trên khung", (0.10, 0.0, 0.90, 0.22),
                        "Mép trên của khung tranh, phía trên chiếc khăn đỏ.",
                        "Những chữ cái này trông như được khắc vào gỗ. Chúng được khắc hay được vẽ?",
                        chat_crop=(0.10, 0.0, 0.90, 0.30)),
    },
    chat_branches={"BRANCH_2A": "face", "BRANCH_2B": "turban", "BRANCH_2C": "collar",
                   "BRANCH_2D": "frame", "BRANCH_2E": "face", "BRANCH_3C": "face"},
    # Ảnh AURA tự mở khi kịch bản Chatbot/scripts/Red_Turban.json hỏi đúng chỗ (kiểm tra trên images/red_turban.jpg:
    # hai mắt ở y ~0.41, x 0.36-0.50; phần tranh nằm trong khung x 0.135-0.86, y 0.11-0.89)
    chat_focus={
        "Q2A.2_B": ChatFocus("wrinkles", "Nhìn gần · Nếp nhăn quanh mắt", "Nếp nhăn quanh mắt",
                             (0.42, 0.37, 0.58, 0.49),
                             "Ánh sáng từ một phía làm nổi lên từng nếp nhăn quanh đuôi mắt và mạch máu nhỏ ở "
                             "thái dương."),
        "Q2A.2_D": ChatFocus("stubble", "Nhìn gần · Râu lún phún", "Cằm và khóe miệng",
                             (0.32, 0.47, 0.58, 0.60),
                             "Nhìn thật gần cằm và má: những chấm nhỏ li ti là râu mới mọc."),
        "Q2A.3_A": ChatFocus("eyes", "Thí nghiệm thị giác · Tách riêng đôi mắt", "Đôi mắt",
                             (0.32, 0.385, 0.53, 0.445),
                             "Phần còn lại của gương mặt đã được che đi, chỉ còn đôi mắt. Nhìn từng con ngươi "
                             "một: chúng có cùng nhìn về một điểm không?"),
        "Q2A.4_A": ChatFocus("face-again", "Đối chiếu · Mở lại toàn cảnh gương mặt", "Gương mặt",
                             (0.22, 0.35, 0.72, 0.58),
                             "Cả gương mặt đã hiện ra trở lại. Đặt đôi mắt cạnh nếp nhăn và khóe miệng, xem "
                             "cảm giác bị nhìn có đổi khác không."),
        "Q2B.2_C": ChatFocus("tail", "Nhìn gần · Đuôi khăn", "Đuôi khăn",
                             (0.15, 0.19, 0.42, 0.38),
                             "Đuôi khăn vểnh lên phía bên trái tranh như một nét bút. Để ý chỗ nếp gấp tối và "
                             "chỗ vải bắt sáng."),
        "Q2D.2_A": ChatFocus("motto", "Nhìn gần · Dòng chữ phía trên", "Dòng chữ phía trên",
                             (0.22, 0.0, 0.78, 0.08),
                             "Những chữ cái này trông khá lạ: chúng là chữ Hy Lạp dùng để viết một câu tiếng "
                             "Flemish."),
        "Q2D.2_B": ChatFocus("signature", "Nhìn gần · Dòng chữ phía dưới", "Dòng chữ phía dưới",
                             (0.0, 0.905, 1.0, 1.0),
                             "Dòng chữ chạy dọc mép dưới khung, trông như khắc vào gỗ. Bạn có đọc ra một cái "
                             "tên và một con số không?"),
    },
    museum=NG,
    aliases=("Người đàn ông đội khăn đỏ", "Man in a Red Turban", "Portrait of a Man in a Red Turban",
             "Red Turban", "Portrait of a Man (Self Portrait?)"),
    quick_prompts=["Đây có phải tranh tự họa không?",
                   "Dòng chữ trên khung nghĩa là gì?",
                   "Chiếc khăn đỏ được vẽ thế nào?",
                   "Tự họa là gì?",
                   "Jan van Eyck là ai?"],
)

MADONNA = Painting(
    id="madonna-pinks",
    title="Đức Mẹ hoa cẩm chướng",
    artist="Raphael", year="khoảng 1506–1507",
    image="images/madonna_pinks.jpg", aspect=643 / 800,
    tag="Viên ngọc ẩn", filters=("Viên ngọc ẩn", "Phục Hưng Ý"), read_time="2 phút",
    seeing=("Một người mẹ trẻ ngồi trong phòng, bế đứa bé trên chiếc gối trắng. Hai người cùng "
            "cầm những bông hoa cẩm chướng nhỏ. Qua ô cửa sổ phía sau là bầu trời xanh và một "
            "tòa lâu đài."),
    look_points=[
        LookPoint("Nhìn vào bàn tay", "Bàn tay của mẹ và bé đang làm gì với bông hoa?"),
        LookPoint("Theo ánh mắt", "Mẹ nhìn ai, bé nhìn ai? Ánh mắt nối hai nhân vật như thế nào?"),
        LookPoint("Ô cửa sổ", "Phong cảnh ngoài cửa sổ thêm gì cho không gian căn phòng?"),
    ],
    story=("Đây là một bức tranh rất nhỏ, Raphael vẽ khi còn trẻ, khoảng năm 1506–1507. Hoa cẩm "
           "chướng thường được liên hệ với tình yêu và hôn nhân. Bức tranh hiện thuộc bộ sưu "
           "tập của National Gallery ở London."),
    word=("Một từ mới: biểu tượng", "Là một vật hay hình ảnh được dùng để gợi đến một ý nghĩa "
          "khác. Ý nghĩa đó có thể thay đổi theo thời đại và người xem. [1]"),
    footnote=("[1] National Gallery, “The Madonna of the Pinks”.", "nationalgallery.org.uk ↗"),
    url="https://www.nationalgallery.org.uk/paintings/raphael-the-madonna-of-the-pinks-la-madonna-dei-garofani",
    teaser="Một bông hoa nhỏ giữa hai bàn tay: bạn sẽ nhìn thấy điều gì?",
    hotspots=[Hotspot(1, 0.50, 0.45, "flowers"), Hotspot(2, 0.46, 0.17, "faces"),
              Hotspot(3, 0.90, 0.20, "window")],
    details={
        "flowers": Detail("flowers", "Nhìn kỹ một chút", "Bông hoa giữa hai bàn tay",
                          (0.30, 0.28, 0.80, 0.62), "Ở giữa tranh, nơi tay mẹ và tay bé gặp nhau.",
                          "Hãy nhìn cử chỉ trước khi tìm ý nghĩa của bông hoa.",
                          chat_crop=(0.36, 0.38, 0.80, 0.60)),
        "faces": Detail("faces", "Nhìn kỹ một chút", "Ánh mắt hai mẹ con", (0.28, 0.02, 0.88, 0.52),
                        "Nửa trên bức tranh: gương mặt người mẹ cúi xuống, gương mặt đứa bé ngước lên.",
                        "Mẹ nhìn vào đâu, bé nhìn vào đâu? Hai ánh mắt gặp nhau ở điểm nào?",
                        chat_crop=(0.10, 0.06, 0.98, 0.50)),
        "child": Detail("child", "Nhìn kỹ một chút", "Đứa bé trên chiếc gối", (0.36, 0.32, 0.98, 0.97),
                        "Nửa phải bức tranh: đứa bé ngồi trên chiếc gối trắng đặt trên đùi mẹ.",
                        "Tư thế của bé đang yên hay đang chuyển động?",
                        chat_crop=(0.30, 0.50, 0.98, 0.84)),
        "window": Detail("window", "Nhìn kỹ một chút", "Ô cửa sổ và tòa lâu đài", (0.76, 0.0, 1.0, 0.38),
                         "Góc trên bên phải: ô cửa sổ hình vòm nhìn ra bầu trời và một ngọn đồi có lâu đài.",
                         "Khung cảnh ngoài cửa sổ sáng hay tối hơn căn phòng?",
                         chat_crop=(0.44, 0.02, 1.0, 0.36)),
        "colors": Detail("colors", "Nhìn kỹ một chút", "Màu áo của người mẹ", (0.0, 0.30, 0.66, 1.0),
                         "Nửa trái và phần dưới: áo lụa xám, tay áo vàng, tấm lụa xanh phủ trên đùi.",
                         "Những màu này đặt cạnh nhau gợi cho bạn cảm giác gì?",
                         chat_crop=(0.0, 0.52, 0.72, 0.92)),
    },
    chat_branches={"BRANCH_2A": "faces", "BRANCH_2B": "flowers", "BRANCH_2C": "child",
                   "BRANCH_2D": "window", "BRANCH_2E": "colors", "BRANCH_3C": "flowers"},
    # Ảnh AURA tự mở khi kịch bản Chatbot/scripts/Madonna_Pinks.json hỏi đúng chỗ (kiểm tra trên
    # images/madonna_pinks.jpg: hoa cẩm chướng x 0.54-0.60, y 0.38-0.43, các bàn tay ngay bên dưới)
    chat_focus={
        "Q2A.2_A": ChatFocus("mother-face", "Nhìn gần · Gương mặt người mẹ", "Gương mặt người mẹ",
                             (0.32, 0.05, 0.62, 0.30),
                             "Đầu người mẹ nghiêng xuống, mí mắt cụp. Nhìn khóe miệng của cô trước khi trả lời."),
        "Q2A.2_B": ChatFocus("child-face", "Nhìn gần · Gương mặt đứa bé", "Gương mặt đứa bé",
                             (0.58, 0.32, 0.86, 0.52),
                             "Bé ngước mắt lên. Lần theo hướng nhìn của bé xem nó dừng lại ở đâu."),
        "Q2B.2_A": ChatFocus("pinks", "Thí nghiệm thị giác · Những bàn tay quanh bông hoa", "Hoa và bàn tay",
                             (0.40, 0.36, 0.68, 0.60),
                             "Mấy bông hoa cẩm chướng nhỏ màu hồng và những bàn tay đang gặp nhau quanh chúng. "
                             "Đếm thử: có mấy bàn tay?"),
        "Q2B.2_C": ChatFocus("hidden-hand", "Nhìn gần · Bàn tay phía sau", "Bàn tay phía sau",
                             (0.80, 0.44, 1.0, 0.60),
                             "Ở mép phải, phía sau lưng bé, có một bàn tay khác cũng đang cầm hoa."),
        "Q2D.2_B": ChatFocus("castle", "Nhìn gần · Tòa lâu đài", "Tòa lâu đài",
                             (0.83, 0.14, 1.0, 0.31),
                             "Trên ngọn đồi là một tòa tháp có lỗ châu mai, bên cạnh là phần tường đã đổ nát."),
        "Q2D.2_C": ChatFocus("sill", "Thí nghiệm thị giác · Bậu cửa sổ", "Bậu cửa sổ",
                             (0.82, 0.28, 1.0, 0.38),
                             "Bậu cửa bằng đá xám ở đáy ô cửa sổ. Tìm thử một vết sứt rất nhỏ ở sát mép tranh."),
    },
    museum=NG,
    aliases=("Đức Mẹ hoa cẩm chướng", "The Madonna of the Pinks", "Madonna of the Pinks",
             "Madonna dei Garofani", "Madonna with the Pinks"),
    quick_prompts=["Hoa cẩm chướng có ý nghĩa gì?",
                   "Raphael vẽ bức này khi nào?",
                   "Bức tranh lớn cỡ nào?",
                   "Biểu tượng trong tranh là gì?",
                   "Phong cảnh ngoài cửa sổ có gì?"],
)

LEAL = Painting(
    id="leal-souvenir",
    title="Chân dung một người đàn ông",
    artist="Jan van Eyck", year="1432",
    image="images/leal_souvenir.jpg", aspect=800 / 1438,
    tag="Viên ngọc ẩn", filters=("Viên ngọc ẩn", "Phục Hưng phương Bắc"), read_time="2 phút",
    seeing=("Một người đàn ông đội mũ xanh, mặc áo đỏ, cầm một cuộn giấy nhỏ. Ông đứng sau một "
            "bờ tường đá có khắc chữ. Ánh mắt ông nhìn sang một bên."),
    look_points=[
        LookPoint("Đọc bờ tường", "Bờ tường đá có những dòng chữ nào? Chúng được vẽ như khắc hay "
                  "như viết?"),
        LookPoint("Nhìn bàn tay", "Ông đang cầm gì? Vật đó có thể nói gì về người này?"),
        LookPoint("Tìm vết nứt", "Bạn có thấy những vết nứt, vết mòn trên đá không?"),
    ],
    story=("Tranh vẽ năm 1432. Trên bờ tường có dòng chữ “Leal Souvenir” (Kỷ niệm trung thành) "
           "và chữ ký ghi ngày của Jan van Eyck. Danh tính người mẫu vẫn chưa được biết chắc chắn."),
    word=("Một từ mới: trompe-l'œil", "Là kỹ thuật vẽ khiến vật thể trông như thật, đánh lừa "
          "mắt người xem — như dòng chữ tưởng được khắc vào đá. [1]"),
    footnote=("[1] National Gallery, “Portrait of a Man (Léal Souvenir)”.",
              "nationalgallery.org.uk ↗"),
    url="https://www.nationalgallery.org.uk/paintings/jan-van-eyck-portrait-of-a-man-leal-souvenir",
    teaser="Một dòng chữ khắc trên đá: lời nhắn gửi cho ai?",
    hotspots=[Hotspot(1, 0.50, 0.85, "parapet")],
    details={
        "parapet": Detail("parapet", "Nhìn kỹ một chút", "Dòng chữ trên bờ tường",
                          (0.05, 0.74, 0.95, 0.98), "Bờ tường đá ở phần dưới bức tranh.",
                          "Hãy đọc chậm từng chữ trước khi tìm hiểu ý nghĩa."),
    },
    museum=NG,
    aliases=("Léal Souvenir", "Leal Souvenir", "Portrait of a Man (Léal Souvenir)", "Timotheos"),
    quick_prompts=["“Leal Souvenir” nghĩa là gì?",
                   "Người trong tranh là ai?",
                   "Trompe-l'œil là gì?",
                   "Ông đang cầm gì?",
                   "Jan van Eyck là ai?"],
)

# Hội thoại của tranh này do kịch bản Chatbot/scripts/Landscape_with_St_Jerome.json điều khiển (nhóm viết).
# Ảnh: bản của Museo del Prado (P001614) trên Wikimedia Commons, phạm vi công cộng, thu về 1200 px ngang.
ST_JEROME = Painting(
    id="st-jerome",
    title="Phong cảnh với Thánh Jerome",
    artist="Joachim Patinir", year="khoảng 1515",
    image="images/st_jerome.jpg", aspect=1000 / 817,
    tag="Viên ngọc ẩn", filters=("Viên ngọc ẩn", "Phục Hưng phương Bắc"), read_time="3 phút",
    seeing=("Một phong cảnh rộng mênh mông nhìn từ trên cao: bên trái là những vách đá xám dựng đứng, ở giữa là "
            "đồng cỏ, làng mạc và một con sông chảy ra biển xa. Ở góc dưới bên trái, một ông lão ngồi dưới mái "
            "lều đơn sơ, đang cúi xuống bàn chân của một con sư tử."),
    look_points=[
        LookPoint("Tìm nhân vật chính", "Người đàn ông và con sư tử nằm ở đâu? Họ chiếm bao nhiêu phần của "
                  "bức tranh so với phong cảnh?"),
        LookPoint("Đi từ gần ra xa", "Màu sắc thay đổi thế nào khi mắt bạn đi từ tiền cảnh xanh sẫm ra tới "
                  "những dãy núi phía chân trời?"),
        LookPoint("Đọc câu chuyện phía xa", "Bên phải có một con sư tử đang chạy và một đoàn người cùng những con "
                  "vật thồ hàng. Họ đang làm gì? Hãy tách điều bạn thấy và điều bạn đoán."),
    ],
    story=("Joachim Patinir vẽ bức tranh bằng sơn dầu trên gỗ vào khoảng năm 1515, khi ông làm việc ở Antwerp. "
           "Nhân vật là Thánh Jerome, vị học giả dịch Kinh Thánh sang tiếng Latin, đang lấy chiếc gai khỏi chân "
           "một con sư tử. Nhưng thứ chiếm gần trọn mặt tranh lại là phong cảnh, vì vậy Patinir thường được xem là "
           "một trong những người mở đường cho tranh phong cảnh châu Âu. Tranh thuộc Bảo tàng Prado, Madrid."),
    word=("Một từ mới: phối cảnh khí quyển", "Là cách vẽ vật ở xa nhạt hơn, xanh hơn và ít chi tiết hơn vật ở "
          "gần, như khi nhìn qua một lớp không khí dày. Ở tranh này, núi xa chuyển dần sang màu xanh lam. [1]"),
    footnote=("[1] Museo del Prado, “Paisaje con san Jerónimo” (P001614); ảnh: Wikimedia Commons.",
              "commons.wikimedia.org ↗"),
    url="https://commons.wikimedia.org/wiki/File:Paisaje_con_san_Jer%C3%B3nimo,_Joachim_Patinir,_Museo_del_Prado.jpg",
    teaser="Một vị thánh nhỏ bé giữa thế giới mênh mông: bạn sẽ nhìn thấy điều gì?",
    hotspots=[Hotspot(1, 0.33, 0.81, "jerome"), Hotspot(2, 0.11, 0.18, "rocks"),
              Hotspot(3, 0.86, 0.72, "stories"), Hotspot(4, 0.70, 0.17, "distance")],
    details={
        "jerome": Detail("jerome", "Nhìn kỹ một chút", "Thánh Jerome và con sư tử", (0.17, 0.62, 0.48, 0.92),
                         "Góc dưới bên trái: mái lều tựa vào vách đá, ông lão ngồi cạnh con sư tử.",
                         "Bàn tay ông đang làm gì với chân con sư tử? Con vật trông dữ tợn hay đang chờ đợi?",
                         chat_crop=(0.16, 0.66, 0.50, 0.91)),
        "rocks": Detail("rocks", "Nhìn kỹ một chút", "Vách đá và hang động", (0.0, 0.0, 0.50, 0.70),
                        "Nửa bên trái: những khối đá xám dựng đứng và hốc đá tối phía trên mái lều.",
                        "Hình dáng các vách đá có giống núi thật bạn từng thấy không? Ánh sáng chạm vào chúng ra sao?",
                        chat_crop=(0.0, 0.02, 0.50, 0.42)),
        "stories": Detail("stories", "Nhìn kỹ một chút", "Câu chuyện ở phía xa", (0.66, 0.56, 1.0, 0.90),
                          "Bên phải: con sư tử đang chạy, đoàn người với những con vật thồ hàng, vài người đi bộ.",
                          "Những hình người rất nhỏ này đang làm gì? Họ có liên quan tới ông lão ở góc trái không?",
                          chat_crop=(0.66, 0.60, 1.0, 0.88)),
        "village": Detail("village", "Nhìn kỹ một chút", "Làng mạc và tu viện", (0.12, 0.28, 0.74, 0.58),
                          "Giữa tranh: một tu viện trên mỏm đá bên trái và một ngôi làng bên đồng cỏ.",
                          "Nơi con người sống nằm ở đâu so với vách đá và mái lều của ông lão?",
                          chat_crop=(0.14, 0.30, 0.74, 0.56)),
        "distance": Detail("distance", "Nhìn kỹ một chút", "Dãy núi xanh phía xa", (0.40, 0.06, 1.0, 0.36),
                           "Nửa trên bên phải: sông, biển, thành phố nhỏ và những dãy núi chìm trong màu xanh.",
                           "Càng ra xa, màu sắc và độ rõ nét thay đổi thế nào?",
                           chat_crop=(0.44, 0.10, 1.0, 0.34)),
    },
    museum=PRADO,
    chat_branches={"BRANCH_2A": "rocks", "BRANCH_2B": "jerome", "BRANCH_2C": "stories",
                   "BRANCH_2D": "village", "BRANCH_2E": "distance", "BRANCH_3C": "distance"},
    # Ảnh AURA tự mở đúng lúc kịch bản hỏi về một chi tiết rất nhỏ (kiểm tra trên images/st_jerome.jpg)
    chat_focus={
        "Q2A.3_B": ChatFocus("far", "So sánh · Gần và xa", "Dãy núi phía xa", (0.46, 0.10, 1.0, 0.30),
                             "Đây là phần xa nhất của bức tranh. Đặt nó cạnh màu xanh sẫm ở tiền cảnh trong đầu, "
                             "rồi xem màu và độ rõ nét của núi đã đổi khác ra sao."),
        "Q2B.3_B": ChatFocus("lion", "Nhìn gần · Con sư tử và bàn chân", "Con sư tử", (0.24, 0.74, 0.40, 0.91),
                             "Mình đã phóng to chỗ ông lão và con sư tử gặp nhau. Hãy nhìn chân trước của con vật "
                             "và đôi bàn tay của ông trước khi trả lời."),
        "Q2C.2_B": ChatFocus("far-animals", "Nhìn gần · Những con vật ở xa", "Con vật phía xa",
                             (0.80, 0.60, 1.0, 0.76),
                             "Ở rìa phải có một con sư tử đang lao tới và một đoàn người với những con vật thồ "
                             "hàng. Nhìn chậm từng hình nhỏ một nhé."),
        "Q2C.3_F": ChatFocus("far-stories", "Phóng to · Hậu cảnh bên phải", "Hậu cảnh bên phải",
                             (0.66, 0.58, 1.0, 0.88),
                             "Đây là hậu cảnh bên phải đã được phóng to. Có hình người hay con vật nào trước đó "
                             "bạn chưa thấy không?"),
    },
    aliases=("Landscape with St Jerome", "Landscape with Saint Jerome", "Paisaje con san Jerónimo",
             "Thánh Jerome", "St Jerome", "Saint Jerome", "Patinir"),
    # mỗi câu khớp một thẻ trong kho tư liệu của kịch bản (C1, C3, C4, C6, C9, C11, C12)
    quick_prompts=["Người đàn ông trong tranh là ai?",
                   "Vì sao ông ở cùng một con sư tử?",
                   "Những người ở phía xa đang làm gì?",
                   "Vì sao phong cảnh lớn hơn nhân vật?",
                   "Vì sao núi phía xa có màu xanh?",
                   "Joachim Patinir là ai?",
                   "Bức tranh được vẽ khi nào?"],
)

# Thêm tranh: khai báo một Painting như MONA_LISA rồi đưa vào các danh sách dưới đây.
ALL_PAINTINGS = (MONA_LISA, ARNOLFINI, MADONNA, RED_TURBAN, LEAL, ST_JEROME)
PAINTINGS: dict[str, Painting] = {p.id: p for p in ALL_PAINTINGS}
DEFAULT_ID = MONA_LISA.id               # chỉ dùng khi đường dẫn có id tranh không hợp lệ
FEATURED = list(ALL_PAINTINGS)
GRID = list(ALL_PAINTINGS)
# Tab lọc ở Kho tranh: "Tất cả" + các nhóm trong Painting.filters
FILTERS = ["Tất cả", "Phục Hưng Ý", "Phục Hưng phương Bắc", "Nổi tiếng", "Viên ngọc ẩn"]
# id tranh -> id tranh gợi ý tiếp theo (màn Kết quả): đi vòng qua cả kho
NEXT_STORY: dict[str, str] = {p.id: ALL_PAINTINGS[(i + 1) % len(ALL_PAINTINGS)].id
                              for i, p in enumerate(ALL_PAINTINGS)}

# Nội dung trang Khám phá (thời Phục Hưng) nằm trong aura/topics.py

FEELINGS = [("😶", "Chưa kết nối"), ("🙂", "Ít kết nối"), ("😊", "Có chút kết nối"),
            ("🥰", "Thấy đồng cảm"), ("😍", "Rất đồng cảm")]
