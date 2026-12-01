"""Kịch bản Socratic: Đức Mẹ Sistine (Raphael). Chạy: python content/paintings/sistine-madonna/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Sistine Madonna"
BRIEF = {
 "title_vi": "Đức Mẹ Sistine", "artist_vi": "Raphael", "painting_type": "religious",
 "figure_terms": "người mẹ / các nhân vật",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người mẹ bế con", "short": "Người mẹ bế con",
   "keywords": ["người mẹ", "đứa bé", "bế con", "ở giữa", "đức mẹ", "áo xanh"]},
  {"id": "BRANCH_2B", "title": "Ông lão áo vàng", "short": "Ông lão áo vàng",
   "keywords": ["ông lão", "áo vàng", "bên trái", "chỉ tay", "mũ ba tầng", "sixtus"]},
  {"id": "BRANCH_2C", "title": "Người phụ nữ quỳ", "short": "Người phụ nữ quỳ",
   "keywords": ["người phụ nữ quỳ", "bên phải", "cúi nhìn", "barbara", "tay áo vàng"]},
  {"id": "BRANCH_2D", "title": "Hai thiên thần nhỏ", "short": "Hai thiên thần nhỏ",
   "keywords": ["thiên thần nhỏ", "hai em bé", "tì cằm", "có cánh", "phía dưới"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "ánh mắt nghiêm trang của mẹ và con"},
                 "BRANCH_3B": {"title": "Bước về phía người xem", "focus": "người mẹ như bước ra từ tấm rèm về phía người xem"},
                 "BRANCH_3C": {"title": "Giữa trời và đất", "focus": "mây trời phía trên, gờ bàn thờ phía dưới"}},
 "facts": [
  {"code": "C1", "topic": "Ai đặt vẽ, vẽ khi nào", "source": W, "keywords": ["ai đặt", "vẽ khi nào", "julius", "piacenza", "nhà thờ"],
   "trigger_condition": "Hỏi bức tranh được vẽ khi nào, cho ai",
   "content": "Raphael nhận lời đặt vẽ của Giáo hoàng Julius II năm 1512, cho nhà thờ San Sisto ở Piacenza, và có lẽ vẽ trong khoảng 1513–1514. Đây là một trong những bức Đức Mẹ cuối cùng của Raphael. Giorgio Vasari gọi đó là một tác phẩm thật hiếm có và phi thường."},
  {"code": "C2", "topic": "Những nhân vật trong tranh", "source": W, "keywords": ["là ai", "nhân vật", "ông lão", "người phụ nữ", "sixtus", "barbara"],
   "trigger_condition": "Hỏi các nhân vật là ai",
   "content": "Đức Mẹ bế Chúa Hài Đồng đứng trên mây, trước hàng chục gương mặt thiên thần mờ ảo. Bên trái là Thánh Sixtus, bên phải là Thánh Barbara; hợp đồng đặt vẽ yêu cầu phải có cả hai vị thánh này. Giáo hoàng Julius II đặt vẽ để tưởng nhớ chú mình là Giáo hoàng Sixtus IV."},
  {"code": "C3", "topic": "Kích thước và màu vẽ", "source": W, "keywords": ["kích thước", "chất liệu", "màu", "bao lớn", "vẽ bằng gì"],
   "trigger_condition": "Hỏi kích thước, chất liệu",
   "content": "Tranh sơn dầu trên vải, cao 265 cm, rộng 196 cm. Phân tích màu cho thấy tấm rèm xanh lục pha khoáng malachite với orpiment, áo choàng xanh của Đức Mẹ dùng ultramarine thiên nhiên pha trắng chì, còn tay áo vàng của Thánh Barbara pha vàng chì thiếc với đỏ son."},
  {"code": "C4", "topic": "Hai thiên thần nhỏ nổi tiếng", "source": W, "keywords": ["thiên thần nhỏ", "hai em bé", "nổi tiếng", "putti", "bưu thiếp"],
   "trigger_condition": "Hỏi về hai thiên thần nhỏ phía dưới",
   "content": "Hai thiên thần nhỏ có cánh tì khuỷu tay ở phía dưới đã trở nên nổi tiếng riêng. Ngay từ năm 1913, nhà văn Gustav Kobbé đã viết rằng không có thiên thần nhỏ nào nổi tiếng bằng hai em bé tựa trên mặt bàn thờ trong bức tranh này."},
  {"code": "C5", "topic": "Bức tranh đắt nhất một thời", "source": W, "keywords": ["giá", "mua", "dresden", "augustus", "đắt nhất"],
   "trigger_condition": "Hỏi bức tranh về Dresden thế nào",
   "content": "Năm 1754, vua Augustus III của Ba Lan mua bức tranh với giá 110.000–120.000 franc và đưa về Dresden; đây là giá cao nhất từng trả cho một bức tranh suốt nhiều thập kỷ. Tương truyền nhà vua còn dời ngai vàng của mình để bức tranh được treo ở chỗ đẹp hơn."},
  {"code": "C6", "topic": "Ảnh hưởng ở Đức và Nga", "source": W, "keywords": ["ảnh hưởng", "goethe", "dostoyevsky", "nietzsche", "lãng mạn"],
   "trigger_condition": "Hỏi vì sao bức tranh nổi tiếng",
   "content": "Bức tranh trở thành biểu tượng của chủ nghĩa Lãng mạn Đức thế kỷ 19, ảnh hưởng tới Goethe, Wagner và Nietzsche. Nhà văn Nga Dostoyevsky gọi đây là sự mặc khải lớn nhất của tinh thần con người. Có giai thoại kể Raphael được nhìn thấy Đức Mẹ trong một giấc mơ rồi mới vẽ."},
  {"code": "C7", "topic": "Những giai thoại", "source": W, "certainty": "contested", "keywords": ["giai thoại", "correggio", "bakunin", "chiến lũy"],
   "trigger_condition": "Hỏi có giai thoại nào về bức tranh",
   "content": "Tương truyền khi lần đầu thấy bức tranh, họa sĩ Correggio đã thốt lên: 'Tôi cũng là họa sĩ!'. Một giai thoại khác kể nhà cách mạng Bakunin từng đề nghị treo bức tranh lên chiến lũy ở Dresden năm 1849, vì tin quân Phổ quá có văn hóa để dám bắn vào một bức Raphael."},
  {"code": "C8", "topic": "Chiến tranh và trở về", "source": W, "certainty": "contested", "keywords": ["chiến tranh", "moscow", "liên xô", "đường hầm", "trả lại"],
   "trigger_condition": "Hỏi bức tranh ra sao trong chiến tranh",
   "content": "Trong Thế chiến II, bức tranh được cất trong một đường hầm; Hồng quân Liên Xô tìm thấy và đưa về Moscow, triển lãm hạn chế ở Bảo tàng Pushkin năm 1946. Năm 1955 Liên Xô trả tranh về Đức. Những chuyện kể về việc bức tranh được cứu trong điều kiện ẩm ướt khủng khiếp đã bị chính người trong cuộc gọi là bịa đặt."},
  {"code": "C9", "topic": "Nơi lưu giữ", "source": W, "keywords": ["ở đâu", "bảo tàng", "dresden", "hiện nay"],
   "trigger_condition": "Hỏi bức tranh hiện ở đâu",
   "content": "Bức tranh ở Phòng tranh Old Masters (Gemäldegalerie Alte Meister) tại Dresden, nơi các sách hướng dẫn đều gọi nó là tác phẩm nổi bật nhất của bộ sưu tập. Năm 2012, bảo tàng tổ chức kỷ niệm 500 năm bức tranh."},
  {"code": "C10", "topic": "Cổ điển hay Kitô giáo", "source": W, "certainty": "contested", "keywords": ["ý nghĩa", "cổ điển", "nữ thần", "tranh luận", "winckelmann"],
   "trigger_condition": "Hỏi bức tranh có ý nghĩa gì",
   "content": "Nhà sử học nghệ thuật Winckelmann ca ngợi bức tranh năm 1764, mở ra cuộc tranh luận về chất cổ điển và chất Kitô giáo trong đó. Người Đức khi thì thấy Raphael là một tín hữu sùng đạo, khi thì thấy ông như một nghệ sĩ ngoại giáo, với một Đức Mẹ đẹp như nữ thần cổ đại."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Hai thiên thần nhỏ phía dưới là ai?",
                     "Ông lão và người phụ nữ hai bên là ai?", "Vì sao bức tranh nổi tiếng như vậy?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: tấm rèm xanh mở ra, người mẹ bế con trên mây, hai người hai bên và hai thiên thần nhỏ phía dưới. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Thiêng liêng", "Người mẹ đứng trên mây, giữa rèm mở: một khoảnh khắc rất thiêng.", q("Q1.1_A")),
   ("Như một sân khấu", "Cảm giác ấy có cơ sở: tấm rèm xanh kéo sang hai bên như mở màn.", q("Q1.1_B")),
   ("Dễ thương", "Hai thiên thần nhỏ tì cằm phía dưới khiến ai cũng muốn mỉm cười.", q("Q1.1_C")),
   ("Nghiêm trang, sâu lắng", "Ánh mắt của người mẹ và đứa bé đều rất nghiêm.", q("Q1.1_D")),
   ("Nhẹ nhàng, như bay", "Người mẹ như đang bước nhẹ trên mây.", q("Q1.1_E")),
   ("Cân đối, hài hòa", "Hai bên đối xứng, người mẹ ở giữa: một bố cục rất cân.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác thiêng liêng thường đến từ những chi tiết cụ thể. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người mẹ đứng trên mây", "Đứng trên mây là dấu hiệu bà không thuộc mặt đất.", b("BRANCH_2A")),
   ("Những gương mặt mờ trong mây", "Nhìn kỹ nền mây, có hàng chục gương mặt nhỏ ẩn hiện.", b("BRANCH_2E"), CL),
   ("Ông lão ngước nhìn lên", "Ông lão nhìn lên người mẹ với vẻ thành kính.", b("BRANCH_2B")),
   ("Người phụ nữ cúi đầu", "Người phụ nữ quỳ cúi đầu khiêm nhường.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem sự thiêng liêng ấy được tạo nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Bức tranh như một sân khấu. Bạn thấy điều gì làm cảm giác ấy rõ nhất?", [
   ("Tấm rèm xanh hai bên", "Tấm rèm kéo sang hai bên, như vừa mở màn.", b("BRANCH_2E"), CL),
   ("Gờ bàn thờ phía dưới", "Một gờ ngang ở dưới như mép sân khấu.", b("BRANCH_2D")),
   ("Người mẹ bước ra", "Người mẹ như đang bước ra từ sau tấm rèm.", b("BRANCH_2A")),
   ("Hai nhân vật hai bên", "Hai người hai bên như hai diễn viên phụ.", b("BRANCH_2B")),
 ], fb="Mình cùng xem sân khấu ấy được dựng nên thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Hai thiên thần nhỏ là chi tiết khiến nhiều người mỉm cười. Bạn muốn nhìn kỹ điều gì?", [
   ("Gương mặt hai em", "Hai gương mặt mơ màng, như đang nghĩ ngợi.", b("BRANCH_2D")),
   ("Cách hai em tì tay", "Một em tì cằm, một em khoanh tay.", b("BRANCH_2D")),
   ("Hai em đang nhìn gì", "Hai em đang nhìn lên phía trên.", b("BRANCH_2A")),
   ("Đứa bé trong tay người mẹ", "Còn một em bé khác trong tay người mẹ, trông rất khác.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn những em bé trong tranh nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Vẻ nghiêm trang thường hiện ra ở gương mặt. Bạn thấy nó rõ nhất ở ai?", [
   ("Người mẹ", "Gương mặt người mẹ không cười, ánh mắt sâu.", b("BRANCH_2A")),
   ("Đứa bé", "Đứa bé có ánh mắt nghiêm trang lạ lùng so với tuổi.", b("BRANCH_2A")),
   ("Ông lão", "Ông lão ngước nhìn với vẻ thành kính.", b("BRANCH_2B")),
   ("Người phụ nữ quỳ", "Người phụ nữ cúi xuống, gương mặt trầm tư.", b("BRANCH_2C")),
 ], fb="Mình cùng nhìn kỹ những gương mặt ấy nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác nhẹ nhàng, như bay thường đến từ đâu, theo bạn?", [
   ("Bước chân trên mây", "Người mẹ như bước nhẹ trên mây.", b("BRANCH_2A")),
   ("Tà áo bay", "Tà áo choàng phồng nhẹ như có gió.", b("BRANCH_2A")),
   ("Nền mây sáng", "Mây trắng sáng bao quanh mọi người.", b("BRANCH_2E"), CL),
   ("Mọi người đều trên mây", "Cả ông lão và người phụ nữ cũng quỳ trên mây.", b("BRANCH_2C")),
 ], fb="Mình cùng lần theo cảm giác nhẹ bẫng ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự cân đối thường đến từ cách sắp xếp. Bạn thấy điều gì làm bức tranh cân đối nhất?", [
   ("Hai người hai bên", "Ông lão bên trái, người phụ nữ bên phải.", b("BRANCH_2E")),
   ("Tấm rèm hai bên", "Hai vạt rèm đối xứng hai bên.", b("BRANCH_2E")),
   ("Hai thiên thần phía dưới", "Hai em bé cũng đối xứng nhau.", b("BRANCH_2D")),
   ("Người mẹ ở chính giữa", "Người mẹ là trục của mọi thứ.", b("BRANCH_2A")),
 ], fb="Mình cùng xem sự cân đối ấy được dựng thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người mẹ và đứa bé", "Mình cùng nhìn người mẹ bế con nhé.", b("BRANCH_2A")),
   ("Người bên trái", "Mình cùng nhìn ông lão áo vàng nhé.", b("BRANCH_2B")),
   ("Người bên phải", "Mình cùng nhìn người phụ nữ quỳ nhé.", b("BRANCH_2C")),
   ("Hai em bé phía dưới", "Mình cùng nhìn hai thiên thần nhỏ nhé.", b("BRANCH_2D")),
   ("Rèm, mây và ánh sáng", "Mình cùng lùi lại nhìn bố cục nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người mẹ bế con ở giữa nhé. Điều gì ở họ giữ mắt bạn lại đầu tiên?", [
   ("Hai ánh mắt nhìn thẳng", "Cả mẹ và con đều nhìn thẳng ra phía người xem.", q("Q2A.2_A")),
   ("Bước chân trên mây", "Người mẹ như đang bước tới, bàn chân chạm nhẹ lên mây.", q("Q2A.2_B")),
   ("Cách bà bế con", "Hai tay ôm đứa bé, tấm khăn quấn quanh.", q("Q2A.2_C")),
   ("Tà áo bay", "Áo choàng xanh và khăn phồng lên như có gió.", q("Q2A.2_B")),
 ], fb="Người mẹ và đứa bé là trung tâm của cả bức tranh."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào hai ánh mắt: của người mẹ và của đứa bé. Họ đang cảm thấy gì?", [
   ("Nghiêm trang", "Cả hai đều không cười, như đang nghĩ về điều gì lớn lao.", None),
   ("Lo lắng", "Có chút lo âu trong ánh mắt, nhất là ở đứa bé.", None),
   ("Bình thản", "Một sự bình thản sâu, không xao động.", None),
   ("Buồn", "Có người thấy một nỗi buồn nhẹ trong hai gương mặt.", None),
 ], fb="Hai ánh mắt nghiêm trang là điều khiến bức tranh khác những bức Đức Mẹ vui vẻ khác.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Một đứa bé mà có ánh mắt nghiêm trang như người lớn. Bạn cảm thấy thế nào về điều đó?", [
   ("Lạ lùng", "Ánh mắt ấy không giống một em bé bình thường.", None),
   ("Xúc động", "Như đứa bé đã biết trước những gì sẽ xảy ra.", None),
   ("Hơi đáng sợ", "Một ánh nhìn quá già dặn có thể khiến ta bối rối.", None),
 ], fb="Ánh mắt của đứa bé là một trong những điều được bàn nhiều nhất về bức tranh.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho ánh mắt người mẹ một từ, bạn chọn từ nào?", [
   ("Thấu hiểu", "Như bà hiểu điều gì đó rất sâu.", None),
   ("Kiên định", "Như bà đã chấp nhận và sẵn sàng.", None),
   ("Dịu dàng", "Dù nghiêm, ánh mắt vẫn có sự dịu dàng.", None),
   ("Xa xăm", "Như đang nhìn qua người xem tới một nơi rất xa.", None),
 ], fb="Đặt tên cho một ánh mắt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn bàn chân người mẹ trên mây và tà áo phồng lên. Bà đang đứng yên hay đang bước?", [
   ("Đang bước về phía trước", "Một chân như đang bước, tà áo bay theo.", None),
   ("Đứng yên", "Bà đứng vững trên mây, không di chuyển.", None),
   ("Như đang bay xuống", "Như bà đang hạ xuống từ trên cao.", None),
 ], fb="Chuyển động của người mẹ là một trong những sáng tạo của bức tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu người mẹ đang bước về phía trước, bà đang bước tới đâu?", [
   ("Tới chỗ người xem", "Như bà đang bước ra khỏi tranh, về phía mình.", b("BRANCH_3B")),
   ("Tới mặt đất", "Như bà đang từ trời xuống với con người.", b("BRANCH_3C")),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cùng nghĩ thêm nhé.", b("BRANCH_3B")),
 ], fb="Hướng bước chân của nhân vật có thể kể một câu chuyện lớn."),
 "Q2A.2_C": Q("Bạn thử nhìn cách người mẹ bế con: hai tay ôm vòng, đứa bé ngồi trên cánh tay. Bạn thấy cử chỉ ấy thế nào?", [
   ("Che chở", "Như bà đang bảo vệ đứa bé khỏi mọi điều.", None),
   ("Như đang trao con đi", "Có người thấy bà như đang đưa đứa bé ra cho thế giới.", None),
   ("Tự nhiên như mọi người mẹ", "Một cách bế con rất đời thường.", None),
 ], fb="Cách bế con nói lên mối quan hệ giữa mẹ và con.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Một người mẹ rất đời thường, nhưng lại đứng trên mây. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Vừa gần vừa xa", "Một người mẹ ai cũng hiểu, nhưng ở một nơi không ai tới được.", None),
   ("Thiêng liêng mà con người", "Một vị thánh mà vẫn mang tình mẫu tử bình thường.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Sự kết hợp giữa đời thường và thiêng liêng là nét đặc biệt của tranh Raphael.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C10")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ông lão mặc áo choàng vàng ở bên trái nhé. Điều gì ở ông thu hút bạn đầu tiên?", [
   ("Ánh mắt ngước lên", "Ông ngước nhìn người mẹ với vẻ thành kính.", q("Q2B.2_A")),
   ("Bàn tay chỉ ra ngoài", "Một tay ông chỉ ra phía ngoài bức tranh.", q("Q2B.2_B")),
   ("Áo choàng vàng lộng lẫy", "Tấm áo vàng thêu hoa văn rất sang trọng.", q("Q2B.2_C")),
   ("Chiếc mũ dưới chân", "Ở góc dưới bên trái có một chiếc mũ cao đặt trên gờ.", q("Q2B.2_C")),
 ], fb="Ông lão bên trái là một trong hai vị thánh được yêu cầu phải có trong tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn gương mặt ông lão ngước lên người mẹ. Ánh mắt ấy cho bạn cảm giác gì?", [
   ("Thành kính", "Như đang chiêm ngưỡng một điều thiêng liêng.", None),
   ("Cầu xin", "Như đang xin điều gì cho ai đó.", None),
   ("Ngưỡng mộ", "Như nhìn một điều đẹp đẽ nhất.", None),
 ], fb="Ánh mắt của ông lão dẫn mắt người xem về người mẹ.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi ông lão là ai", "C2")),
 "Q2B.3_A": Q("Ông lão nhìn lên người mẹ, còn người mẹ nhìn ra người xem. Bạn thấy các ánh mắt ấy nối với nhau thế nào?", [
   ("Như một chuỗi", "Từ ông lão, qua người mẹ, tới người xem.", None),
   ("Như một tam giác", "Ông lão, người phụ nữ và người mẹ tạo một hình tam giác.", None),
   ("Mình chưa thấy", "Thử dõi theo từng ánh mắt một nhé.", None),
 ], fb="Các ánh mắt trong tranh là những sợi chỉ vô hình nối các nhân vật.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử nhìn bàn tay phải của ông lão: ngón tay chỉ ra phía người xem. Bạn nghĩ ông đang chỉ vào ai?", [
   ("Vào chính người xem", "Như ông đang giới thiệu người xem với người mẹ.", None),
   ("Vào những người cầu nguyện", "Như đang chỉ về những người đứng trước bàn thờ.", None),
   ("Vào thế giới bên ngoài", "Như nói: đây là thế giới cần được che chở.", None),
 ], fb="Một bàn tay chỉ ra ngoài khung tranh là cách mời người xem vào câu chuyện.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Ông lão một tay đặt lên ngực, một tay chỉ ra ngoài. Bạn thấy hai cử chỉ ấy nói điều gì?", [
   ("Ông đang cầu xin cho người khác", "Tay trên ngực là lòng thành, tay chỉ ra là người được cầu cho.", None),
   ("Ông đang giới thiệu", "Như người dẫn đường giữa người mẹ và người xem.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, cử chỉ này có nhiều cách hiểu.", None),
 ], fb="Hai bàn tay cùng một lúc có thể kể một câu chuyện trọn vẹn.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Ông lão mặc áo choàng vàng lộng lẫy, và một chiếc mũ cao đặt dưới chân, trên gờ. Bạn nghĩ ông là người thế nào?", [
   ("Một người có địa vị rất cao", "Áo lộng lẫy và chiếc mũ cao gợi một người đứng đầu.", None),
   ("Một người khiêm nhường", "Ông bỏ mũ xuống, như tỏ lòng kính trọng.", None),
   ("Cả hai", "Một người quyền cao mà vẫn khiêm nhường trước điều thiêng liêng.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, thử nhìn chiếc mũ dưới chân ông nhé.", None),
 ], fb="Bỏ mũ xuống trước người mẹ là một cử chỉ rất ý nghĩa.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Chiếc mũ đặt trên gờ phía dưới, gần chỗ hai thiên thần nhỏ. Bạn thấy vị trí ấy có ý nghĩa gì?", [
   ("Nối ông với mặt đất", "Mũ ở dưới, ông ở trên mây: như đã rời xa quyền lực trần thế.", None),
   ("Chỉ để cân bố cục", "Một vật nhỏ ở góc dưới cân với thiên thần bên phải.", None),
   ("Mình chưa để ý chiếc mũ", "Thử nhìn góc dưới bên trái, trên gờ ngang nhé.", None),
 ], fb="Những đồ vật nhỏ ở rìa tranh thường giấu những ý nghĩa lớn.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người phụ nữ quỳ ở bên phải nhé. Điều gì ở cô thu hút bạn đầu tiên?", [
   ("Ánh mắt cúi xuống", "Cô cúi nhìn xuống phía dưới, về phía hai thiên thần nhỏ.", q("Q2C.2_A")),
   ("Dáng quỳ mềm mại", "Thân người xoay nhẹ, tay đặt lên ngực.", q("Q2C.2_B")),
   ("Tay áo vàng sáng", "Tay áo vàng nổi bật bên cạnh áo xanh lục.", q("Q2C.2_C")),
   ("Mái tóc vấn cao", "Mái tóc được vấn gọn gàng, có chiếc trâm nhỏ.", q("Q2C.2_B")),
 ], fb="Người phụ nữ quỳ là vị thánh thứ hai được yêu cầu trong tranh."),
 "Q2C.2_A": Q("Ông lão nhìn lên, còn người phụ nữ nhìn xuống. Bạn thấy hai hướng nhìn ấy nói gì?", [
   ("Một người hướng về trời, một người hướng về đất", "Hai vị thánh như nối hai thế giới.", None),
   ("Một người cầu xin, một người khiêm nhường", "Hai thái độ khác nhau trước điều thiêng liêng.", None),
   ("Chỉ để cân bố cục", "Hai hướng nhìn ngược nhau làm bức tranh cân.", None),
 ], fb="Hai hướng nhìn ngược nhau tạo một vòng tròn cho ánh mắt người xem.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người phụ nữ cúi nhìn về phía hai thiên thần nhỏ, hay về phía người xem phía dưới. Bạn nghĩ cô nhìn ai?", [
   ("Hai thiên thần nhỏ", "Như cô đang trìu mến nhìn hai em bé.", None),
   ("Những người đứng dưới bàn thờ", "Như cô đang nhìn xuống những người cầu nguyện.", None),
   ("Không ai cả, cô đang trầm tư", "Như cô đang chìm trong suy nghĩ.", None),
 ], fb="Hướng nhìn của người phụ nữ mở ra một lối đi xuống dưới.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C2")),
 "Q2C.2_B": Q("Bạn thử nhìn dáng quỳ của người phụ nữ: thân xoay nhẹ, tay đặt lên ngực, đầu nghiêng. Dáng ấy gợi cho bạn điều gì?", [
   ("Duyên dáng", "Một dáng quỳ mềm mại như đang múa.", None),
   ("Khiêm nhường", "Quỳ và cúi đầu là dấu hiệu khiêm tốn.", None),
   ("Dịu dàng", "Một sự dịu dàng nữ tính.", None),
 ], fb="Dáng người của người phụ nữ cân lại với dáng cứng cỏi của ông lão.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nếu so ông lão và người phụ nữ, bạn thấy họ khác nhau thế nào?", [
   ("Già và trẻ", "Một ông lão râu bạc và một người phụ nữ trẻ.", None),
   ("Mạnh mẽ và dịu dàng", "Một người chỉ tay dứt khoát, một người cúi đầu mềm mại.", None),
   ("Trời và đất", "Một người nhìn lên, một người nhìn xuống.", None),
 ], fb="Hai vị thánh như hai nửa bổ sung cho nhau.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Tay áo vàng của người phụ nữ sáng lên bên cạnh tấm áo xanh lục. Bạn thấy màu sắc ấy làm gì cho bức tranh?", [
   ("Cân với áo vàng của ông lão", "Hai mảng vàng ở hai bên giữ cho bức tranh cân đối.", None),
   ("Làm cô nổi bật", "Một mảng sáng ở bên phải thu hút ánh nhìn.", None),
   ("Làm bức tranh ấm áp", "Màu vàng mang lại hơi ấm cho nền mây lạnh.", None),
 ], fb="Màu sắc lặp lại hai bên là cách giữ cân bằng cho bố cục.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về màu vẽ", "C3")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn hai thiên thần nhỏ ở phía dưới, tì tay lên gờ nhé. Điều gì ở hai em thu hút bạn đầu tiên?", [
   ("Em tì cằm lên tay", "Một em tì cằm lên tay, mắt nhìn lên.", q("Q2D.2_A")),
   ("Em khoanh tay", "Một em khoanh tay trên gờ, cũng nhìn lên.", q("Q2D.2_A")),
   ("Đôi cánh nhỏ", "Những đôi cánh nhỏ xíu sau lưng hai em.", q("Q2D.2_B")),
   ("Vẻ mặt mơ màng", "Hai gương mặt như đang chán, hay đang nghĩ ngợi.", q("Q2D.2_C")),
 ], fb="Hai thiên thần nhỏ đã trở nên nổi tiếng gần như ngang với cả bức tranh."),
 "Q2D.2_A": Q("Bạn thử nhìn dáng tì tay của hai em. Hai em trông như đang làm gì?", [
   ("Đang chờ đợi", "Như những đứa trẻ chờ một điều gì đó xảy ra.", None),
   ("Đang mơ mộng", "Như đang nghĩ về một điều xa xôi.", None),
   ("Đang chán", "Một dáng tì cằm rất giống trẻ con khi chán.", None),
   ("Đang ngắm nhìn", "Như đang ngước nhìn người mẹ phía trên.", None),
 ], fb="Dáng tì tay của hai em là một trong những hình ảnh được chép lại nhiều nhất.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về hai thiên thần nhỏ", "C4")),
 "Q2D.3_A": Q("Hai em bé rất đời thường đặt dưới một cảnh rất thiêng liêng. Bạn thấy sự kết hợp ấy thế nào?", [
   ("Làm bức tranh gần gũi", "Hai em như kéo cảnh thiêng liêng về gần người xem.", None),
   ("Làm bức tranh vui hơn", "Một chút tinh nghịch giữa sự nghiêm trang.", None),
   ("Hơi lạc lõng", "Với bạn, hai em không hợp lắm với không khí chung.", None),
 ], fb="Một chi tiết đời thường có thể làm cảnh thiêng liêng trở nên ấm áp.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu phải đặt cho hai em một tên gọi chung, bạn chọn tên gì?", [
   ("Hai người chờ đợi", "Hợp với dáng tì tay nhìn lên.", None),
   ("Hai kẻ mơ mộng", "Hợp với ánh mắt xa xăm.", None),
   ("Hai khán giả nhỏ", "Như đang xem một vở kịch phía trên.", None),
   ("Hai người bạn", "Hai em như đôi bạn thân.", None),
 ], fb="Đặt tên cho nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Hai em có những đôi cánh rất nhỏ, gần như không thể bay. Bạn thấy điều đó gợi gì?", [
   ("Hai em không phải người thường", "Đôi cánh là dấu hiệu của thế giới thiên thần.", None),
   ("Đáng yêu", "Những đôi cánh nhỏ xíu làm hai em thêm dễ thương.", None),
   ("Mình chưa để ý đôi cánh", "Thử nhìn kỹ sau lưng hai em nhé.", None),
 ], fb="Đôi cánh nhỏ là dấu hiệu nhỏ mà quan trọng về thân phận nhân vật.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ngày nay hai em xuất hiện trên rất nhiều bưu thiếp, áp phích, đồ lưu niệm, tách khỏi bức tranh. Bạn nghĩ vì sao?", [
   ("Vì hai em rất dễ thương", "Sự dễ thương ai cũng yêu, không cần biết câu chuyện.", None),
   ("Vì dáng tì cằm rất quen", "Ai cũng từng có lúc tì cằm như vậy.", None),
   ("Mình không biết điều đó", "Giờ biết rồi, có lẽ lần sau bạn sẽ nhận ra hai em ở đâu đó.", None),
 ], fb="Một chi tiết có thể sống cuộc đời riêng, xa khỏi bức tranh gốc.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Bạn thử nhìn kỹ gương mặt hai em: mắt nhìn lên, miệng hơi chu. Hai em đang nghĩ gì, theo bạn?", [
   ("Không hiểu chuyện gì đang xảy ra", "Như những đứa trẻ thấy người lớn làm điều khó hiểu.", None),
   ("Đang ngắm nhìn điều đẹp đẽ", "Như đang ngưỡng mộ người mẹ phía trên.", None),
   ("Đang nghĩ chuyện riêng", "Như không để ý tới cảnh phía trên.", None),
 ], fb="Đoán suy nghĩ của nhân vật là cách mình bước vào câu chuyện.", d=b("BRANCH_3A"),
    **cond("Người dùng muốn biết vì sao hai em nổi tiếng", b("BRANCH_3D"))),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn tấm rèm xanh hai bên nhé. Tấm rèm làm gì cho bức tranh?", [
   ("Như mở màn một vở kịch", "Rèm kéo ra như sân khấu vừa mở.", None),
   ("Như mở ra một thị kiến", "Như vén bức màn để thấy điều thiêng liêng.", None),
   ("Như một khung cửa", "Hai vạt rèm làm khung cho cảnh ở giữa.", None),
 ], fb="Tấm rèm biến bức tranh thành một khoảnh khắc được hé lộ.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nhìn thật kỹ nền mây sáng sau người mẹ. Bạn có thấy gì ẩn trong mây không?", [
   ("Rất nhiều gương mặt nhỏ", "Hàng chục gương mặt thiên thần mờ ảo ẩn trong mây.", None),
   ("Chỉ thấy mây", "Thử phóng to nền phía sau người mẹ nhé, có những gương mặt rất mờ.", None),
   ("Như một đám đông", "Một đám đông thiên thần như đang đứng nhìn từ trong mây.", None),
 ], fb="Những gương mặt ẩn trong mây là một bí mật nhỏ của bức tranh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về những gương mặt trong mây", "C2")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Nền mây sau người mẹ", "Nền mây sáng như phát ra ánh sáng.", q("Q2E.3_A")),
   ("Gương mặt người mẹ và đứa bé", "Hai gương mặt sáng rõ ở giữa.", q("Q2E.3_B")),
   ("Áo vàng của ông lão", "Tấm áo vàng bắt sáng rất mạnh.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn màu áo nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng như phát ra từ phía sau người mẹ. Điều đó làm bà trông thế nào?", [
   ("Như có hào quang", "Ánh sáng sau lưng như vầng hào quang tự nhiên.", None),
   ("Như vừa bước ra từ ánh sáng", "Bà như từ ánh sáng đi tới người xem.", None),
   ("Nổi bật hẳn", "Bóng người hiện lên rõ trên nền sáng.", None),
 ], fb="Ánh sáng phía sau là cách tôn vinh nhân vật mà không cần vẽ thêm gì.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Hai gương mặt người mẹ và đứa bé được chiếu sáng dịu dàng. Bạn thấy ánh sáng ấy thế nào?", [
   ("Mềm mại", "Không có bóng gắt, gương mặt rất mịn.", None),
   ("Ấm áp", "Một thứ ánh sáng ấm như buổi sớm.", None),
   ("Trang nghiêm", "Ánh sáng làm gương mặt thêm nghiêm trang.", None),
 ], fb="Cách chiếu sáng gương mặt quyết định cảm xúc người xem đọc được.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nheo mắt nhìn các mảng màu: xanh lam, vàng, đỏ, xanh lục. Bạn thấy màu nào nổi bật nhất?", [
   ("Xanh lam của áo người mẹ", "Màu xanh lam ở giữa là màu quý và đậm nhất.", None),
   ("Xanh lục của tấm rèm", "Tấm rèm xanh lục bao quanh như khung tranh.", None),
   ("Vàng của hai vị thánh", "Hai mảng vàng hai bên cân nhau.", None),
 ], fb="Màu xanh lam của áo người mẹ được làm từ một loại khoáng rất quý.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu vẽ", "C3")),
 "Q2E.4": Q("Phía dưới có một gờ ngang, nơi hai thiên thần tì tay và chiếc mũ được đặt. Bạn thấy gờ ấy ngăn cách những gì?", [
   ("Thế giới trong tranh và thế giới người xem", "Gờ như mép sân khấu, ngăn khán giả với vở kịch.", None),
   ("Trời và đất", "Trên gờ là mây trời, dưới gờ là nơi con người đứng.", None),
   ("Không ngăn cách gì", "Với bạn, gờ chỉ là chỗ để hai em tì tay.", None),
   ("Mình chưa để ý gờ ấy", "Thử nhìn đường ngang ngay dưới chân hai thiên thần nhỏ nhé.", None),
 ], fb="Một đường gờ đơn giản có thể là ranh giới giữa hai thế giới.", d=b("BRANCH_3B")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Đứa bé trong tay người mẹ nghiêm trang, còn hai thiên thần nhỏ phía dưới thì mơ màng. Bạn thấy sự khác nhau ấy kể điều gì?",
   "Nếu hai thiên thần nhỏ cũng nhìn thẳng ra người xem như người mẹ, bạn nghĩ cảm giác của bức tranh sẽ thay đổi thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Ông lão nhìn lên, người phụ nữ nhìn xuống. Bạn thấy hai vị thánh như hai người dẫn đường thế nào?",
   "Nếu cả hai cùng nhìn lên người mẹ, bạn nghĩ người xem có còn thấy mình được mời vào không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Ông lão chỉ ra phía người xem, người mẹ nhìn ra phía người xem. Bạn thấy hai cử chỉ ấy nói với bạn điều gì?",
   "Nếu ông lão chỉ lên trời thay vì chỉ ra ngoài, bạn nghĩ bức tranh sẽ hướng về ai?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Tấm rèm mở ra và người mẹ bước tới. Bạn thấy đó là khoảnh khắc trước hay sau một điều quan trọng?",
   "Nếu tấm rèm khép lại một nửa, che bớt người mẹ, bạn nghĩ bức tranh có còn nghiêm trang không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Người phụ nữ cúi nhìn xuống phía hai thiên thần nhỏ. Bạn thấy ánh nhìn ấy nối hai tầng của bức tranh thế nào?",
   "Nếu hai thiên thần nhỏ không có ở đó, bạn nghĩ người phụ nữ đang nhìn vào đâu?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Hai thiên thần tì tay trên gờ, ngay ranh giới với người xem. Bạn thấy hai em thuộc về thế giới nào?",
   "Nếu không có gờ ngang phía dưới, bạn nghĩ bức tranh có còn giống một sân khấu không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chính của bức tranh là gì?", [
   ("Nghiêm trang", "Ánh mắt của mẹ và con làm cả bức tranh nghiêm lại.", q("Q3A.2_A")),
   ("Thành kính", "Hai vị thánh hai bên đều thể hiện sự kính cẩn.", q("Q3A.2_B")),
   ("Dịu dàng", "Tình mẹ con và vẻ đáng yêu của hai thiên thần.", q("Q3A.2_C")),
   ("Chờ đợi", "Như mọi người đang chờ một điều sắp xảy ra.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Mỗi nhân vật một cảm xúc khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Vì sao một bức tranh mẹ con lại nghiêm trang đến vậy, theo bạn?", [
   ("Vì họ biết điều sắp xảy ra", "Như họ đã thấy trước một tương lai không dễ dàng.", None),
   ("Vì đây là tranh thờ", "Một bức tranh treo trên bàn thờ cần sự trang nghiêm.", None),
   ("Vì họ đang nhìn người xem", "Ánh nhìn thẳng làm người xem cũng phải nghiêm lại.", None),
 ], fb="Sự nghiêm trang có thể đến từ câu chuyện hay từ nơi bức tranh được treo.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự thành kính hiện rõ nhất ở đâu?", [
   ("Ở ánh mắt ông lão", "Ông ngước lên với lòng thành kính.", None),
   ("Ở dáng quỳ của người phụ nữ", "Cô cúi đầu khiêm nhường.", None),
   ("Ở chiếc mũ đặt xuống", "Bỏ mũ là cử chỉ tôn kính.", None),
 ], fb="Sự thành kính có thể đọc qua ánh mắt, dáng người và cả đồ vật.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự dịu dàng hiện ra rõ nhất ở đâu?", [
   ("Ở vòng tay người mẹ", "Vòng tay ôm con là sự dịu dàng của mọi người mẹ.", None),
   ("Ở hai thiên thần nhỏ", "Sự hồn nhiên của hai em làm bức tranh mềm lại.", None),
   ("Ở người phụ nữ quỳ", "Dáng nghiêng mềm mại của cô.", None),
 ], fb="Sự dịu dàng làm cân lại vẻ nghiêm trang của bức tranh.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự dịu dàng ấy rõ hơn. Đó là chi tiết nào?", [
   ("Bàn tay người mẹ", "Bàn tay ôm con nhẹ nhàng.", q("Q3A.4")),
   ("Má đứa bé áp vào mẹ", "Đứa bé tựa vào mẹ rất tự nhiên.", q("Q3A.4")),
   ("Mây mềm bao quanh", "Nền mây mềm như bông, mình cùng nghĩ thêm về không gian nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Nếu mọi người đang chờ đợi, bạn nghĩ họ chờ điều gì?", [
   ("Người mẹ bước tới", "Như chờ người mẹ bước ra khỏi khung tranh.", None),
   ("Một lời cầu nguyện được nghe", "Như ông lão đang chờ lời cầu xin được đáp.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Sự chờ đợi làm bức tranh tĩnh trở thành một khoảnh khắc có trước có sau.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trên xuống dưới, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ nghiêm trang tới hồn nhiên", "Từ ánh mắt người mẹ xuống tới hai thiên thần nhỏ.", None),
   ("Từ thiêng liêng tới đời thường", "Từ mây trời xuống tới gờ bàn thờ.", None),
   ("Mình chưa thấy quy luật", "Thử đi chậm từ trên xuống dưới nhé.", None),
 ], fb="Đọc cảm xúc theo chiều dọc là đọc bức tranh như một bậc thang.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người mẹ", "Mình cùng quay lại người mẹ bế con nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người mẹ bước về phía mình", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Giữa trời và đất", "Mình cùng nghĩ về mây trời và gờ bàn thờ nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một niềm tin. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một thị kiến thiêng liêng", "Khoảnh khắc người mẹ hiện ra trước con người.", None),
   ("Tình mẫu tử", "Tình mẹ con được nâng lên thành điều thiêng liêng.", None),
   ("Vẻ đẹp lý tưởng", "Một vẻ đẹp hoàn hảo mà nhiều thế hệ ngưỡng mộ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Tình mẹ con là cảm xúc mà nhiều người cùng chia sẻ.", None),
   ("Có lẽ khác", "Người có đức tin và người không có sẽ thấy khác nhau.", None),
   ("Có người chỉ nhớ hai thiên thần nhỏ", "Một nhận xét đúng: nhiều người biết hai em trước khi biết cả bức tranh.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Người mẹ như bước ra từ tấm rèm, về phía người xem; ông lão chỉ tay ra phía người xem. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người được đón tiếp", "Như người mẹ đang bước tới gặp mình.", q("Q3B.2_A")),
   ("Người được giới thiệu", "Như ông lão đang chỉ mình cho người mẹ.", q("Q3B.2_B")),
   ("Khán giả trước sân khấu", "Như ngồi dưới xem một vở kịch thiêng.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Bức tranh này được vẽ để hướng về người đứng trước nó."),
 "Q3B.2_A": Q("Nếu người mẹ đang bước tới gặp bạn, bạn cảm thấy thế nào?", [
   ("Xúc động", "Một khoảnh khắc được đón tiếp thật trang trọng.", None),
   ("Bối rối", "Ánh mắt nghiêm trang khiến mình không biết phải làm gì.", None),
   ("Bình yên", "Như được một người mẹ đón về.", None),
 ], fb="Cảm giác được đón tiếp là điều bức tranh muốn người xem trải nghiệm.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bức tranh vốn treo trên bàn thờ nhà thờ. Bạn nghĩ người đứng trước bàn thờ năm xưa cảm thấy thế nào khi được ông lão chỉ tới?", [
   ("Được che chở", "Như có người cầu xin giúp mình.", None),
   ("Được nhìn thấy", "Như mình không bị lãng quên.", None),
   ("Được mời gọi", "Như được mời bước gần hơn tới điều thiêng liêng.", None),
 ], fb="Nghĩ về người xem năm xưa giúp hiểu bức tranh được vẽ để làm gì.", d=q("Q3B.5"),
    **trig("Người dùng hỏi bức tranh được treo ở đâu", "C1")),
 "Q3B.2_C": Q("Là khán giả trước sân khấu, bạn thấy hai thiên thần nhỏ ở gần mình nhất hay xa nhất?", [
   ("Gần nhất", "Hai em tì trên gờ, ngay mép sân khấu, gần người xem nhất.", None),
   ("Xa nhất", "Với bạn, hai em vẫn thuộc thế giới thiên thần.", None),
   ("Như những người bạn ngồi cùng", "Hai em như cũng đang xem, giống mình.", None),
 ], fb="Hai thiên thần nhỏ như cầu nối giữa sân khấu và khán giả.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người mẹ có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đây là con tôi", "Một câu như đang trao đứa bé cho thế giới.", None),
   ("Đừng sợ", "Một lời trấn an từ ánh mắt nghiêm mà dịu.", None),
   ("Mình không đoán được", "Một gương mặt như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng người mẹ quay mặt đi, chỉ nhìn đứa bé trong tay. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất đi sự kết nối với người xem", "Không còn ánh nhìn, người xem chỉ còn đứng ngoài.", None),
   ("Ấm áp và riêng tư hơn", "Một khoảnh khắc mẹ con riêng tư.", None),
   ("Bớt nghiêm trang", "Một cái nhìn xuống con sẽ làm không khí mềm lại.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía trên là mây và những gương mặt thiên thần, phía dưới là gờ bàn thờ và hai em bé tì tay. Bạn thấy bức tranh đang nối hai thế giới nào?", [
   ("Trời và đất", "Từ mây trời xuống tới mặt đất nơi con người đứng.", q("Q3C.2_A")),
   ("Thiêng liêng và đời thường", "Từ người mẹ thiêng liêng tới hai em bé rất đời thường.", q("Q3C.2_B")),
   ("Tranh và người xem", "Từ thế giới trong tranh tới thế giới ngoài tranh.", q("Q3C.2_C")),
 ], fb="Bức tranh như một chiếc cầu được dựng theo chiều dọc."),
 "Q3C.2_A": Q("Nhớ lại một khoảnh khắc bạn thấy điều gì đó rất lớn lao chạm tới đời sống hằng ngày của mình, cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Khoảnh khắc ấy luôn có chút ngỡ ngàng và trang nghiêm.", None),
   ("Có, nhưng không trang trọng như vậy", "Ngoài đời, những khoảnh khắc ấy thường giản dị hơn.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Vì sao họa sĩ đặt hai em bé rất đời thường ở ngay dưới một cảnh rất thiêng liêng, theo bạn?", [
   ("Để người xem dễ đến gần", "Bắt đầu từ hai em, người xem dễ bước vào cảnh trên.", None),
   ("Để cân lại sự nghiêm trang", "Một chút hồn nhiên làm bức tranh bớt nặng.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý, họa sĩ không để lại lời giải thích.", None),
 ], fb="Đặt đời thường cạnh thiêng liêng là một lựa chọn tinh tế của bố cục.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Gờ ngang phía dưới như mép một khung cửa sổ. Bạn thấy mình đang nhìn vào hay đang được nhìn ra?", [
   ("Mình đang nhìn vào", "Như nhìn qua cửa sổ vào một thế giới khác.", None),
   ("Mình đang được nhìn ra", "Như người trong tranh đang nhìn ra thế giới của mình.", None),
   ("Cả hai cùng lúc", "Một cánh cửa nhìn từ hai phía.", None),
 ], fb="Một khung cửa trong tranh luôn đặt câu hỏi ai đang nhìn ai.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như chiếc cầu giữa hai thế giới. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Khi các tầng nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy gần gũi hơn", "Một cảnh thiêng liêng giờ đã có lối vào cho mình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hai em bé", "Mình cùng quay lại hai thiên thần nhỏ nhé.", b("BRANCH_2D")),
 ], fb="Nhìn bức tranh theo chiều dọc thường làm nó trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai đặt vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Các nhân vật là ai?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Vì sao hai thiên thần nhỏ nổi tiếng?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Bức tranh về Dresden thế nào?", "", q("Q3D.2_D"), {"context": ["C5", "C9"]}),
   ("Vì sao bức tranh nổi tiếng như vậy?", "", q("Q3D.2_E"), {"context": ["C6", "C10"]}),
   ("Có giai thoại nào thú vị không?", "", q("Q3D.2_F"), {"context": ["C7"]}),
   ("Bức tranh ra sao trong chiến tranh?", "", q("Q3D.2_G"), {"context": ["C8"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh đặt vẽ để tưởng nhớ một người chú đã mất. Biết vậy, bạn nhìn lại ông lão có thấy khác không?", [
   ("Có, ông mang một nỗi nhớ", "Ông lão giờ như mang theo cả lòng tưởng nhớ của người đặt vẽ.", S4),
   ("Mình muốn nhìn lại ông", "Mình cùng quay lại ông lão áo vàng nhé.", b("BRANCH_2B")),
   ("Cảm nhận vẫn như trước", "Những gì bạn thấy bằng mắt đã đủ để cảm nhận ông.", S4),
 ], fb="Biết lý do bức tranh ra đời giúp hiểu những nhân vật trong đó."),
 "Q3D.2_B": Q("Biết tên hai vị thánh rồi, bạn có muốn nhìn lại cách họ đứng hai bên người mẹ không?", [
   ("Có", "Mình cùng quay lại người phụ nữ quỳ nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Tên gọi giúp mình nhớ, còn dáng người giúp mình hiểu."),
 "Q3D.2_C": Q("Hai em bé nhỏ ở góc tranh lại nổi tiếng hơn nhiều bức tranh khác. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Một chi tiết nhỏ có thể sống cuộc đời riêng.", S4),
   ("Hơi tiếc", "Nhiều người biết hai em mà không biết cả bức tranh.", S4),
   ("Mình muốn nhìn lại hai em", "Mình cùng quay lại hai thiên thần nhỏ nhé.", b("BRANCH_2D")),
 ], fb="Có những chi tiết vượt ra khỏi bức tranh để thành biểu tượng riêng."),
 "Q3D.2_D": Q("Một vị vua trả giá cao nhất thời ấy và dời cả ngai vàng để treo bức tranh. Bạn nghĩ gì về điều đó?", [
   ("Bức tranh hẳn rất đặc biệt", "Chỉ một tác phẩm phi thường mới được đối xử như vậy.", S4),
   ("Hơi quá", "Dời ngai vàng vì một bức tranh là điều khó tin.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Cách người ta đối xử với một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.2_E": Q("Bức tranh từng được nhiều nhà văn, nhà soạn nhạc, triết gia ca ngợi. Bạn có thấy được điều họ thấy không?", [
   ("Có, mình hiểu vì sao", "Ánh mắt và sự hài hòa của bức tranh có sức lay động lớn.", None),
   ("Chưa hẳn", "Mỗi người cảm nhận khác nhau, không cần giống người nổi tiếng.", None),
   ("Mình muốn nhìn lâu hơn", "Có những bức tranh cần nhiều lần nhìn mới lên tiếng.", None),
 ], fb="Cảm nhận của bạn quan trọng không kém lời ca ngợi của người khác.", d=S4),
 "Q3D.2_F": Q("Giai thoại thì chưa chắc đúng, nhưng vẫn được kể mãi. Bạn thích giai thoại nào hơn?", [
   ("Người họa sĩ thốt lên 'Tôi cũng là họa sĩ'", "Một khoảnh khắc ngưỡng mộ giữa hai nghệ sĩ.", S4),
   ("Bức tranh treo trên chiến lũy", "Một ý tưởng táo bạo về sức mạnh của nghệ thuật.", S4),
   ("Mình thích sự thật hơn", "Một thái độ tỉnh táo: tách giai thoại khỏi tư liệu.", S4),
 ], fb="Phân biệt giai thoại và tư liệu là kỹ năng quan trọng khi đọc về nghệ thuật."),
 "Q3D.2_G": Q("Bức tranh đã đi từ Ý sang Đức, sang Nga rồi về lại Đức. Biết hành trình ấy, bạn nhìn bức tranh có khác không?", [
   ("Quý giá hơn", "Một bức tranh đã qua bao biến cố càng đáng trân trọng.", S4),
   ("Như một nhân chứng lịch sử", "Bức tranh mang theo cả câu chuyện của nhiều quốc gia.", S4),
   ("Không khác nhiều", "Với bạn, bức tranh vẫn là bức tranh.", S4),
 ], fb="Hành trình của một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Mình cùng thử một hướng nhìn mới nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Mình cùng xem cách hiểu ấy dựa vào đâu nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt một thiên thần nhỏ", "Nhìn từ đó, người lớn phía trên đang làm điều gì thật trang trọng.", None),
   ("Qua mắt đứa bé trong tay mẹ", "Nhìn từ đó, thế giới phía trước là nơi mình sắp bước vào.", None),
   ("Qua mắt ông lão", "Nhìn từ đó, người mẹ là điều đẹp nhất mình từng thấy.", None),
   ("Qua mắt người phụ nữ quỳ", "Nhìn từ đó, những người phía dưới cần được che chở.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Một người kể khác đã cho bạn một bức tranh khác.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Dựa vào những gì nhìn thấy là cách hiểu có điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Cảm xúc riêng cũng là một nguồn hiểu tranh rất thật.", None),
   ("Thông tin mình đã đọc", "Thông tin giúp mình nhìn rõ hơn những gì có trên tranh.", None),
   ("Kết hợp tất cả", "Kết hợp nhiều nguồn thường cho một cách hiểu vững nhất.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Mình cùng xem câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Ánh mắt người mẹ và đứa bé là nơi giữ chân người xem lâu nhất, và với bạn cũng vậy.",
  "Ông lão chỉ tay ra phía người xem, một chi tiết nhiều người không để ý.",
  "Người phụ nữ cúi nhìn xuống là cầu nối mềm mại của bức tranh, bạn đã thấy.",
  "Hai thiên thần nhỏ nổi tiếng khắp thế giới, và bạn cũng đã dừng lại với hai em.",
  "Bạn nhớ cách tấm rèm và mây được dựng lên, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
