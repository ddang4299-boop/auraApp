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
   ("Thiêng liêng", "Bạn cảm được sự thiêng liêng: người mẹ đứng trên mây, giữa hai vạt rèm vừa mở, ánh sáng tỏa sau lưng.", q("Q1.1_A")),
   ("Như một sân khấu", "Bạn thấy một sân khấu: tấm rèm xanh kéo sang hai bên, gờ ngang phía dưới như mép sàn diễn.", q("Q1.1_B")),
   ("Dễ thương", "Bạn để ý hai thiên thần nhỏ: tì cằm, khoanh tay trên gờ phía dưới, dáng điệu khiến ai cũng muốn mỉm cười.", q("Q1.1_C")),
   ("Nghiêm trang, sâu lắng", "Bạn cảm thấy sự nghiêm trang: cả người mẹ lẫn đứa bé đều không cười, ánh mắt nhìn thẳng và sâu.", q("Q1.1_D")),
   ("Nhẹ nhàng, như bay", "Bạn cảm thấy sự nhẹ nhàng: bàn chân người mẹ chỉ chạm khẽ lên mây, tà áo phồng nhẹ như có gió.", q("Q1.1_E")),
   ("Cân đối, hài hòa", "Bạn thấy sự cân đối: người mẹ ở giữa, hai người quỳ hai bên, hai vạt rèm, hai em bé, từng cặp soi nhau.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa gọi được cảm xúc cũng không sao, mình cùng nhìn chậm từng nhân vật, rồi cảm nhận sẽ tự đến.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Cảm giác thiêng liêng thường đến từ những chi tiết cụ thể. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người mẹ đứng trên mây", "Bạn để ý mây dưới chân: người mẹ đứng trên mây chứ không trên đất, như đến từ một thế giới khác.", b("BRANCH_2A")),
   ("Những gương mặt mờ trong mây", "Bạn để ý nền mây: nhìn kỹ, có hàng chục gương mặt nhỏ mờ ảo ẩn trong ánh sáng phía sau người mẹ.", b("BRANCH_2E"), CL),
   ("Ông lão ngước nhìn lên", "Bạn để ý ông lão: ngước nhìn người mẹ, tay đặt lên ngực, một dáng thành kính rất rõ ràng.", b("BRANCH_2B")),
   ("Người phụ nữ cúi đầu", "Bạn để ý người phụ nữ quỳ: đầu cúi, mắt nhìn xuống, sự khiêm nhường làm cảnh thêm trang nghiêm.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm xem sự thiêng liêng ấy được tạo nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Bức tranh như một sân khấu. Bạn thấy điều gì làm cảm giác ấy rõ nhất?", [
   ("Tấm rèm xanh hai bên", "Bạn để ý tấm rèm: hai vạt xanh kéo sang hai bên, như ai đó vừa mở màn cho cảnh ở giữa.", b("BRANCH_2E"), CL),
   ("Gờ bàn thờ phía dưới", "Bạn để ý gờ ngang phía dưới: hai em bé tì tay lên đó như ngồi ngay mép sân khấu, sát người xem.", b("BRANCH_2D")),
   ("Người mẹ bước ra", "Bạn thấy người mẹ như bước ra từ sau tấm rèm, tiến về phía trước như nhân vật chính vừa xuất hiện.", b("BRANCH_2A")),
   ("Hai nhân vật hai bên", "Bạn thấy hai người hai bên như hai vai phụ: họ quỳ, hướng về người mẹ, nhường chỗ giữa cho bà.", b("BRANCH_2B")),
 ], fb="Mình cùng xem sân khấu ấy được dựng nên thế nào nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Hai thiên thần nhỏ là chi tiết khiến nhiều người mỉm cười. Bạn muốn nhìn kỹ điều gì?", [
   ("Gương mặt hai em", "Bạn muốn nhìn gương mặt hai em: mắt ngước lên, miệng hơi chu, vẻ mơ màng như đang nghĩ ngợi.", b("BRANCH_2D")),
   ("Cách hai em tì tay", "Bạn muốn nhìn cách hai em tì tay: một em tì cằm lên bàn tay, một em khoanh tay đặt cằm lên trên.", b("BRANCH_2D")),
   ("Hai em đang nhìn gì", "Bạn muốn biết hai em nhìn gì: cả hai cùng ngước lên phía trên, về phía cảnh đang diễn ra trên mây.", b("BRANCH_2A")),
   ("Đứa bé trong tay người mẹ", "Bạn để ý em bé trong tay người mẹ: cũng là một đứa trẻ, nhưng ánh mắt nghiêm hơn hẳn hai em phía dưới.", b("BRANCH_2A")),
 ], fb="Mình cùng nhìn những em bé trong tranh nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Vẻ nghiêm trang thường hiện ra ở gương mặt. Bạn thấy nó rõ nhất ở ai?", [
   ("Người mẹ", "Bạn thấy sự nghiêm trang ở người mẹ: gương mặt không cười, ánh mắt nhìn thẳng ra phía người xem.", b("BRANCH_2A")),
   ("Đứa bé", "Bạn thấy sự nghiêm trang ở đứa bé: đôi mắt mở to, chân mày hơi nhíu, rất lạ so với tuổi.", b("BRANCH_2A")),
   ("Ông lão", "Bạn thấy sự nghiêm trang ở ông lão: mặt ngước lên, râu bạc, ánh mắt chăm chú không rời người mẹ.", b("BRANCH_2B")),
   ("Người phụ nữ quỳ", "Bạn thấy sự nghiêm trang ở người phụ nữ quỳ: mắt cụp xuống, gương mặt yên lặng như đang trầm tư.", b("BRANCH_2C")),
 ], fb="Mình cùng nhìn kỹ những gương mặt ấy nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác nhẹ nhàng, như bay thường đến từ đâu, theo bạn?", [
   ("Bước chân trên mây", "Bạn để ý bước chân: bàn chân người mẹ chỉ chạm khẽ lên mây, như không có sức nặng nào.", b("BRANCH_2A")),
   ("Tà áo bay", "Bạn để ý tà áo: tấm khăn và vạt áo choàng phồng lên phía sau như có một làn gió nhẹ thổi qua.", b("BRANCH_2A")),
   ("Nền mây sáng", "Bạn để ý nền mây sáng: một màu trắng ngà bao quanh mọi người, làm cả cảnh như lơ lửng.", b("BRANCH_2E"), CL),
   ("Mọi người đều trên mây", "Bạn để ý cả hai người hai bên cũng quỳ trên mây: không ai trong cảnh chạm xuống mặt đất.", b("BRANCH_2C")),
 ], fb="Mình cùng lần theo cảm giác nhẹ bẫng ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự cân đối thường đến từ cách sắp xếp. Bạn thấy điều gì làm bức tranh cân đối nhất?", [
   ("Hai người hai bên", "Bạn thấy hai người hai bên cân nhau: ông lão bên trái nhìn lên, người phụ nữ bên phải nhìn xuống.", b("BRANCH_2E")),
   ("Tấm rèm hai bên", "Bạn thấy hai vạt rèm cân nhau: hai mảng xanh lục ở hai mép trên như hai cánh cửa mở đều.", b("BRANCH_2E")),
   ("Hai thiên thần phía dưới", "Bạn thấy hai em bé phía dưới cân nhau: một em bên trái, một em bên phải, cùng tì tay nhìn lên.", b("BRANCH_2D")),
   ("Người mẹ ở chính giữa", "Bạn thấy người mẹ là trục: mọi thứ khác xếp đều hai bên bà như quanh một đường thẳng đứng.", b("BRANCH_2A")),
 ], fb="Mình cùng xem sự cân đối ấy được dựng thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người mẹ và đứa bé", "Bạn chọn người mẹ và đứa bé: mình cùng nhìn gần hai ánh mắt, vòng tay và bước chân trên mây nhé.", b("BRANCH_2A")),
   ("Người bên trái", "Bạn chọn người bên trái: mình cùng nhìn gần ông lão áo vàng, ánh mắt ngước lên và bàn tay chỉ ra nhé.", b("BRANCH_2B")),
   ("Người bên phải", "Bạn chọn người bên phải: mình cùng nhìn gần người phụ nữ quỳ, dáng nghiêng và ánh mắt cúi xuống nhé.", b("BRANCH_2C")),
   ("Hai em bé phía dưới", "Bạn chọn hai em bé phía dưới: mình cùng nhìn gần dáng tì tay và gương mặt mơ màng của hai em nhé.", b("BRANCH_2D")),
   ("Rèm, mây và ánh sáng", "Bạn chọn lùi lại: mình cùng nhìn tấm rèm, nền mây và ánh sáng bao quanh cả cảnh nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người mẹ bế con ở giữa nhé. Điều gì ở họ giữ mắt bạn lại đầu tiên?", [
   ("Hai ánh mắt nhìn thẳng", "Bạn để ý hai ánh mắt: cả mẹ và con đều nhìn thẳng ra ngoài tranh, về đúng chỗ người xem đứng.", q("Q2A.2_A")),
   ("Bước chân trên mây", "Bạn để ý bước chân: bàn chân người mẹ chạm nhẹ lên mây, thân người hơi đổ về phía trước.", q("Q2A.2_B")),
   ("Cách bà bế con", "Bạn để ý vòng tay: hai tay người mẹ ôm vòng đứa bé, tấm khăn quấn quanh như một cái nôi.", q("Q2A.2_C")),
   ("Tà áo bay", "Bạn để ý tà áo: áo choàng xanh và tấm khăn vàng nhạt phồng lên phía sau như có gió thổi.", q("Q2A.2_B")),
 ], fb="Người mẹ và đứa bé là trung tâm của cả bức tranh."),
 "Q2A.2_A": Q("Mình đã phóng to hai gương mặt người mẹ và đứa bé trên màn hình rồi đó. Bạn thử nhìn thật lâu vào hai ánh mắt ấy. Họ đang cảm thấy gì?", [
   ("Nghiêm trang", "Bạn đọc thấy sự nghiêm trang: cả hai đều không cười, ánh mắt như đang nghĩ về một điều lớn lao.", None),
   ("Lo lắng", "Bạn đọc thấy nỗi lo: đôi mắt mở to và chân mày hơi nhíu của đứa bé gợi một chút bất an.", None),
   ("Bình thản", "Bạn đọc thấy sự bình thản: hai gương mặt không xao động, như đã yên lòng với điều sắp tới.", None),
   ("Buồn", "Bạn đọc thấy nỗi buồn: đôi mắt người mẹ hơi trĩu xuống, gương mặt đứa bé không một nụ cười.", None),
 ], fb="Hai ánh mắt nghiêm trang là điều khiến bức tranh khác những bức Đức Mẹ vui vẻ khác.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Một đứa bé mà có ánh mắt nghiêm trang như người lớn. Bạn cảm thấy thế nào về điều đó?", [
   ("Lạ lùng", "Bạn thấy sự lạ lùng: một em bé mà ánh mắt không hồn nhiên, nhìn ra như một người đã lớn.", None),
   ("Xúc động", "Bạn thấy xúc động: ánh mắt ấy như của một đứa trẻ đã biết trước những gì đang chờ mình.", None),
   ("Hơi đáng sợ", "Bạn thấy hơi bối rối: một ánh nhìn quá già dặn trên gương mặt trẻ thơ khiến mình khó rời mắt.", None),
 ], fb="Ánh mắt của đứa bé là một trong những điều được bàn nhiều nhất về bức tranh.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho ánh mắt người mẹ một từ, bạn chọn từ nào?", [
   ("Thấu hiểu", "Bạn chọn \"thấu hiểu\": ánh mắt người mẹ như đã hiểu một điều rất sâu mà chưa nói ra.", None),
   ("Kiên định", "Bạn chọn \"kiên định\": ánh mắt không lảng tránh, như bà đã chấp nhận và sẵn sàng bước tới.", None),
   ("Dịu dàng", "Bạn chọn \"dịu dàng\": dù không cười, đôi mắt và vòng tay ôm con vẫn mềm mại.", None),
   ("Xa xăm", "Bạn chọn \"xa xăm\": ánh mắt như nhìn xuyên qua người xem, tới một nơi rất xa phía sau.", None),
 ], fb="Đặt tên cho một ánh mắt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Mình đã phóng to bàn chân người mẹ trên mây trên màn hình rồi đó, ngay dưới vạt áo phồng lên. Bà đang đứng yên hay đang bước?", [
   ("Đang bước về phía trước", "Bạn thấy bà đang bước: một bàn chân như vừa nhấc lên, tà áo bay ngược về phía sau.", None),
   ("Đứng yên", "Bạn thấy bà đứng yên: hai chân vững trên mây, thân người thẳng, không vội vàng.", None),
   ("Như đang bay xuống", "Bạn thấy bà như đang hạ xuống: mây cuộn dưới chân, áo phồng lên như vừa từ trên cao xuống.", None),
 ], fb="Chuyển động của người mẹ là một trong những sáng tạo của bức tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu người mẹ đang bước về phía trước, bà đang bước tới đâu?", [
   ("Tới chỗ người xem", "Bạn thấy bà bước về phía người xem: như sắp bước qua gờ ngang, ra khỏi khung tranh.", b("BRANCH_3B")),
   ("Tới mặt đất", "Bạn thấy bà bước xuống mặt đất: từ mây trời phía trên, về với nơi con người đang đứng.", b("BRANCH_3C")),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở: bạn thử nhìn lại hướng bàn chân và tà áo, mình cùng nghĩ thêm nhé.", b("BRANCH_3B")),
 ], fb="Hướng bước chân của nhân vật có thể kể một câu chuyện lớn."),
 "Q2A.2_C": Q("Bạn thử nhìn cách người mẹ bế con: hai tay ôm vòng, đứa bé ngồi trên cánh tay. Bạn thấy cử chỉ ấy thế nào?", [
   ("Che chở", "Bạn thấy sự che chở: hai cánh tay ôm vòng đứa bé, tấm khăn phủ quanh như một lớp bảo vệ.", None),
   ("Như đang trao con đi", "Bạn thấy một sự trao đi: đứa bé được bế hơi đưa ra phía trước, như bà đang giới thiệu con với thế giới.", None),
   ("Tự nhiên như mọi người mẹ", "Bạn thấy một cách bế con rất đời thường: đứa bé ngồi trên cánh tay, má tựa vào mẹ, ai cũng nhận ra.", None),
 ], fb="Cách bế con nói lên mối quan hệ giữa mẹ và con.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Một người mẹ rất đời thường, nhưng lại đứng trên mây. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Vừa gần vừa xa", "Bạn thấy vừa gần vừa xa: một vòng tay mẹ ai cũng hiểu, nhưng đặt trên mây, nơi không ai với tới.", None),
   ("Thiêng liêng mà con người", "Bạn thấy thiêng liêng mà rất con người: bà đứng trên mây nhưng vẫn ôm con như mọi người mẹ khác.", None),
   ("Mình chưa nghĩ tới", "Câu hỏi này không dễ, bạn cứ giữ nó lại: có thể nhìn tiếp những người xung quanh sẽ giúp bạn trả lời.", None),
 ], fb="Sự kết hợp giữa đời thường và thiêng liêng là nét đặc biệt của tranh Raphael.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bức tranh có ý nghĩa gì", "C10")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ông lão mặc áo choàng vàng ở bên trái nhé. Điều gì ở ông thu hút bạn đầu tiên?", [
   ("Ánh mắt ngước lên", "Bạn để ý ánh mắt ngước lên: ông nhìn người mẹ từ bên dưới, chăm chú, như không muốn rời mắt.", q("Q2B.2_A")),
   ("Bàn tay chỉ ra ngoài", "Bạn để ý bàn tay chỉ ra: một tay ông vươn ra ngoài tranh, về phía nơi người xem đang đứng.", q("Q2B.2_B")),
   ("Áo choàng vàng lộng lẫy", "Bạn để ý tấm áo vàng: vải dày thêu hoa văn, bắt ánh sáng lấp lánh, rất sang trọng.", q("Q2B.2_C")),
   ("Chiếc mũ dưới chân", "Bạn để ý chiếc mũ cao: đặt trên gờ ở góc dưới bên trái, tách khỏi người đội nó.", q("Q2B.2_C")),
 ], fb="Ông lão bên trái là một trong hai vị thánh được yêu cầu phải có trong tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn gương mặt ông lão ngước lên người mẹ. Ánh mắt ấy cho bạn cảm giác gì?", [
   ("Thành kính", "Bạn đọc thấy sự thành kính: ông ngước nhìn như đang chiêm ngưỡng một điều thiêng liêng.", None),
   ("Cầu xin", "Bạn đọc thấy sự cầu xin: miệng hơi hé, mắt ngước lên, như đang xin điều gì cho ai đó.", None),
   ("Ngưỡng mộ", "Bạn đọc thấy sự ngưỡng mộ: ánh mắt ông như đang nhìn điều đẹp đẽ nhất mình từng thấy.", None),
 ], fb="Ánh mắt của ông lão dẫn mắt người xem về người mẹ.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi ông lão là ai", "C2")),
 "Q2B.3_A": Q("Ông lão nhìn lên người mẹ, còn người mẹ nhìn ra người xem. Bạn thấy các ánh mắt ấy nối với nhau thế nào?", [
   ("Như một chuỗi", "Bạn thấy một chuỗi: ông nhìn lên người mẹ, người mẹ nhìn ra người xem, ánh mắt nối tiếp nhau.", None),
   ("Như một tam giác", "Bạn thấy một tam giác: ông lão, người phụ nữ và người mẹ, ba gương mặt tạo thành ba đỉnh.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử dõi theo từng ánh mắt: ông lão nhìn ai, người mẹ nhìn ai nhé.", None),
 ], fb="Các ánh mắt trong tranh là những sợi chỉ vô hình nối các nhân vật.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Mình đã phóng to hai bàn tay ông lão trên màn hình rồi đó: một tay đặt lên ngực, một tay vươn ra phía người xem. Bạn nghĩ ông đang chỉ vào ai?", [
   ("Vào chính người xem", "Bạn thấy ông chỉ vào chính người xem: như đang giới thiệu người đứng trước tranh với người mẹ.", None),
   ("Vào những người cầu nguyện", "Bạn thấy ông chỉ về những người cầu nguyện: những người đứng phía dưới, trước bức tranh.", None),
   ("Vào thế giới bên ngoài", "Bạn thấy ông chỉ ra thế giới bên ngoài: như muốn nói đây là nơi cần được che chở.", None),
 ], fb="Một bàn tay chỉ ra ngoài khung tranh là cách mời người xem vào câu chuyện.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Ông lão một tay đặt lên ngực, một tay chỉ ra ngoài. Bạn thấy hai cử chỉ ấy nói điều gì?", [
   ("Ông đang cầu xin cho người khác", "Bạn đọc thấy một lời cầu xin: tay trên ngực là lòng thành, tay chỉ ra là những người được cầu cho.", None),
   ("Ông đang giới thiệu", "Bạn đọc thấy một lời giới thiệu: ông như người dẫn đường giữa người mẹ và người xem.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: hai bàn tay ấy có thể đọc theo nhiều cách, mình cứ giữ câu hỏi lại.", None),
 ], fb="Hai bàn tay cùng một lúc có thể kể một câu chuyện trọn vẹn.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Ông lão mặc áo choàng vàng lộng lẫy, và một chiếc mũ cao đặt dưới chân, trên gờ. Bạn nghĩ ông là người thế nào?", [
   ("Một người có địa vị rất cao", "Bạn thấy một người có địa vị rất cao: áo vàng thêu lộng lẫy và chiếc mũ cao gợi một người đứng đầu.", None),
   ("Một người khiêm nhường", "Bạn thấy sự khiêm nhường: chiếc mũ được bỏ xuống, đặt trên gờ, như để tỏ lòng kính trọng.", None),
   ("Cả hai", "Bạn thấy cả hai: áo lộng lẫy mà mũ bỏ xuống, một người quyền cao vẫn cúi mình trước người mẹ.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: bạn thử nhìn chiếc mũ cao đặt dưới chân ông, ở góc dưới bên trái nhé.", None),
 ], fb="Bỏ mũ xuống trước người mẹ là một cử chỉ rất ý nghĩa.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Mình đã phóng to chiếc mũ cao đặt trên gờ ở góc dưới bên trái trên màn hình rồi đó, ngay cạnh chỗ hai thiên thần nhỏ. Bạn thấy vị trí ấy có ý nghĩa gì?", [
   ("Nối ông với mặt đất", "Bạn thấy chiếc mũ nối ông với mặt đất: mũ nằm dưới, ông quỳ trên mây, như đã rời xa quyền lực.", None),
   ("Chỉ để cân bố cục", "Bạn nhìn bằng bố cục: một vật nhỏ ở góc dưới bên trái cân lại với thiên thần nhỏ bên phải.", None),
   ("Mình chưa để ý chiếc mũ", "Chưa để ý cũng dễ hiểu: bạn thử nhìn góc dưới bên trái, trên gờ ngang, có một chiếc mũ cao màu vàng.", None),
 ], fb="Những đồ vật nhỏ ở rìa tranh thường giấu những ý nghĩa lớn.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người phụ nữ quỳ ở bên phải nhé. Điều gì ở cô thu hút bạn đầu tiên?", [
   ("Ánh mắt cúi xuống", "Bạn để ý ánh mắt cúi xuống: cô nhìn về phía dưới, hướng về hai thiên thần nhỏ và gờ ngang.", q("Q2C.2_A")),
   ("Dáng quỳ mềm mại", "Bạn để ý dáng quỳ: thân người xoay nhẹ, một tay đặt lên ngực, đầu nghiêng mềm mại.", q("Q2C.2_B")),
   ("Tay áo vàng sáng", "Bạn để ý tay áo: những mảng vàng, xanh lam sáng lên nổi bật bên cạnh vạt áo xanh lục.", q("Q2C.2_C")),
   ("Mái tóc vấn cao", "Bạn để ý mái tóc: được vấn gọn và cao, để lộ chiếc cổ thanh và gương mặt nghiêng.", q("Q2C.2_B")),
 ], fb="Người phụ nữ quỳ là vị thánh thứ hai được yêu cầu trong tranh."),
 "Q2C.2_A": Q("Ông lão nhìn lên, còn người phụ nữ nhìn xuống. Bạn thấy hai hướng nhìn ấy nói gì?", [
   ("Một người hướng về trời, một người hướng về đất", "Bạn thấy trời và đất: một người hướng lên người mẹ, một người hướng xuống nơi con người đứng.", None),
   ("Một người cầu xin, một người khiêm nhường", "Bạn thấy hai thái độ: ông lão ngước lên như cầu xin, người phụ nữ cúi xuống khiêm nhường.", None),
   ("Chỉ để cân bố cục", "Bạn nhìn bằng bố cục: một ánh mắt đi lên, một ánh mắt đi xuống, hai bên cân nhau.", None),
 ], fb="Hai hướng nhìn ngược nhau tạo một vòng tròn cho ánh mắt người xem.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người phụ nữ cúi nhìn về phía hai thiên thần nhỏ, hay về phía người xem phía dưới. Bạn nghĩ cô nhìn ai?", [
   ("Hai thiên thần nhỏ", "Bạn thấy cô nhìn hai thiên thần nhỏ: ánh mắt cúi xuống đúng hướng hai em đang tì tay phía dưới.", None),
   ("Những người đứng dưới bàn thờ", "Bạn thấy cô nhìn xuống những người cầu nguyện: những người đứng dưới bức tranh, ngoài khung.", None),
   ("Không ai cả, cô đang trầm tư", "Bạn thấy cô đang trầm tư: mắt cụp xuống nhưng không dừng ở ai, như chìm trong suy nghĩ.", None),
 ], fb="Hướng nhìn của người phụ nữ mở ra một lối đi xuống dưới.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người phụ nữ là ai", "C2")),
 "Q2C.2_B": Q("Bạn thử nhìn dáng quỳ của người phụ nữ: thân xoay nhẹ, tay đặt lên ngực, đầu nghiêng. Dáng ấy gợi cho bạn điều gì?", [
   ("Duyên dáng", "Bạn thấy sự duyên dáng: thân người xoay nhẹ, đầu nghiêng, như một dáng múa chậm.", None),
   ("Khiêm nhường", "Bạn thấy sự khiêm nhường: quỳ xuống, cúi đầu, tay đặt lên ngực, nhường ánh sáng cho người mẹ.", None),
   ("Dịu dàng", "Bạn thấy sự dịu dàng: gương mặt mềm, ánh mắt hiền, đối lập với vẻ nghiêm của người mẹ.", None),
 ], fb="Dáng người của người phụ nữ cân lại với dáng cứng cỏi của ông lão.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nếu so ông lão và người phụ nữ, bạn thấy họ khác nhau thế nào?", [
   ("Già và trẻ", "Bạn thấy già và trẻ: một ông lão râu bạc, da nhăn bên trái, một người phụ nữ trẻ, da mịn bên phải.", None),
   ("Mạnh mẽ và dịu dàng", "Bạn thấy mạnh mẽ và dịu dàng: một bàn tay chỉ ra dứt khoát, một cái đầu nghiêng mềm mại.", None),
   ("Trời và đất", "Bạn thấy trời và đất: một người nhìn lên, một người nhìn xuống, như hai đầu của một chiếc cầu.", None),
 ], fb="Hai vị thánh như hai nửa bổ sung cho nhau.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Mình đã phóng to tay áo người phụ nữ trên màn hình rồi đó: tay áo vàng sáng, phần phồng xanh lam, cạnh vạt áo xanh lục. Bạn thấy màu sắc ấy làm gì cho bức tranh?", [
   ("Cân với áo vàng của ông lão", "Bạn thấy hai mảng vàng cân nhau: áo của ông lão bên trái và tay áo của cô bên phải.", None),
   ("Làm cô nổi bật", "Bạn thấy màu sắc làm cô nổi bật: một mảng sáng ấm ở bên phải giữ mắt người xem lại.", None),
   ("Làm bức tranh ấm áp", "Bạn thấy hơi ấm: màu vàng làm nền mây trắng xám và tấm rèm xanh bớt lạnh đi.", None),
 ], fb="Màu sắc lặp lại hai bên là cách giữ cân bằng cho bố cục.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về màu vẽ", "C3")),
 "Q2C.3_C": Q("Mình đã phóng to gương mặt người phụ nữ quỳ trên màn hình rồi đó: mái tóc vấn cao, mắt cụp xuống, phía trên đầu có một vòng sáng rất mảnh. Bạn để ý điều gì nhất?", [
   ("Vòng sáng mảnh trên đầu", "Bạn để ý vòng sáng mờ như một sợi chỉ trên đầu cô, dấu hiệu cô không phải người thường.", None),
   ("Mái tóc vấn cầu kỳ", "Bạn để ý mái tóc được vấn thành nhiều lớp quanh đầu, gọn gàng và chăm chút.", None),
   ("Đôi mắt cụp xuống", "Bạn để ý mí mắt khép hờ, ánh nhìn đi xuống, gương mặt yên lặng như đang nghĩ ngợi.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn từ đỉnh đầu xuống tới khóe miệng của cô một lượt nhé.", None),
 ], fb="Nhìn gần một gương mặt nghiêng giúp mình thấy những điều nhỏ mà từ xa bị chìm đi.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn hai thiên thần nhỏ ở phía dưới, tì tay lên gờ nhé. Điều gì ở hai em thu hút bạn đầu tiên?", [
   ("Em tì cằm lên tay", "Bạn để ý em tì cằm: bàn tay chống dưới cằm, một ngón tay chạm môi, mắt ngước lên.", q("Q2D.2_A")),
   ("Em khoanh tay", "Bạn để ý em khoanh tay: hai cánh tay xếp trên gờ, cằm đặt lên, mắt cũng nhìn lên phía trên.", q("Q2D.2_A")),
   ("Đôi cánh nhỏ", "Bạn để ý đôi cánh: những đôi cánh nhỏ màu sẫm sau lưng, nhỏ tới mức khó tin là bay được.", q("Q2D.2_B")),
   ("Vẻ mặt mơ màng", "Bạn để ý vẻ mặt: hai gương mặt như đang chán, hay đang mơ màng nghĩ về điều gì đó.", q("Q2D.2_C")),
 ], fb="Hai thiên thần nhỏ đã trở nên nổi tiếng gần như ngang với cả bức tranh."),
 "Q2D.2_A": Q("Bạn thử nhìn dáng tì tay của hai em. Hai em trông như đang làm gì?", [
   ("Đang chờ đợi", "Bạn thấy hai em đang chờ: như những đứa trẻ tì tay lên bậu cửa, đợi một điều sắp xảy ra.", None),
   ("Đang mơ mộng", "Bạn thấy hai em đang mơ mộng: ánh mắt ngước lên mà không dừng ở đâu, như đang nghĩ xa xôi.", None),
   ("Đang chán", "Bạn thấy hai em đang chán: dáng tì cằm ấy rất giống trẻ con phải ngồi chờ người lớn quá lâu.", None),
   ("Đang ngắm nhìn", "Bạn thấy hai em đang ngắm: cả hai ngước lên về phía người mẹ và cảnh phía trên.", None),
 ], fb="Dáng tì tay của hai em là một trong những hình ảnh được chép lại nhiều nhất.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về hai thiên thần nhỏ", "C4")),
 "Q2D.3_A": Q("Hai em bé rất đời thường đặt dưới một cảnh rất thiêng liêng. Bạn thấy sự kết hợp ấy thế nào?", [
   ("Làm bức tranh gần gũi", "Bạn thấy hai em kéo cảnh thiêng liêng về gần: đứng sát mép tranh, hai em là những người gần mình nhất.", None),
   ("Làm bức tranh vui hơn", "Bạn thấy hai em làm bức tranh vui hơn: một chút tinh nghịch ngay dưới những gương mặt nghiêm trang.", None),
   ("Hơi lạc lõng", "Với bạn, hai em hơi lạc lõng: dáng điệu đời thường như tách khỏi không khí trang nghiêm phía trên.", None),
 ], fb="Một chi tiết đời thường có thể làm cảnh thiêng liêng trở nên ấm áp.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu phải đặt cho hai em một tên gọi chung, bạn chọn tên gì?", [
   ("Hai người chờ đợi", "Bạn chọn \"hai người chờ đợi\": hợp với dáng tì tay trên gờ, ngước lên như chờ điều gì đó.", None),
   ("Hai kẻ mơ mộng", "Bạn chọn \"hai kẻ mơ mộng\": hợp với ánh mắt xa xăm, chẳng dừng ở đâu cụ thể.", None),
   ("Hai khán giả nhỏ", "Bạn chọn \"hai khán giả nhỏ\": như đang ngồi hàng ghế đầu, ngước xem vở kịch trên mây.", None),
   ("Hai người bạn", "Bạn chọn \"hai người bạn\": hai em ngồi sát nhau, cùng một dáng tì tay, như đôi bạn thân.", None),
 ], fb="Đặt tên cho nhân vật là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Hai em có những đôi cánh rất nhỏ, gần như không thể bay. Bạn thấy điều đó gợi gì?", [
   ("Hai em không phải người thường", "Bạn thấy đôi cánh là dấu hiệu: dù dáng điệu rất trẻ con, hai em vẫn thuộc về thế giới trên mây.", None),
   ("Đáng yêu", "Bạn thấy đáng yêu: đôi cánh nhỏ xíu trên tấm lưng bụ bẫm làm hai em thêm dễ thương.", None),
   ("Mình chưa để ý đôi cánh", "Chưa để ý cũng dễ hiểu: bạn thử nhìn sau lưng hai em, có những đôi cánh nhỏ màu sẫm.", None),
 ], fb="Đôi cánh nhỏ là dấu hiệu nhỏ mà quan trọng về thân phận nhân vật.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ngày nay hai em xuất hiện trên rất nhiều bưu thiếp, áp phích, đồ lưu niệm, tách khỏi bức tranh. Bạn nghĩ vì sao?", [
   ("Vì hai em rất dễ thương", "Bạn nghĩ vì sự dễ thương: hai gương mặt tròn, dáng tì cằm, ai nhìn cũng thích, không cần biết câu chuyện.", None),
   ("Vì dáng tì cằm rất quen", "Bạn nghĩ vì dáng tì cằm quen thuộc: ai cũng từng có lúc ngồi chống cằm nhìn lên như vậy.", None),
   ("Mình không biết điều đó", "Giờ thì bạn đã biết: có lẽ lần sau bạn sẽ nhận ra hai em trên một tấm thiệp hay một chiếc cốc.", None),
 ], fb="Một chi tiết có thể sống cuộc đời riêng, xa khỏi bức tranh gốc.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Bạn thử nhìn kỹ gương mặt hai em: mắt nhìn lên, miệng hơi chu. Hai em đang nghĩ gì, theo bạn?", [
   ("Không hiểu chuyện gì đang xảy ra", "Bạn thấy hai em như không hiểu chuyện: những đứa trẻ thấy người lớn làm điều gì đó rất trang trọng.", None),
   ("Đang ngắm nhìn điều đẹp đẽ", "Bạn thấy hai em đang ngắm: ánh mắt ngước lên phía người mẹ như đang ngưỡng mộ điều đẹp đẽ.", None),
   ("Đang nghĩ chuyện riêng", "Bạn thấy hai em đang nghĩ chuyện riêng: chẳng để ý cảnh phía trên, như hai đứa trẻ ngồi mơ màng.", None),
 ], fb="Đoán suy nghĩ của nhân vật là cách mình bước vào câu chuyện.", d=q("Q2D.3_C"),
    **cond("Người dùng muốn biết vì sao hai em nổi tiếng", b("BRANCH_3D"))),
 "Q2D.3_C": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hết phần trên, chỉ để lại dải dưới cùng trên màn hình, với gờ ngang, chiếc mũ và hai em bé. Khi chỉ còn dải ấy, bạn thấy cảnh này ở đâu?", [
   ("Ở mặt đất, rất đời thường", "Bạn thấy hai em tì tay lên gờ như hai đứa trẻ bên bậu cửa sổ, chẳng có gì thiêng liêng.", None),
   ("Vẫn ở trên mây", "Bạn để ý mây vẫn cuộn phía sau và đôi cánh nhỏ sau lưng, cảnh vẫn thuộc về trời.", None),
   ("Như một bức tranh riêng", "Bạn thấy dải ấy đứng được một mình, như một bức tranh nhỏ hoàn chỉnh.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn gờ ngang rồi nhìn đám mây ngay sau hai em, so cảm giác nhé.", None),
 ], fb="Tách riêng dải dưới cùng giúp mình thấy nó nối người xem với cảnh phía trên thế nào.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn tấm rèm xanh hai bên nhé. Tấm rèm làm gì cho bức tranh?", [
   ("Như mở màn một vở kịch", "Bạn thấy tấm rèm như mở màn: hai vạt xanh vừa kéo sang hai bên, sân khấu vừa sáng lên.", None),
   ("Như mở ra một thị kiến", "Bạn thấy tấm rèm như vén mở một thị kiến: phía sau nó là điều thiêng liêng vừa hiện ra.", None),
   ("Như một khung cửa", "Bạn thấy tấm rèm như khung cửa: hai vạt rèm và thanh treo phía trên làm khung cho cảnh ở giữa.", None),
 ], fb="Tấm rèm biến bức tranh thành một khoảnh khắc được hé lộ.", d=q("Q2E.2")),
 "Q2E.2": Q("Mình đã phóng to một góc nền mây phía trên bên trái trên màn hình rồi đó. Bạn thử nhìn thật kỹ: bạn có thấy gì ẩn trong mây không?", [
   ("Rất nhiều gương mặt nhỏ", "Bạn nhìn ra những gương mặt nhỏ: hàng chục gương mặt mờ ảo ẩn trong nền mây sau lưng người mẹ.", None),
   ("Chỉ thấy mây", "Bạn mới thấy mây: những gương mặt ấy rất mờ, bạn thử phóng to nền phía sau người mẹ nhé.", None),
   ("Như một đám đông", "Bạn thấy một đám đông: những gương mặt trong mây như đang đứng chen nhau nhìn từ phía sau.", None),
 ], fb="Những gương mặt ẩn trong mây là một bí mật nhỏ của bức tranh.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về những gương mặt trong mây", "C2")),
 "Q2E.5": Q("Mình thử thêm một thí nghiệm: mình đã che ông lão, người phụ nữ và hai em bé, chỉ để lại người mẹ giữa rèm và mây trên màn hình. Khi chỉ còn bà, bạn thấy bà thế nào?", [
   ("Cô đơn hơn", "Bạn thấy không còn ai quỳ hai bên, bà như đứng một mình giữa khoảng mây trống.", None),
   ("Uy nghi hơn", "Bạn thấy bà chiếm trọn khung giữa rèm, dáng đứng cao và thẳng như một bức tượng.", None),
   ("Như bước thẳng tới mình", "Bạn thấy không còn ai xen giữa, ánh mắt và bước chân bà hướng thẳng về người xem.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn ánh mắt bà rồi nhìn xuống bàn chân trên mây, so với lúc trước nhé.", None),
 ], fb="Che các nhân vật phụ đi giúp mình thấy họ đã làm gì cho người mẹ ở giữa.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Nền mây sau người mẹ", "Bạn tìm thấy nền mây: mảng sáng nhất nằm ngay sau lưng người mẹ, như ánh sáng tỏa ra từ đó.", q("Q2E.3_A")),
   ("Gương mặt người mẹ và đứa bé", "Bạn tìm thấy hai gương mặt: người mẹ và đứa bé sáng rõ ở giữa, nổi lên trên nền sáng ấm.", q("Q2E.3_B")),
   ("Áo vàng của ông lão", "Bạn tìm thấy tấm áo vàng: áo của ông lão bắt sáng mạnh, lấp lánh ở mép trái bức tranh.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, ánh sáng ở đây khá mềm: mình thử nhìn các mảng màu áo nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng như phát ra từ phía sau người mẹ. Điều đó làm bà trông thế nào?", [
   ("Như có hào quang", "Bạn thấy hào quang: ánh sáng sau lưng bà như một vầng sáng tự nhiên, không cần vẽ thêm vòng tròn.", None),
   ("Như vừa bước ra từ ánh sáng", "Bạn thấy bà như bước ra từ ánh sáng: phía sau sáng nhất, và bà đi từ đó về phía người xem.", None),
   ("Nổi bật hẳn", "Bạn thấy bà nổi bật hẳn: dáng áo xanh đậm hiện rõ trên nền mây sáng phía sau.", None),
 ], fb="Ánh sáng phía sau là cách tôn vinh nhân vật mà không cần vẽ thêm gì.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Hai gương mặt người mẹ và đứa bé được chiếu sáng dịu dàng. Bạn thấy ánh sáng ấy thế nào?", [
   ("Mềm mại", "Bạn thấy ánh sáng mềm: không có bóng gắt, má và trán của mẹ con mịn như được phủ một lớp sáng.", None),
   ("Ấm áp", "Bạn thấy ánh sáng ấm: một sắc vàng nhạt trên da, như nắng buổi sớm.", None),
   ("Trang nghiêm", "Bạn thấy ánh sáng trang nghiêm: nó làm hai gương mặt rõ hơn, và cũng nghiêm hơn.", None),
 ], fb="Cách chiếu sáng gương mặt quyết định cảm xúc người xem đọc được.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nheo mắt nhìn các mảng màu: xanh lam, vàng, đỏ, xanh lục. Bạn thấy màu nào nổi bật nhất?", [
   ("Xanh lam của áo người mẹ", "Bạn để ý xanh lam: áo choàng người mẹ là mảng màu đậm nhất, nằm ngay giữa bức tranh.", None),
   ("Xanh lục của tấm rèm", "Bạn để ý xanh lục: hai vạt rèm bao quanh phía trên như một khung màu cho cả cảnh.", None),
   ("Vàng của hai vị thánh", "Bạn để ý màu vàng: áo ông lão bên trái và áo người phụ nữ bên phải, hai mảng vàng cân nhau.", None),
 ], fb="Màu xanh lam của áo người mẹ được làm từ một loại khoáng rất quý.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu vẽ", "C3")),
 "Q2E.4": Q("Phía dưới có một gờ ngang, nơi hai thiên thần tì tay và chiếc mũ được đặt. Bạn thấy gờ ấy ngăn cách những gì?", [
   ("Thế giới trong tranh và thế giới người xem", "Bạn thấy gờ ngăn tranh và người xem: như mép sân khấu, bên này là khán giả, bên kia là vở kịch.", None),
   ("Trời và đất", "Bạn thấy gờ ngăn trời và đất: phía trên là mây, phía dưới là nơi con người đứng.", None),
   ("Không ngăn cách gì", "Với bạn, gờ chỉ là chỗ để hai em tì tay: một chi tiết đời thường, không mang ý ngăn cách.", None),
   ("Mình chưa để ý gờ ấy", "Chưa để ý cũng dễ hiểu: bạn thử nhìn đường ngang ngay dưới khuỷu tay hai thiên thần nhỏ nhé.", None),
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
   ("Nghiêm trang", "Bạn thấy sự nghiêm trang: ánh mắt của mẹ và con nhìn thẳng ra làm cả bức tranh lắng lại.", q("Q3A.2_A")),
   ("Thành kính", "Bạn thấy sự thành kính: ông lão ngước lên, người phụ nữ cúi xuống, cả hai đều hướng về người mẹ.", q("Q3A.2_B")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng: vòng tay ôm con, dáng nghiêng của người phụ nữ, hai em bé hồn nhiên.", q("Q3A.2_C")),
   ("Chờ đợi", "Bạn thấy sự chờ đợi: rèm vừa mở, người mẹ vừa bước, ai cũng như đang chờ điều sắp xảy ra.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: nghiêm ở giữa, thành kính hai bên, hồn nhiên phía dưới.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật: bức tranh có cả nghiêm trang lẫn hồn nhiên.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Vì sao một bức tranh mẹ con lại nghiêm trang đến vậy, theo bạn?", [
   ("Vì họ biết điều sắp xảy ra", "Bạn nghĩ họ biết điều sắp xảy ra: ánh mắt của mẹ và con như đã thấy trước một tương lai không dễ.", None),
   ("Vì đây là tranh thờ", "Bạn nghĩ vì đây là tranh thờ: một bức tranh treo trên bàn thờ cần sự trang nghiêm như vậy.", None),
   ("Vì họ đang nhìn người xem", "Bạn nghĩ vì họ nhìn người xem: một ánh nhìn thẳng khiến chính người xem cũng phải lặng lại.", None),
 ], fb="Sự nghiêm trang có thể đến từ câu chuyện hay từ nơi bức tranh được treo.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự thành kính hiện rõ nhất ở đâu?", [
   ("Ở ánh mắt ông lão", "Bạn chọn ánh mắt ông lão: ngước lên, không rời người mẹ, cả gương mặt như đang cầu nguyện.", None),
   ("Ở dáng quỳ của người phụ nữ", "Bạn chọn dáng quỳ của người phụ nữ: đầu cúi, tay đặt lên ngực, sự kính cẩn hiện trong cả thân người.", None),
   ("Ở chiếc mũ đặt xuống", "Bạn chọn chiếc mũ đặt xuống: một vật bỏ lại trên gờ, cử chỉ tôn kính không cần lời.", None),
 ], fb="Sự thành kính có thể đọc qua ánh mắt, dáng người và cả đồ vật.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự dịu dàng hiện ra rõ nhất ở đâu?", [
   ("Ở vòng tay người mẹ", "Bạn chọn vòng tay người mẹ: hai tay ôm con, sự dịu dàng của mọi người mẹ ai cũng nhận ra.", None),
   ("Ở hai thiên thần nhỏ", "Bạn chọn hai thiên thần nhỏ: sự hồn nhiên của hai em làm bức tranh mềm lại ở phía dưới.", None),
   ("Ở người phụ nữ quỳ", "Bạn chọn người phụ nữ quỳ: dáng nghiêng mềm, ánh mắt hiền làm một bên tranh dịu xuống.", None),
 ], fb="Sự dịu dàng làm cân lại vẻ nghiêm trang của bức tranh.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự dịu dàng ấy rõ hơn. Đó là chi tiết nào?", [
   ("Bàn tay người mẹ", "Bạn chọn bàn tay người mẹ: những ngón tay đỡ nhẹ dưới đứa bé, không siết, chỉ ôm.", q("Q3A.4")),
   ("Má đứa bé áp vào mẹ", "Bạn chọn má đứa bé áp vào mẹ: đứa bé tựa vào mẹ rất tự nhiên, như mọi đứa trẻ được bế.", q("Q3A.4")),
   ("Mây mềm bao quanh", "Bạn chọn nền mây mềm: mây như bông bao quanh mọi người, mình cùng nghĩ thêm về không gian ấy nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Nếu mọi người đang chờ đợi, bạn nghĩ họ chờ điều gì?", [
   ("Người mẹ bước tới", "Bạn nghĩ họ chờ người mẹ bước tới: như sắp có ai bước qua gờ ngang, ra khỏi khung tranh.", None),
   ("Một lời cầu nguyện được nghe", "Bạn nghĩ họ chờ một lời cầu nguyện được nghe: ông lão ngước lên như đang đợi câu trả lời.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: bức tranh giữ lại khoảnh khắc trước, còn điều xảy ra sau thì để ngỏ.", None),
 ], fb="Sự chờ đợi làm bức tranh tĩnh trở thành một khoảnh khắc có trước có sau.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trên xuống dưới, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ nghiêm trang tới hồn nhiên", "Bạn thấy từ nghiêm tới hồn nhiên: đi từ ánh mắt người mẹ xuống tới hai em bé tì cằm.", None),
   ("Từ thiêng liêng tới đời thường", "Bạn thấy từ thiêng liêng tới đời thường: đi từ mây trời phía trên xuống gờ ngang phía dưới.", None),
   ("Mình chưa thấy quy luật", "Chưa thấy quy luật cũng không sao, bạn thử đi chậm từ gương mặt người mẹ xuống tới hai em bé nhé.", None),
 ], fb="Đọc cảm xúc theo chiều dọc là đọc bức tranh như một bậc thang.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người mẹ", "Bạn muốn quay lại người mẹ: hai ánh mắt và vòng tay ấy vẫn còn nhiều điều để nhìn thêm.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn giữ nhiều khả năng: bức tranh vốn có cả nghiêm trang lẫn hồn nhiên, không cần chọn một.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng: mình cùng nhìn bức tranh từ một góc khác, có khi sẽ thấy điều mới nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người mẹ bước về phía mình", "Bạn chọn người mẹ bước về phía mình: mình cùng nghĩ về vị trí của người đứng trước tranh nhé.", b("BRANCH_3B")),
   ("Giữa trời và đất", "Bạn chọn giữa trời và đất: mình cùng nghĩ về mây phía trên và gờ ngang phía dưới nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một niềm tin. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một thị kiến thiêng liêng", "Bạn thấy một thị kiến: khoảnh khắc người mẹ hiện ra giữa rèm mở, bước về phía con người.", None),
   ("Tình mẫu tử", "Bạn thấy tình mẫu tử: một vòng tay mẹ ôm con, được đặt lên mây và nâng thành điều thiêng liêng.", None),
   ("Vẻ đẹp lý tưởng", "Bạn thấy một vẻ đẹp lý tưởng: gương mặt, dáng đứng, màu sắc đều như được làm cho hoàn hảo.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao: bức tranh vừa như một khoảnh khắc, vừa như một niềm tin, câu hỏi còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ người khác cũng thấy giống: tình mẹ con trong vòng tay ấy là cảm xúc nhiều người chia sẻ.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác sẽ thấy khác: người có đức tin và người không có sẽ dừng ở những chỗ khác nhau.", None),
   ("Có người chỉ nhớ hai thiên thần nhỏ", "Bạn để ý điều này: nhiều người biết hai thiên thần nhỏ trước cả khi biết bức tranh lớn chứa hai em.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình: nó đã dựa vào những chi tiết bạn tự thấy, như ánh mắt và dáng người.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử hướng khác: mình cùng nhìn lại bức tranh từ một góc chưa đi qua nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Người mẹ như bước ra từ tấm rèm, về phía người xem; ông lão chỉ tay ra phía người xem. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người được đón tiếp", "Bạn thấy mình được đón tiếp: người mẹ bước ra từ rèm như đang đi về phía chính mình.", q("Q3B.2_A")),
   ("Người được giới thiệu", "Bạn thấy mình được giới thiệu: bàn tay ông lão chỉ ra như đang nói với người mẹ về mình.", q("Q3B.2_B")),
   ("Khán giả trước sân khấu", "Bạn thấy mình là khán giả: ngồi dưới gờ ngang, nhìn lên sân khấu vừa mở màn.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một vị trí: người xem đứng ngoài, nhìn bức tranh như nó vốn là.", q("Q3B.2_D")),
 ], fb="Bức tranh này được vẽ để hướng về người đứng trước nó."),
 "Q3B.2_A": Q("Nếu người mẹ đang bước tới gặp bạn, bạn cảm thấy thế nào?", [
   ("Xúc động", "Bạn thấy xúc động: một người mẹ bế con bước tới đón mình, khoảnh khắc ấy thật trang trọng.", None),
   ("Bối rối", "Bạn thấy bối rối: ánh mắt nghiêm trang nhìn thẳng khiến mình không biết phải đáp lại thế nào.", None),
   ("Bình yên", "Bạn thấy bình yên: như được một người mẹ đón về, không cần nói gì thêm.", None),
 ], fb="Cảm giác được đón tiếp là điều bức tranh muốn người xem trải nghiệm.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Bức tranh vốn treo trên bàn thờ nhà thờ. Bạn nghĩ người đứng trước bàn thờ năm xưa cảm thấy thế nào khi được ông lão chỉ tới?", [
   ("Được che chở", "Bạn nghĩ họ thấy được che chở: như có người đang cầu xin giúp mình trước người mẹ.", None),
   ("Được nhìn thấy", "Bạn nghĩ họ thấy được nhìn thấy: bàn tay chỉ ra như nói rằng họ không bị lãng quên.", None),
   ("Được mời gọi", "Bạn nghĩ họ thấy được mời gọi: như được mời bước lại gần hơn điều thiêng liêng.", None),
 ], fb="Nghĩ về người xem năm xưa giúp hiểu bức tranh được vẽ để làm gì.", d=q("Q3B.5"),
    **trig("Người dùng hỏi bức tranh được treo ở đâu", "C1")),
 "Q3B.2_C": Q("Là khán giả trước sân khấu, bạn thấy hai thiên thần nhỏ ở gần mình nhất hay xa nhất?", [
   ("Gần nhất", "Bạn thấy hai em gần mình nhất: tì tay ngay trên gờ, mép sân khấu, chỉ cách người xem một bước.", None),
   ("Xa nhất", "Với bạn, hai em vẫn xa: đôi cánh nhỏ cho thấy hai em thuộc về thế giới trên mây, không phải bên này.", None),
   ("Như những người bạn ngồi cùng", "Bạn thấy hai em như ngồi cùng mình: cũng tì tay, cũng ngước nhìn, như hai khán giả bên cạnh.", None),
 ], fb="Hai thiên thần nhỏ như cầu nối giữa sân khấu và khán giả.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người mẹ có thể nói một câu với người xem. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đây là con tôi", "Bạn nghe câu \"đây là con tôi\": như vòng tay hơi đưa đứa bé ra phía trước, trao cho thế giới.", None),
   ("Đừng sợ", "Bạn nghe câu \"đừng sợ\": một lời trấn an từ ánh mắt vừa nghiêm vừa dịu.", None),
   ("Mình không đoán được", "Một gương mặt như vậy thật khó đoán lời: có lẽ chính sự im lặng ấy đã là một lời nói.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng người mẹ quay mặt đi, chỉ nhìn đứa bé trong tay. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất đi sự kết nối với người xem", "Bạn thấy sự kết nối sẽ mất: không còn ánh nhìn thẳng, người xem chỉ còn là người đứng ngoài.", None),
   ("Ấm áp và riêng tư hơn", "Bạn thấy sẽ ấm áp và riêng tư hơn: một khoảnh khắc mẹ con chỉ dành cho nhau.", None),
   ("Bớt nghiêm trang", "Bạn thấy sẽ bớt nghiêm trang: ánh mắt nhìn xuống con sẽ làm cả không khí mềm lại.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Phía trên là mây và những gương mặt thiên thần, phía dưới là gờ bàn thờ và hai em bé tì tay. Bạn thấy bức tranh đang nối hai thế giới nào?", [
   ("Trời và đất", "Bạn thấy trời và đất: từ mây và những gương mặt thiên thần, xuống tới gờ ngang nơi con người đứng.", q("Q3C.2_A")),
   ("Thiêng liêng và đời thường", "Bạn thấy thiêng liêng và đời thường: từ người mẹ trên mây xuống tới hai em bé tì cằm rất trẻ con.", q("Q3C.2_B")),
   ("Tranh và người xem", "Bạn thấy tranh và người xem: từ thế giới sau tấm rèm, qua gờ ngang, tới chỗ mình đang đứng.", q("Q3C.2_C")),
 ], fb="Bức tranh như một chiếc cầu được dựng theo chiều dọc."),
 "Q3C.2_A": Q("Nhớ lại một khoảnh khắc bạn thấy điều gì đó rất lớn lao chạm tới đời sống hằng ngày của mình, cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn thấy rất giống: những khoảnh khắc như vậy luôn có chút ngỡ ngàng, như ánh mắt người mẹ.", None),
   ("Có, nhưng không trang trọng như vậy", "Bạn thấy ngoài đời giản dị hơn: không có rèm, không có mây, nhưng cảm giác lớn lao vẫn có.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn một chút, như hai em bé ở mép tranh.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Vì sao họa sĩ đặt hai em bé rất đời thường ở ngay dưới một cảnh rất thiêng liêng, theo bạn?", [
   ("Để người xem dễ đến gần", "Bạn nghĩ để người xem dễ đến gần: bắt đầu từ hai em bé, mắt mình dễ bước lên cảnh phía trên.", None),
   ("Để cân lại sự nghiêm trang", "Bạn nghĩ để cân lại sự nghiêm trang: một chút hồn nhiên ở dưới làm bức tranh bớt nặng.", None),
   ("Mình không chắc", "Không chắc cũng hợp lý: Raphael không để lại lời giải thích, và hai em vẫn là một câu hỏi mở.", None),
 ], fb="Đặt đời thường cạnh thiêng liêng là một lựa chọn tinh tế của bố cục.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Gờ ngang phía dưới như mép một khung cửa sổ. Bạn thấy mình đang nhìn vào hay đang được nhìn ra?", [
   ("Mình đang nhìn vào", "Bạn thấy mình đang nhìn vào: qua bậu cửa sổ, vào một thế giới mây trời không thuộc về mình.", None),
   ("Mình đang được nhìn ra", "Bạn thấy mình đang được nhìn ra: chính người mẹ và đứa bé đang nhìn qua khung cửa về phía mình.", None),
   ("Cả hai cùng lúc", "Bạn thấy cả hai: một khung cửa nhìn từ hai phía, mình nhìn vào và họ nhìn ra cùng lúc.", None),
 ], fb="Một khung cửa trong tranh luôn đặt câu hỏi ai đang nhìn ai.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về bức tranh như chiếc cầu giữa hai thế giới. Cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ý nghĩa hơn", "Bạn thấy bức tranh ý nghĩa hơn: khi trời và đất nối vào nhau, mỗi tầng tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy gần gũi hơn", "Bạn thấy nó gần gũi hơn: một cảnh thiêng liêng giờ đã có một lối vào cho mình, qua hai em bé.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững: những gì bạn thấy bằng mắt không cần đổi khi nghĩ thêm.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại hai em bé", "Bạn muốn quay lại hai em bé: mình cùng nhìn lại hai thiên thần nhỏ trên gờ với những gì vừa nghĩ nhé.", b("BRANCH_2D")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Một bức tranh đặt vẽ để tưởng nhớ một người chú đã mất. Biết vậy, bạn nhìn lại ông lão có thấy khác không?", [
   ("Có, ông mang một nỗi nhớ", "Bạn thấy ông lão mang một nỗi nhớ: gương mặt ngước lên giờ như chứa cả lòng tưởng nhớ của người đặt vẽ.", S4),
   ("Mình muốn nhìn lại ông", "Bạn muốn nhìn lại ông: mình cùng quay về ông lão áo vàng với những gì vừa biết nhé.", b("BRANCH_2B")),
   ("Cảm nhận vẫn như trước", "Cảm nhận của bạn vẫn như trước: ánh mắt và bàn tay của ông đã đủ để bạn hiểu ông.", S4),
 ], fb="Biết lý do bức tranh ra đời giúp hiểu những nhân vật trong đó."),
 "Q3D.2_B": Q("Biết tên hai vị thánh rồi, bạn có muốn nhìn lại cách họ đứng hai bên người mẹ không?", [
   ("Có", "Bạn muốn nhìn lại: mình cùng quay về người phụ nữ quỳ với cái tên vừa biết nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Tên gọi giúp mình nhớ, còn dáng người giúp mình hiểu."),
 "Q3D.2_C": Q("Hai em bé nhỏ ở góc tranh lại nổi tiếng hơn nhiều bức tranh khác. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Bạn thấy thú vị: một chi tiết nhỏ ở mép tranh lại có cuộc đời riêng, đi khắp thế giới.", S4),
   ("Hơi tiếc", "Bạn thấy hơi tiếc: nhiều người biết hai em mà chưa từng thấy người mẹ và cả bức tranh phía trên.", S4),
   ("Mình muốn nhìn lại hai em", "Bạn muốn nhìn lại hai em: mình cùng quay về hai thiên thần nhỏ trên gờ nhé.", b("BRANCH_2D")),
 ], fb="Có những chi tiết vượt ra khỏi bức tranh để thành biểu tượng riêng."),
 "Q3D.2_D": Q("Một vị vua trả giá cao nhất thời ấy và dời cả ngai vàng để treo bức tranh. Bạn nghĩ gì về điều đó?", [
   ("Bức tranh hẳn rất đặc biệt", "Bạn thấy bức tranh hẳn rất đặc biệt: chỉ một tác phẩm phi thường mới được đối xử như vậy.", S4),
   ("Hơi quá", "Bạn thấy hơi quá: dời cả ngai vàng vì một bức tranh là điều khó tin ngay cả với thời ấy.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Cách người ta đối xử với một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.2_E": Q("Bức tranh từng được nhiều nhà văn, nhà soạn nhạc, triết gia ca ngợi. Bạn có thấy được điều họ thấy không?", [
   ("Có, mình hiểu vì sao", "Bạn hiểu vì sao: ánh mắt người mẹ và sự hài hòa của bức tranh có sức lay động rất lớn.", None),
   ("Chưa hẳn", "Bạn chưa hẳn thấy điều họ thấy: mỗi người cảm nhận khác nhau, không cần giống người nổi tiếng.", None),
   ("Mình muốn nhìn lâu hơn", "Bạn muốn nhìn lâu hơn: có những bức tranh cần nhiều lần nhìn mới thật sự lên tiếng.", None),
 ], fb="Cảm nhận của bạn quan trọng không kém lời ca ngợi của người khác.", d=S4),
 "Q3D.2_F": Q("Giai thoại thì chưa chắc đúng, nhưng vẫn được kể mãi. Bạn thích giai thoại nào hơn?", [
   ("Người họa sĩ thốt lên 'Tôi cũng là họa sĩ'", "Bạn thích câu \"Tôi cũng là họa sĩ\": một khoảnh khắc ngưỡng mộ giữa hai người cùng nghề.", S4),
   ("Bức tranh treo trên chiến lũy", "Bạn thích chuyện bức tranh trên chiến lũy: một ý tưởng táo bạo về sức mạnh của nghệ thuật.", S4),
   ("Mình thích sự thật hơn", "Bạn thích sự thật hơn: tách giai thoại khỏi tư liệu giúp mình nhìn bức tranh rõ hơn.", S4),
 ], fb="Phân biệt giai thoại và tư liệu là kỹ năng quan trọng khi đọc về nghệ thuật."),
 "Q3D.2_G": Q("Bức tranh đã đi từ Ý sang Đức, sang Nga rồi về lại Đức. Biết hành trình ấy, bạn nhìn bức tranh có khác không?", [
   ("Quý giá hơn", "Bạn thấy nó quý giá hơn: một bức tranh đã đi qua chiến tranh và bao biến cố càng đáng trân trọng.", S4),
   ("Như một nhân chứng lịch sử", "Bạn thấy một nhân chứng: bức tranh mang theo câu chuyện của Ý, Đức, Nga qua mấy thế kỷ.", S4),
   ("Không khác nhiều", "Với bạn, bức tranh vẫn là bức tranh: những gì trên mặt vải không đổi dù nó đã đi bao xa.", S4),
 ], fb="Hành trình của một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác trong tranh để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại: nó đã dựa vào những chi tiết bạn tự tìm thấy trên bức tranh.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra lại: mình cùng xem cách hiểu ấy dựa vào những chi tiết nào trên tranh nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt một thiên thần nhỏ", "Bạn nhìn qua mắt thiên thần nhỏ: người lớn phía trên đang làm một điều gì đó thật trang trọng.", None),
   ("Qua mắt đứa bé trong tay mẹ", "Bạn nhìn qua mắt đứa bé trong tay mẹ: thế giới phía trước là nơi mình sắp bước vào.", None),
   ("Qua mắt ông lão", "Bạn nhìn qua mắt ông lão: người mẹ trên mây là điều đẹp nhất mình từng được thấy.", None),
   ("Qua mắt người phụ nữ quỳ", "Bạn nhìn qua mắt người phụ nữ quỳ: những người phía dưới, ngoài khung tranh, cần được che chở.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy khác hẳn: chỉ cần đổi người kể, cả bức tranh đã mang một câu chuyện khác.", None),
   ("Có, một chút", "Bạn thấy khác một chút: một thay đổi nhỏ cũng cho thấy bạn đã thật sự nhìn lại bức tranh.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác: nó đã có những chi tiết trên tranh làm điểm tựa.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh: ánh mắt, vòng tay, tấm rèm là điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi gặp ánh mắt người mẹ cũng là một nguồn hiểu rất thật.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào thông tin đã đọc: những câu chuyện phía sau giúp bạn nhìn rõ hơn những gì có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả: mắt thấy, lòng cảm và điều đã biết cùng dựng nên một cách hiểu vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có chi tiết khiến mình nghĩ khác: mình cùng thử nhìn lại bức tranh từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua câu hỏi này: chưa có chi tiết nào trên tranh khiến bạn phải đổi ý.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Ánh mắt người mẹ và đứa bé là nơi giữ chân người xem lâu nhất, và với bạn cũng vậy.",
  "Bạn nhớ ông lão: ánh mắt ngước lên và bàn tay chỉ ra phía người xem, nối tranh với người đứng trước nó.",
  "Bạn nhớ người phụ nữ quỳ: ánh mắt cúi xuống về phía hai em bé, mềm mại ở một bên tranh.",
  "Hai thiên thần nhỏ nổi tiếng khắp thế giới, và bạn cũng đã dừng lại với hai em.",
  "Bạn nhớ cách cảnh được dựng: tấm rèm vừa mở, nền mây sáng với những gương mặt ẩn, gờ ngang phía dưới.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
