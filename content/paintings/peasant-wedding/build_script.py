"""Kịch bản Socratic: Đám cưới nông dân (Pieter Bruegel the Elder). Chạy: python content/paintings/peasant-wedding/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Peasant Wedding"
K = "Kunsthistorisches Museum Wien: Bauernhochzeit (GG 1027)"
BRIEF = {
 "title_vi": "Đám cưới nông dân", "artist_vi": "Pieter Bruegel the Elder", "painting_type": "figure",
 "figure_terms": "cô dâu, những người bưng cháo, người thổi kèn túi và cậu bé liếm đĩa",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Cô dâu dưới tấm vải xanh", "short": "Cô dâu",
   "keywords": ["cô dâu", "tấm vải xanh", "vương miện giấy", "chắp tay", "ngồi lặng", "chú rể"]},
  {"id": "BRANCH_2B", "title": "Khay cháo trên cánh cửa", "short": "Khay cháo",
   "keywords": ["khay", "cánh cửa", "đĩa cháo", "bưng", "khiêng", "bàn chân thứ ba"]},
  {"id": "BRANCH_2C", "title": "Người thổi kèn túi", "short": "Kèn túi",
   "keywords": ["kèn túi", "âm nhạc", "người thổi kèn", "nhạc công", "áo đỏ quần trắng"]},
  {"id": "BRANCH_2D", "title": "Cậu bé liếm đĩa", "short": "Cậu bé",
   "keywords": ["cậu bé", "đứa trẻ", "liếm đĩa", "mũ đỏ to", "ngồi bệt", "trẻ con"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "niềm vui ồn ào xen nét lặng lẽ, mộc mạc"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem như một vị khách vừa bước vào nhà kho"},
                 "BRANCH_3C": {"title": "Niềm vui giản dị và cuộc sống vất vả", "focus": "một ngày vui hiếm hoi giữa đời nông dân nhọc nhằn"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": K + "; " + W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "bruegel", "vienna", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Pieter Bruegel the Elder vẽ bức tranh bằng sơn dầu trên gỗ sồi; Wikipedia ghi năm 1567, bảo tàng ghi khoảng năm 1568. Tranh cao 113 cm, rộng 164 cm; mép dưới từng bị cắt rồi được gắn lại một dải khoảng 5 cm. Năm 1594, đại công tước Ernst mua tranh ở Brussels; nay tranh ở Bảo tàng Lịch sử Nghệ thuật (Kunsthistorisches Museum) tại Vienna."},
  {"code": "C2", "topic": "'Bruegel nông dân'", "source": W,
   "keywords": ["bruegel nông dân", "trí thức", "đời sống nông dân", "biểu tượng", "bài học đạo đức"],
   "trigger_condition": "Hỏi Bruegel là người thế nào, vì sao vẽ nông dân",
   "content": "Bruegel thích vẽ nông dân và nhiều mặt đời sống của họ đến mức người ta gọi ông là 'Bruegel nông dân'. Nhưng ông là một trí thức, và nhiều bức tranh của ông vừa có ý nghĩa biểu tượng vừa chứa bài học đạo đức. 'Đám cưới nông dân' là một trong rất nhiều bức tranh thể loại về đời sống nông thôn của ông."},
  {"code": "C3", "topic": "Tiệc trong nhà kho mùa gặt", "source": W,
   "keywords": ["nhà kho", "mùa hè", "bó lúa", "chiếc cào", "phong tục", "mùa gặt"],
   "trigger_condition": "Hỏi tiệc diễn ra ở đâu, hai bó lúa trên tường",
   "content": "Bữa tiệc diễn ra trong một nhà kho vào mùa hè. Hai bó lúa cùng chiếc cào treo trên tường nhắc tới công việc gặt hái và đời nông dân vất vả. Bức tranh được cho là ghi lại khá đúng phong tục đám cưới nông thôn thế kỷ 16."},
  {"code": "C4", "topic": "Cô dâu", "source": W,
   "keywords": ["cô dâu", "tấm vải xanh", "vương miện giấy", "ngồi lặng", "thụ động"],
   "trigger_condition": "Hỏi cô dâu là ai, ở đâu",
   "content": "Cô dâu ngồi trước tấm vải xanh treo trên tường, phía trên đầu treo một vương miện giấy. Cô cũng đội một vương miện, và ngồi thụ động, lặng lẽ giữa cảnh mọi người ăn uống hả hê quanh mình."},
  {"code": "C5", "topic": "Chú rể là ai?", "source": W, "certainty": "contested",
   "keywords": ["chú rể", "người rót bia", "mũ đỏ", "áo sẫm", "cầm thìa", "tranh cãi"],
   "trigger_condition": "Hỏi chú rể là ai, ở đâu",
   "content": "Chú rể không dễ nhận ra, và người ta đã đoán rất nhiều. Hai nhà phê bình Gilbert Highet và Gustav Glück cho là người áo sẫm ở giữa tranh nhìn nghiêng, hoặc chàng trai con nhà khá giả ngồi sát tường bên phải cô dâu, đang ăn bằng thìa. Theo phong tục thời ấy, chú rể có thể không ngồi mà đứng phục vụ: là người rót bia, hoặc người đội mũ đỏ đang chuyển đĩa thức ăn cho khách ở đầu bàn."},
  {"code": "C6", "topic": "Không có chú rể?", "source": W, "certainty": "contested",
   "keywords": ["không có chú rể", "tục ngữ", "nghèo", "tiệc cưới cana", "ẩn dụ"],
   "trigger_condition": "Hỏi chú rể có trong tranh không",
   "content": "Có người cho rằng chú rể không hề có trong tranh. Van der Elst đoán bức tranh minh họa một câu tục ngữ Flanders cổ: 'Nghèo thay kẻ không dự nổi đám cưới của chính mình'. Có người liên hệ với Tiệc cưới Cana trong Kinh Thánh; có người đọc như một ẩn dụ Kitô giáo về Giáo hội sa đọa, cô dâu mà chú rể là Chúa chưa đến nhận."},
  {"code": "C7", "topic": "Kèn túi và món ăn", "source": W,
   "keywords": ["kèn túi", "bánh mì", "cháo", "súp", "cánh cửa", "tháo bản lề"],
   "trigger_condition": "Hỏi khách ăn gì, nhạc gì, cánh cửa làm khay",
   "content": "Người phục vụ khiêng đĩa trên một cánh cửa tháo khỏi bản lề. Món chính là bánh mì, cháo và súp. Hai người thổi kèn túi, loại kèn dân gian người Flanders gọi là 'pijpzak', chơi nhạc cho tiệc."},
  {"code": "C8", "topic": "Bí ẩn 'bàn chân thứ ba'", "source": W,
   "keywords": ["bàn chân thứ ba", "ba chân", "người bưng khay", "majzels", "bản chép"],
   "trigger_condition": "Hỏi người bưng khay có ba chân",
   "content": "Nhiều người thắc mắc vì sao người phục vụ áo đỏ bên phải, đang khiêng khay, dường như có ba bàn chân. Con trai Bruegel, Pieter Brueghel the Younger, cho đó là lỗi hoặc dễ gây rối, nên khi chép lại tranh năm 1620 đã bỏ bàn chân thứ ba. Nhà nghiên cứu Claudine Majzels phân tích góc độ và vị trí các nhân vật, cho rằng đó là chân trái duỗi ra của người áo nâu đang khom người chuyển đĩa lên bàn."},
  {"code": "C9", "topic": "Bức tranh trong văn hóa đại chúng", "source": W,
   "keywords": ["asterix", "nhại lại", "eurovision", "văn hóa đại chúng", "truyện tranh"],
   "trigger_condition": "Hỏi bức tranh có xuất hiện ở đâu ngày nay",
   "content": "Bức tranh từng bị nhại lại trong truyện tranh 'Asterix ở Bỉ', và trên tấm bưu thiếp giới thiệu bài dự thi của Bỉ ở cuộc thi Eurovision năm 1979."},
  {"code": "C10", "topic": "Người giàu, tu sĩ và con chó", "source": W,
   "keywords": ["người giàu", "tu sĩ", "dòng phanxicô", "con chó", "dưới gầm bàn"],
   "trigger_condition": "Hỏi những người ở góc phải là ai",
   "content": "Ở góc phải, một người đàn ông giàu có mặc áo đen, đeo kiếm, đang nói chuyện với một tu sĩ dòng Phanxicô. Một con chó chui ra từ gầm bàn để giành mẩu bánh mì trên ghế. Ở tiền cảnh, một cậu bé còn mặc váy trẻ con ngồi liếm đĩa."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Cô dâu là ai?",
                     "Chú rể ở đâu?", "Người bưng khay có ba chân?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: nhà kho tường đất, bàn dài đầy khách, cô dâu dưới tấm vải xanh, khay cháo trên cánh cửa, người thổi kèn, cậu bé dưới sàn. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Vui vẻ", "Bạn cảm được không khí vui vẻ.", q("Q1.1_A")),
   ("Ồn ào", "Bạn thấy bữa tiệc ồn ào, náo nhiệt.", q("Q1.1_B")),
   ("Mộc mạc", "Bạn thấy sự mộc mạc, giản dị.", q("Q1.1_C")),
   ("Đói", "Bạn thấy mọi người như đói, ăn vội.", q("Q1.1_D")),
   ("Ấm cúng", "Bạn thấy sự ấm cúng.", q("Q1.1_E")),
   ("Hài hước", "Bạn thấy có nhiều chi tiết buồn cười.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Niềm vui ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Tiếng kèn túi", "Bạn thấy nó ở tiếng kèn túi.", b("BRANCH_2C")),
   ("Khay cháo đầy", "Bạn thấy nó ở khay cháo đầy ắp.", b("BRANCH_2B")),
   ("Cô dâu má hồng", "Bạn thấy nó ở cô dâu má hồng.", b("BRANCH_2A")),
   ("Bàn dài chật khách", "Bạn thấy nó ở bàn dài chật kín khách.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem niềm vui ấy đến từ đâu nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự ồn ào ấy đến từ đâu, theo bạn?", [
   ("Người thổi kèn", "Bạn thấy nó từ những người thổi kèn.", b("BRANCH_2C")),
   ("Người khiêng khay", "Bạn thấy nó từ những người khiêng khay chen qua.", b("BRANCH_2B")),
   ("Đám đông ở cửa", "Bạn thấy nó từ đám đông chen ở cửa bên trái.", b("BRANCH_2E"), CL),
   ("Mọi người nói chuyện", "Bạn thấy nó từ những người nói chuyện quanh bàn.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lắng nghe bữa tiệc ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự mộc mạc ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Cánh cửa làm khay", "Bạn thấy nó ở cánh cửa tháo ra làm khay.", b("BRANCH_2B")),
   ("Tường đất và bó lúa", "Bạn thấy nó ở tường đất và bó lúa treo.", b("BRANCH_2E"), CL),
   ("Vương miện giấy", "Bạn thấy nó ở chiếc vương miện bằng giấy.", b("BRANCH_2A")),
   ("Đĩa cháo đơn sơ", "Bạn thấy nó ở những đĩa cháo đơn sơ.", b("BRANCH_2B")),
 ], fb="Mình cùng nhìn gần những thứ giản dị ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cảm giác đói ấy hiện ra ở đâu, theo bạn?", [
   ("Cậu bé liếm đĩa", "Bạn thấy nó ở cậu bé liếm đĩa.", b("BRANCH_2D")),
   ("Người húp cháo", "Bạn thấy nó ở những người húp cháo.", b("BRANCH_2E"), CL),
   ("Ánh mắt người thổi kèn", "Bạn thấy nó ở ánh mắt người thổi kèn nhìn đĩa cháo.", b("BRANCH_2C")),
   ("Khay cháo đi qua", "Bạn thấy nó ở khay cháo được chờ đợi.", b("BRANCH_2B")),
 ], fb="Mình cùng xem cái đói ấy hiện trên tranh thế nào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự ấm cúng ấy đến từ đâu, theo bạn?", [
   ("Màu vàng tường đất", "Bạn thấy nó từ màu vàng ấm của tường đất.", b("BRANCH_2E"), CL),
   ("Cô dâu giữa mọi người", "Bạn thấy nó từ cô dâu ngồi giữa họ hàng.", b("BRANCH_2A")),
   ("Mọi người ngồi sát nhau", "Bạn thấy nó từ mọi người ngồi sát nhau.", b("BRANCH_2E"), CL),
   ("Cậu bé dưới sàn", "Bạn thấy nó từ cậu bé ngồi thoải mái dưới sàn.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm nơi sự ấm cúng ấy tỏa ra nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Chi tiết buồn cười nào bạn để ý trước?", [
   ("Cậu bé mũ to", "Bạn để ý cậu bé đội mũ to quá cỡ.", b("BRANCH_2D")),
   ("Cái khay bằng cửa", "Bạn để ý cái khay làm bằng cánh cửa.", b("BRANCH_2B")),
   ("Ánh mắt nhìn đĩa", "Bạn để ý người thổi kèn thèm thuồng nhìn đĩa cháo.", b("BRANCH_2C")),
   ("Con chó dưới gầm bàn", "Bạn để ý con chó chui ra giành bánh.", b("BRANCH_2E"), CL),
 ], fb="Bruegel cài rất nhiều chi tiết dí dỏm, mình cùng tìm nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Cô dâu", "Bạn chọn cô dâu dưới tấm vải xanh, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Khay cháo", "Bạn chọn những người khiêng khay cháo, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Kèn túi", "Bạn chọn những người thổi kèn túi, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Cậu bé", "Bạn chọn cậu bé dưới sàn, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cả nhà kho và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng tìm cô dâu nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tấm vải xanh", "Bạn để ý tấm vải xanh treo sau lưng cô.", q("Q2A.2_A")),
   ("Má hồng, tóc xõa", "Bạn để ý gương mặt má hồng, tóc xõa của cô.", q("Q2A.2_A")),
   ("Vương miện giấy treo", "Bạn để ý vương miện giấy treo phía trên.", q("Q2A.2_B")),
   ("Ai bên cạnh cô", "Bạn để ý những người ngồi bên cạnh cô.", q("Q2A.2_C")),
 ], fb="Cô dâu ngồi ở chỗ danh dự, giữa bàn."),
 "Q2A.2_A": Q("Mình đã phóng to cô dâu rồi đó: cô dâu má hồng, tóc xõa, đội vương miện nhỏ, ngồi chắp tay trước tấm vải xanh; phía trên treo một vương miện giấy, hai bên là khách đội khăn trắng, mũ đỏ. Bạn thấy cô thế nào?", [
   ("Mãn nguyện", "Bạn thấy cô mãn nguyện.", None),
   ("Ngượng ngùng", "Bạn thấy cô ngượng ngùng.", None),
   ("Lạc lõng", "Bạn thấy cô lạc lõng giữa tiệc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn đôi tay cô nhé.", None),
 ], fb="Cô ngồi lặng lẽ giữa cảnh mọi người ăn uống quanh mình.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi cô dâu là ai", "C4")),
 "Q2A.3_A": Q("Mọi người ăn uống ồn ào, chỉ có cô dâu ngồi yên, không ăn. Bạn nghĩ vì sao?", [
   ("Theo phong tục", "Bạn nghĩ đó là phong tục.", None),
   ("Cô đang hồi hộp", "Bạn nghĩ cô đang hồi hộp.", None),
   ("Cô là trung tâm, không cần làm gì", "Bạn nghĩ cô là trung tâm nên chỉ cần ngồi.", None),
 ], fb="Tranh được cho là ghi lại khá đúng phong tục cưới nông thôn thời ấy.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu cô dâu có thể nói một câu với bạn, bạn nghĩ đó sẽ là câu gì?", [
   ("Mời ăn đi", "Bạn nghe cô mời bạn ăn.", None),
   ("Chồng tôi đâu rồi", "Bạn nghe cô hỏi chồng mình đâu.", None),
   ("Hôm nay vui quá", "Bạn nghe cô nói hôm nay vui quá.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, nụ cười của cô có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Phía trên đầu cô dâu treo một vương miện bằng giấy. Bạn thấy chiếc vương miện ấy thế nào?", [
   ("Dễ thương", "Bạn thấy dễ thương.", None),
   ("Như vua một ngày", "Bạn thấy như làm vua một ngày.", None),
   ("Mỏng manh", "Bạn thấy mỏng manh, dễ rách.", None),
 ], fb="Một vương miện giấy: vẻ sang trọng của người nghèo trong ngày vui.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Tấm vải xanh và vương miện giấy đánh dấu chỗ của cô dâu giữa đám đông. Bạn thấy nếu không có chúng, bạn có tìm ra cô không?", [
   ("Khó tìm hơn", "Bạn thấy sẽ khó tìm hơn.", None),
   ("Vẫn tìm ra", "Bạn thấy vẫn tìm ra.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử che tấm vải xanh đi nhé.", None),
 ], fb="Bruegel dùng tấm vải xanh như một khung tranh nhỏ cho cô dâu.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Cạnh cô dâu là nhiều người, nhưng không rõ ai là chú rể. Bạn đoán chú rể là ai?", [
   ("Người rót bia", "Bạn đoán là người rót bia ở góc trái.", None),
   ("Người đội mũ đỏ chuyển đĩa", "Bạn đoán là người đội mũ đỏ chuyển đĩa.", None),
   ("Không có trong tranh", "Bạn đoán chú rể không có mặt.", None),
 ], fb="Người ta vẫn tranh cãi chú rể là ai.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi chú rể là ai", "C5")),
 "Q2A.3_C": Q("Có một câu tục ngữ cổ: 'Nghèo thay kẻ không dự nổi đám cưới của chính mình'. Bạn thấy câu ấy hợp với bức tranh không?", [
   ("Rất hợp", "Bạn thấy rất hợp.", None),
   ("Hơi buồn", "Bạn thấy hơi buồn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó chỉ là một cách đoán.", None),
 ], fb="Có người cho rằng chú rể vắng mặt chính là ý của bức tranh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi chú rể có trong tranh không", "C6")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn những người khiêng khay phía trước nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Cánh cửa làm khay", "Bạn để ý cánh cửa được dùng làm khay.", q("Q2B.2_A")),
   ("Đĩa cháo vàng", "Bạn để ý những đĩa cháo vàng.", q("Q2B.2_A")),
   ("Người áo xanh tạp dề", "Bạn để ý người áo xanh đeo tạp dề trắng.", q("Q2B.2_B")),
   ("Chân người áo đỏ", "Bạn để ý đôi chân của người áo đỏ.", q("Q2B.2_C")),
 ], fb="Khay cháo là chuyển động lớn nhất trong tranh."),
 "Q2B.2_A": Q("Mình đã phóng to khay cháo rồi đó: một cánh cửa gỗ gác trên hai đòn khiêng, chất đầy đĩa cháo vàng và đĩa trắng; một bàn tay đang nhấc đĩa lên bàn. Bạn thấy chiếc khay ấy thế nào?", [
   ("Sáng tạo", "Bạn thấy rất sáng tạo.", None),
   ("Tạm bợ", "Bạn thấy tạm bợ.", None),
   ("Đúng kiểu nhà quê", "Bạn thấy đúng kiểu nhà quê.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm bản lề trên cánh cửa nhé.", None),
 ], fb="Người phục vụ khiêng đĩa trên một cánh cửa tháo bản lề.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi về cánh cửa làm khay", "C7")),
 "Q2B.3_A": Q("Món ăn chủ yếu là bánh mì, cháo và súp. Bạn thấy bữa tiệc cưới ấy thế nào?", [
   ("Đạm bạc", "Bạn thấy đạm bạc.", None),
   ("Đủ đầy với họ", "Bạn thấy đủ đầy với họ.", None),
   ("Giống quê mình", "Bạn thấy giống tiệc ở quê mình.", None),
 ], fb="Món ăn giản dị nhưng mọi người ăn rất ngon.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn là người khiêng khay, bạn sẽ mang đĩa đầu tiên đến cho ai?", [
   ("Cô dâu", "Bạn sẽ mang đến cô dâu.", None),
   ("Người già nhất", "Bạn sẽ mang đến người già nhất.", None),
   ("Cậu bé dưới sàn", "Bạn sẽ mang đến cậu bé đang đói.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào người phục vụ là cách bước vào bữa tiệc.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Người khiêng phía trước áo xanh nhạt, tạp dề trắng, cúi người vì nặng. Bạn thấy dáng anh thế nào?", [
   ("Nặng nhọc", "Bạn thấy nặng nhọc.", None),
   ("Khỏe khoắn", "Bạn thấy khỏe khoắn.", None),
   ("Vội vã", "Bạn thấy vội vã.", None),
 ], fb="Những người phục vụ là sức sống của bữa tiệc.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Có người đoán chú rể không ngồi ăn mà đứng phục vụ khách, theo phong tục. Bạn thấy điều đó thế nào?", [
   ("Dễ thương", "Bạn thấy dễ thương.", None),
   ("Lạ", "Bạn thấy lạ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, chú rể vẫn là một bí ẩn.", None),
 ], fb="Theo một số ý kiến, chú rể có thể là người đội mũ đỏ chuyển đĩa.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi chú rể là ai", "C5")),
 "Q2B.2_C": Q("Nhìn kỹ người khiêng áo đỏ phía sau: dưới khay có vẻ như có ba bàn chân. Bạn đếm được mấy chân?", [
   ("Hai", "Bạn đếm được hai.", None),
   ("Ba", "Bạn đếm được ba.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn dưới đầu khay bên phải nhé.", None),
 ], fb="Đây là bí ẩn 'bàn chân thứ ba' nổi tiếng.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi người bưng khay có ba chân", "C8")),
 "Q2B.3_C": Q("Có nhà nghiên cứu cho rằng chân thứ ba là của người áo nâu đang khom chuyển đĩa. Bạn thấy lời giải ấy thế nào?", [
   ("Hợp lý", "Bạn thấy hợp lý.", None),
   ("Vẫn khó hiểu", "Bạn thấy vẫn khó hiểu.", None),
   ("Thích bí ẩn hơn", "Bạn thích để nó là bí ẩn.", None),
 ], fb="Con trai Bruegel khi chép tranh đã bỏ hẳn bàn chân ấy.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn những người thổi kèn túi bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chiếc kèn túi", "Bạn để ý chiếc kèn túi phồng lên.", q("Q2C.2_A")),
   ("Áo đỏ quần trắng", "Bạn để ý người áo đỏ quần trắng.", q("Q2C.2_A")),
   ("Ánh mắt nhìn đĩa", "Bạn để ý người thổi kèn nhìn theo đĩa cháo.", q("Q2C.2_B")),
   ("Người thứ hai", "Bạn để ý người thổi kèn thứ hai phía sau.", q("Q2C.2_C")),
 ], fb="Âm nhạc là một phần không thể thiếu của đám cưới làng."),
 "Q2C.2_A": Q("Mình đã phóng to người thổi kèn rồi đó: người thổi kèn túi áo đỏ, quần trắng, đội mũ đen, ngoảnh nhìn sang phía đĩa thức ăn; sau lưng là khách đang húp cháo. Bạn thấy anh thế nào?", [
   ("Thèm ăn", "Bạn thấy anh thèm ăn.", None),
   ("Mệt", "Bạn thấy anh mệt.", None),
   ("Vẫn vui", "Bạn thấy anh vẫn vui với tiếng kèn.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hướng mắt anh nhé.", None),
 ], fb="Người thổi kèn phải chơi trong khi mọi người ăn.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người thổi kèn chơi nhạc cho người khác ăn, còn mình thì nhìn đĩa cháo đi qua. Bạn thấy chi tiết ấy thế nào?", [
   ("Buồn cười", "Bạn thấy buồn cười.", None),
   ("Tội nghiệp", "Bạn thấy tội nghiệp.", None),
   ("Rất thật", "Bạn thấy rất thật.", None),
 ], fb="Bruegel hay cài những khoảnh khắc nhỏ dí dỏm như vậy.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn nghe được tiếng kèn túi trong bữa tiệc ấy, bạn nghĩ nó vang lên thế nào?", [
   ("Rộn rã", "Bạn nghe rộn rã.", None),
   ("Hơi chói tai", "Bạn nghe hơi chói tai.", None),
   ("Kéo dài, đều đều", "Bạn nghe kéo dài, đều đều.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Ánh mắt người thổi kèn dõi theo khay cháo. Bạn đoán anh đang nghĩ gì?", [
   ("Bao giờ đến lượt mình", "Bạn đoán anh nghĩ bao giờ đến lượt mình.", None),
   ("Món gì vậy", "Bạn đoán anh tò mò món gì.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, ánh mắt ấy cứ để nó nói.", None),
 ], fb="Một ánh mắt nhỏ kể cả một câu chuyện.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Kèn túi là nhạc cụ dân gian, người Flanders gọi là 'pijpzak'. Bạn thấy âm nhạc làm bữa tiệc khác đi thế nào?", [
   ("Vui hơn", "Bạn thấy vui hơn.", None),
   ("Ra dáng đám cưới", "Bạn thấy ra dáng một đám cưới.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, thử tưởng tượng bữa tiệc không có nhạc nhé.", None),
 ], fb="Hai người thổi kèn túi chơi nhạc cho tiệc.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về kèn túi", "C7")),
 "Q2C.2_C": Q("Phía sau có người thổi kèn thứ hai, gần như bị che khuất. Bạn thấy họ đứng ở đâu so với bữa tiệc?", [
   ("Ở rìa", "Bạn thấy họ đứng ở rìa.", None),
   ("Giữa đường đi", "Bạn thấy họ đứng chắn giữa đường đi.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn ngay sau người áo đỏ nhé.", None),
 ], fb="Nhạc công đứng giữa lối đi, sát cạnh khay thức ăn.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nhạc công đứng, khách ngồi, người phục vụ đi. Bạn thấy mỗi người có một vai trong bữa tiệc thế nào?", [
   ("Như một vở kịch", "Bạn thấy như một vở kịch.", None),
   ("Như một bộ máy", "Bạn thấy như một bộ máy nhịp nhàng.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn ai đang làm gì nhé.", None),
 ], fb="Mỗi người góp một phần vào ngày vui chung.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn cậu bé ở tiền cảnh nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mũ đỏ quá cỡ", "Bạn để ý chiếc mũ đỏ to quá cỡ.", q("Q2D.2_A")),
   ("Liếm ngón tay", "Bạn để ý cậu đưa ngón tay vào miệng.", q("Q2D.2_A")),
   ("Ngồi bệt dưới sàn", "Bạn để ý cậu ngồi bệt dưới sàn.", q("Q2D.2_B")),
   ("Mẩu bánh mì", "Bạn để ý mẩu bánh mì trên vạt áo cậu.", q("Q2D.2_C")),
 ], fb="Cậu bé là người gần người xem nhất."),
 "Q2D.2_A": Q("Mình đã phóng to cậu bé rồi đó: cậu bé đội chiếc mũ đỏ to quá cỡ ngồi bệt dưới sàn, ôm chiếc đĩa, đưa ngón tay vào miệng; một mẩu bánh mì nằm trên vạt áo. Bạn thấy cậu thế nào?", [
   ("Đáng yêu", "Bạn thấy đáng yêu.", None),
   ("Đói meo", "Bạn thấy cậu đói meo.", None),
   ("Mặc kệ mọi người", "Bạn thấy cậu mặc kệ mọi người.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn chiếc đĩa trong tay cậu nhé.", None),
 ], fb="Cậu bé còn mặc váy trẻ con, đang liếm sạch đĩa.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi về cậu bé", "C10")),
 "Q2D.3_A": Q("Chiếc mũ của cậu có lẽ là của người lớn. Bạn đoán vì sao cậu đội mũ to vậy?", [
   ("Mượn của bố", "Bạn đoán cậu mượn mũ của bố.", None),
   ("Để ra dáng người lớn", "Bạn đoán cậu muốn ra dáng người lớn.", None),
   ("Không có mũ khác", "Bạn đoán nhà nghèo không có mũ khác.", None),
 ], fb="Một chiếc mũ quá cỡ làm cậu bé vừa buồn cười vừa đáng thương.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu cậu bé có thể nói một câu với bạn, bạn nghĩ đó sẽ là câu gì?", [
   ("Ngon quá", "Bạn nghe cậu khen ngon quá.", None),
   ("Còn nữa không", "Bạn nghe cậu hỏi còn nữa không.", None),
   ("Đừng nói với mẹ", "Bạn nghe cậu dặn đừng nói với mẹ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái miệng đang bận của cậu có lẽ đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Cậu ngồi bệt dưới sàn, quay lưng với bữa tiệc, ôm đĩa riêng. Bạn thấy chỗ ngồi ấy thế nào?", [
   ("Tự do", "Bạn thấy tự do.", None),
   ("Bị bỏ rơi", "Bạn thấy như bị bỏ rơi.", None),
   ("Thoải mái", "Bạn thấy rất thoải mái.", None),
 ], fb="Trẻ con có thế giới riêng giữa bữa tiệc người lớn.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Cậu bé ngồi ở tiền cảnh, gần mình nhất, như mời mình nhìn vào. Bạn thấy cậu dẫn mắt mình đi đâu?", [
   ("Vào bữa tiệc", "Bạn thấy cậu dẫn mắt vào bữa tiệc.", None),
   ("Xuống sàn nhà", "Bạn thấy cậu giữ mắt mình ở dưới thấp.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử bắt đầu nhìn tranh từ cậu bé nhé.", None),
 ], fb="Tiền cảnh mở lối vào cho người xem.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Bên cạnh cậu là một giỏ đầy vò bia rỗng và những chiếc bình đất. Bạn thấy chúng kể gì về bữa tiệc?", [
   ("Uống rất nhiều", "Bạn thấy mọi người uống rất nhiều.", None),
   ("Tiệc đã lâu", "Bạn thấy tiệc đã kéo dài lâu.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn góc dưới bên trái nhé.", None),
 ], fb="Giỏ vò rỗng cho thấy bữa tiệc đã đi được một quãng.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Vò rỗng, đĩa liếm sạch, mẩu bánh rơi: những dấu vết nhỏ của no nê. Bạn thấy chúng làm bức tranh thật hơn không?", [
   ("Thật hơn nhiều", "Bạn thấy thật hơn nhiều.", None),
   ("Hơi bừa bộn", "Bạn thấy hơi bừa bộn.", None),
   ("Như đời thường", "Bạn thấy đúng như đời thường.", None),
 ], fb="Bruegel không làm đẹp bữa tiệc, ông vẽ nó như nó là.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy chiếc bàn dài chạy theo hướng nào?", [
   ("Chéo vào sâu", "Bạn thấy bàn chạy chéo vào sâu trong nhà kho.", None),
   ("Ngang tranh", "Bạn thấy bàn chạy ngang tranh.", None),
   ("Mình không chắc", "Không sao, bạn thử lần theo mép bàn từ trái sang phải nhé.", None),
 ], fb="Chiếc bàn chạy chéo, kéo mắt từ tiền cảnh vào chỗ cô dâu.", d=q("Q2E.2")),
 "Q2E.2": Q("Hai bó lúa và chiếc cào treo trên tường phía sau. Bạn nghĩ chúng nhắc tới điều gì?", [
   ("Mùa gặt", "Bạn nghĩ chúng nhắc tới mùa gặt.", None),
   ("Công việc vất vả", "Bạn nghĩ chúng nhắc tới công việc vất vả.", None),
   ("Chỉ là đồ treo", "Bạn nghĩ chỉ là đồ treo cho gọn.", None),
 ], fb="Bó lúa và cái cào gợi đời nông dân vất vả, ngay giữa ngày vui.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về hai bó lúa trên tường", "C3")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng bỏ hết người khiêng khay và cậu bé ở tiền cảnh. Bạn thấy bức tranh khác đi thế nào?", [
   ("Trống trải", "Bạn thấy trống trải.", None),
   ("Mất chuyển động", "Bạn thấy mất chuyển động.", None),
   ("Dễ thấy cô dâu hơn", "Bạn thấy dễ thấy cô dâu hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại khay cháo một lần nữa nhé.", None),
 ], fb="Tiền cảnh đông đúc làm bữa tiệc sống động.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Tạp dề trắng", "Bạn thấy tạp dề trắng của người khiêng khay sáng nhất.", q("Q2E.3_A")),
   ("Khăn trắng", "Bạn thấy những chiếc khăn trắng của khách nữ sáng nhất.", q("Q2E.3_C")),
   ("Tường vàng", "Bạn thấy bức tường vàng sáng nhất.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ấm, đều, như buổi trưa hè trong nhà kho.", _light_entry=True),
 "Q2E.3_A": Q("Tạp dề trắng và đĩa trắng ở tiền cảnh sáng nhất. Bạn thấy chúng kéo mắt mình đi đâu?", [
   ("Vào khay cháo", "Bạn thấy chúng kéo mắt vào khay cháo.", None),
   ("Dọc bàn", "Bạn thấy chúng kéo mắt dọc theo bàn.", None),
   ("Lên cô dâu", "Bạn thấy chúng kéo mắt lên cô dâu.", None),
 ], fb="Những mảng trắng dẫn mắt qua đám đông.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Đỏ, xanh, trắng, vàng đất. Bạn thấy màu sắc rải khắp tranh thế nào?", [
   ("Như nhịp nhạc", "Bạn thấy như nhịp nhạc lặp lại.", None),
   ("Rực rỡ", "Bạn thấy rực rỡ.", None),
   ("Ấm áp", "Bạn thấy ấm áp.", None),
 ], fb="Màu đỏ lặp lại ở mũ, áo khắp tranh như một nhịp điệu.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Những chiếc khăn trắng của khách nữ xếp thành hàng dọc bàn. Bạn thấy chúng làm gì cho bức tranh?", [
   ("Dẫn mắt vào sâu", "Bạn thấy chúng dẫn mắt vào sâu.", None),
   ("Tạo nhịp", "Bạn thấy chúng tạo nhịp.", None),
   ("Mình chưa để ý", "Không sao, bạn thử đếm những chiếc khăn trắng nhé.", None),
 ], fb="Những điểm trắng lặp lại giúp mắt đi theo chiếc bàn.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to góc trái rồi đó: một người đàn ông áo xanh, mũ đen, nghiêng chiếc vò lớn rót bia vào một bình đất nhỏ, mắt chăm chú. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Sự chăm chỉ", "Bạn thấy sự chăm chỉ của người phục vụ.", None),
   ("Một ứng viên chú rể", "Bạn thấy biết đâu đây là chú rể.", None),
   ("Không khí no say", "Bạn thấy không khí no say của tiệc.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc trái, phía trên giỏ vò nhé.", None),
 ], fb="Theo phong tục, có người cho rằng chú rể chính là người rót bia.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi chú rể là ai", "C5")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Cô dâu ngồi yên, còn khay cháo đang được đưa tới. Bạn thấy sự tĩnh và động gặp nhau thế nào?",
   "Nếu cô dâu cũng đứng dậy bưng cháo, bạn nghĩ bức tranh sẽ đổi ý nghĩa ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Người thổi kèn nhìn theo khay cháo đi qua. Bạn thấy hai nhóm người nối với nhau thế nào?",
   "Nếu người thổi kèn được ngồi ăn, bạn nghĩ bữa tiệc còn nhạc không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Khay cháo đầy ở giữa, cậu bé liếm sạch đĩa ở góc. Bạn thấy hai chi tiết ấy nói gì về thức ăn trong ngày vui?",
   "Nếu cậu bé có một đĩa đầy, bạn nghĩ cậu có còn đáng yêu như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Cô dâu ở xa phía sau, cậu bé ở sát mép trước. Bạn thấy mắt mình đi giữa hai người thế nào?",
   "Nếu cậu bé ngồi cạnh cô dâu, bạn nghĩ bức tranh có còn chiều sâu không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Chiếc bàn chạy chéo dẫn mắt tới tấm vải xanh sau lưng cô dâu. Bạn thấy bố cục làm cô dâu nổi bật thế nào?",
   "Nếu tấm vải sau lưng cô cùng màu với tường, bạn có tìm ra cô dâu không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Bó lúa trên tường, kèn túi dưới sàn: lao động và niềm vui ở cùng một nhà kho. Bạn thấy chúng đặt cạnh nhau thế nào?",
   "Nếu bỏ bó lúa đi, bạn có còn nhớ đây là nhà của người làm ruộng không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Vui tươi", "Bạn thấy niềm vui tươi.", q("Q3A.2_A")),
   ("Mộc mạc", "Bạn thấy sự mộc mạc.", q("Q3A.2_B")),
   ("Hài hước", "Bạn thấy sự hài hước.", q("Q3A.2_C")),
   ("Lặng lẽ", "Bạn thấy nét lặng lẽ giữa ồn ào.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy vui tươi, mộc mạc, hài hước cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Niềm vui hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở tiếng kèn", "Bạn thấy nó ở tiếng kèn.", None),
   ("Ở bữa ăn", "Bạn thấy nó ở bữa ăn.", None),
   ("Ở sự đông đủ", "Bạn thấy nó ở sự đông đủ của mọi người.", None),
 ], fb="Niềm vui của một làng quê trong ngày cưới.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự mộc mạc ấy làm bạn cảm thấy thế nào?", [
   ("Gần gũi", "Bạn thấy gần gũi.", None),
   ("Thương", "Bạn thấy thương những người nông dân.", None),
   ("Nhớ quê", "Bạn thấy nhớ quê.", None),
 ], fb="Giản dị mà đủ đầy.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự mộc mạc ấy rõ hơn. Đó là chi tiết nào?", [
   ("Cánh cửa làm khay", "Bạn chọn cánh cửa làm khay.", q("Q3A.4")),
   ("Vương miện giấy", "Bạn chọn vương miện giấy.", q("Q3A.4")),
   ("Bó lúa trên tường", "Bạn chọn bó lúa nhắc đời vất vả; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự hài hước hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở cậu bé", "Bạn thấy nó ở cậu bé mũ to.", None),
   ("Ở người thổi kèn", "Bạn thấy nó ở người thổi kèn thèm ăn.", None),
   ("Ở chân thứ ba", "Bạn thấy nó ở bàn chân thứ ba bí ẩn.", None),
 ], fb="Bruegel nhìn nông dân với sự hóm hỉnh và trìu mến.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Nét lặng lẽ ấy đến từ đâu, theo bạn?", [
   ("Từ cô dâu", "Bạn thấy nó từ cô dâu ngồi yên.", None),
   ("Từ người rót bia", "Bạn thấy nó từ người rót bia chăm chú.", None),
   ("Từ tường đất", "Bạn thấy nó từ bức tường đất trống trơn.", None),
 ], fb="Giữa tiệc ồn ào vẫn có những khoảng lặng.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ tiền cảnh vào sâu, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ ồn ào đến lặng lẽ", "Bạn thấy từ khay cháo ồn ào đến cô dâu lặng lẽ.", None),
   ("Từ trẻ con đến người lớn", "Bạn thấy từ cậu bé đến những người lớn.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ cậu bé vào tới cô dâu nhé.", None),
 ], fb="Bức tranh có nhiều lớp, mỗi lớp một không khí.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại cô dâu", "Bạn muốn nhìn lại cô dâu, mình cùng quay về tấm vải xanh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trong bữa tiệc.", b("BRANCH_3B")),
   ("Ngày cưới giữa mùa gặt", "Bạn chọn nghĩ về ngày cưới giữa đời nông dân.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bruegel được gọi là 'Bruegel nông dân', nhưng ông là một trí thức. Theo bạn, ông nhìn những người nông dân này bằng con mắt nào?", [
   ("Trìu mến", "Bạn thấy ông nhìn họ trìu mến.", None),
   ("Chế giễu nhẹ", "Bạn thấy ông hơi chế giễu.", None),
   ("Như người quan sát", "Bạn thấy ông như một người quan sát khách quan.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Nhiều tranh của Bruegel vừa có ý nghĩa biểu tượng vừa có bài học đạo đức.", d=q("Q3A.6"),
    **trig("Người dùng hỏi Bruegel là người thế nào", "C2")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy không khí vui.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng dự đám cưới làng sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý cô dâu, người để ý cậu bé, người để ý bàn chân thứ ba.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng ở tiền cảnh, ngay cạnh cậu bé và khay cháo, như vừa bước vào nhà kho. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một vị khách", "Bạn thấy mình như một vị khách mới đến.", q("Q3B.2_A")),
   ("Như người phục vụ", "Bạn thấy mình như người phục vụ đang bận rộn.", q("Q3B.2_B")),
   ("Như người quan sát", "Bạn thấy mình như người quan sát đứng ngoài.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là khách mới đến, bạn sẽ ngồi đâu?", [
   ("Cạnh cô dâu", "Bạn sẽ ngồi cạnh cô dâu.", None),
   ("Cạnh người thổi kèn", "Bạn sẽ đứng cạnh người thổi kèn.", None),
   ("Dưới sàn với cậu bé", "Bạn sẽ ngồi dưới sàn với cậu bé.", None),
 ], fb="Bữa tiệc chật kín, mỗi chỗ ngồi là một trải nghiệm khác.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu bạn là người phục vụ, bạn thấy bữa tiệc khác đi thế nào?", [
   ("Mệt hơn", "Bạn thấy mệt hơn.", None),
   ("Vui hơn vì được góp sức", "Bạn thấy vui hơn vì được góp sức.", None),
   ("Không kịp ăn", "Bạn thấy mình không kịp ăn.", None),
 ], fb="Người phục vụ giữ cho bữa tiệc chạy đều.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Từ chỗ bạn đứng, bạn thấy được nhiều thứ mà khách ngồi ăn không thấy. Đó là gì?", [
   ("Bàn chân thứ ba", "Bạn thấy bàn chân thứ ba.", None),
   ("Cậu bé dưới sàn", "Bạn thấy cậu bé dưới sàn.", None),
   ("Con chó dưới gầm bàn", "Bạn thấy con chó dưới gầm bàn.", None),
 ], fb="Người xem được thấy cả những góc khuất của bữa tiệc.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng con chó dưới gầm bàn ngẩng lên nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Cho xin miếng bánh", "Bạn nghe nó xin miếng bánh.", None),
   ("Đừng nói ai", "Bạn nghe nó dặn đừng mách ai.", None),
   ("Mình không đoán được", "Một chú chó đang bận giành bánh thì khó nói, có lẽ nó để bạn tự đoán.", None),
 ], fb="Cho một nhân vật nhỏ cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Ở góc phải, một người giàu đeo kiếm nói chuyện với một tu sĩ, như khách ngoài làng. Bạn thấy họ hợp với bữa tiệc không?", [
   ("Lạc lõng", "Bạn thấy họ lạc lõng.", None),
   ("Như khách danh dự", "Bạn thấy họ như khách danh dự.", None),
   ("Như người xem giống mình", "Bạn thấy họ như những người xem giống mình.", None),
 ], fb="Hai người ở góc phải không tham gia vào bữa ăn ồn ào.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi những người ở góc phải là ai", "C10")),
}

B3C = {
 "Q3C.1": Q("Bó lúa và cái cào nhắc tới mùa gặt vất vả, còn hôm nay là ngày cưới. Bạn thấy niềm vui và sự vất vả gặp nhau ở đây thế nào?", [
   ("Ngày vui hiếm hoi", "Bạn thấy đây là ngày vui hiếm hoi.", q("Q3C.2_A")),
   ("Vui vì đã vất vả", "Bạn thấy niềm vui càng quý vì đã vất vả.", q("Q3C.2_B")),
   ("Vất vả vẫn ở đó", "Bạn thấy vất vả vẫn ở đó ngay cả trong ngày vui.", q("Q3C.2_C")),
 ], fb="Bức tranh đặt ngày vui ngay giữa đời lao động.",
    **trig("Người dùng hỏi về hai bó lúa", "C3")),
 "Q3C.2_A": Q("Nhớ lại một bữa tiệc giản dị mà bạn rất vui. Bạn thấy cảm giác ấy có giống bữa tiệc này không?", [
   ("Có, rất giống", "Bạn nhận ra niềm vui không cần sang trọng.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn bốn trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Bánh mì, cháo, súp, vương miện giấy, cánh cửa làm khay. Bạn thấy họ làm một ngày vui từ những thứ ít ỏi thế nào?", [
   ("Rất khéo", "Bạn thấy họ rất khéo.", None),
   ("Rất đáng quý", "Bạn thấy rất đáng quý.", None),
   ("Hơi thương", "Bạn thấy hơi thương.", None),
 ], fb="Niềm vui được làm ra từ những thứ đơn sơ nhất.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có người đọc bức tranh như câu tục ngữ về người nghèo không dự nổi đám cưới của mình. Bạn thấy cách đọc ấy thế nào?", [
   ("Sâu sắc", "Bạn thấy sâu sắc.", None),
   ("Buồn quá", "Bạn thấy buồn quá cho một tiệc cưới.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây chỉ là một cách đọc.", None),
 ], fb="Có nhiều cách đọc bức tranh, từ phong tục đến ẩn dụ.", d=q("Q3C.6"),
    **trig("Người dùng hỏi chú rể có trong tranh không", "C6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như một ngày vui giữa đời vất vả. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một ngày vui giữa đời vất vả. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó ấm áp hơn", "Bạn thấy bức tranh ấm áp hơn vẻ ồn ào bên ngoài.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại khay cháo", "Bạn muốn nhìn lại khay cháo, mình cùng quay về tiền cảnh nhé.", b("BRANCH_2B")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Tiệc diễn ra thế nào?", "", q("Q3D.2_B"), {"context": ["C3", "C7"]}),
   ("Cô dâu?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Chú rể là ai?", "", q("Q3D.2_D"), {"context": ["C5", "C6"]}),
   ("Bàn chân thứ ba?", "", q("Q3D.2_E"), {"context": ["C8"]}),
   ("Những người ở góc phải?", "", q("Q3D.2_F"), {"context": ["C10"]}),
   ("Bức tranh ngày nay?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bruegel được gọi là 'Bruegel nông dân' nhưng là một trí thức; tranh của ông thường có bài học đạo đức. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nhiều lớp nghĩa hơn", "Bạn thấy bức tranh có nhiều lớp nghĩa hơn.", S4),
   ("Có, thấy ông tinh nghịch", "Bạn thấy ông tinh nghịch hơn.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết người vẽ giúp mình đoán ý bức tranh."),
 "Q3D.2_B": Q("Tiệc trong nhà kho mùa hè; bánh mì, cháo, súp trên cánh cửa làm khay; hai người thổi kèn túi. Bạn có muốn nhìn lại khay cháo không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về khay cháo nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Cô dâu ngồi trước tấm vải xanh, dưới vương miện giấy, lặng lẽ giữa tiệc. Bạn có muốn nhìn lại cô dâu không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về cô dâu nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Người được nhìn nhiều nhất lại là người im lặng nhất."),
 "Q3D.2_D": Q("Chú rể có thể là người áo sẫm ở giữa, người rót bia, người đội mũ đỏ chuyển đĩa, hoặc không có mặt. Bạn nghiêng về ai?", [
   ("Người rót bia", "Bạn nghiêng về người rót bia.", S4),
   ("Người đội mũ đỏ", "Bạn nghiêng về người đội mũ đỏ.", S4),
   ("Không có mặt", "Bạn nghiêng về việc chú rể vắng mặt.", S4),
 ], fb="Một câu hỏi chưa có lời đáp làm bức tranh sống mãi."),
 "Q3D.2_E": Q("Con trai Bruegel bỏ bàn chân thứ ba khi chép tranh; một nhà nghiên cứu cho đó là chân của người áo nâu khom người. Bạn thấy chuyện này thế nào?", [
   ("Thú vị", "Bạn thấy rất thú vị.", None),
   ("Lời giải hợp lý", "Bạn thấy lời giải hợp lý.", None),
   ("Thích để bí ẩn", "Bạn thích để nó là bí ẩn.", None),
 ], fb="Một chi tiết nhỏ có thể làm người xem tranh cãi suốt bốn thế kỷ.", d=S4),
 "Q3D.2_F": Q("Người giàu đeo kiếm nói chuyện với một tu sĩ dòng Phanxicô; con chó chui ra giành bánh. Bạn thấy chi tiết nào thú vị nhất?", [
   ("Người giàu", "Bạn thấy người giàu thú vị nhất.", S4),
   ("Tu sĩ", "Bạn thấy tu sĩ thú vị nhất.", S4),
   ("Con chó", "Bạn thấy con chó thú vị nhất.", S4),
 ], fb="Góc phải là một câu chuyện nhỏ riêng."),
 "Q3D.2_G": Q("Bức tranh từng bị nhại trong truyện 'Asterix ở Bỉ' và trên bưu thiếp Eurovision 1979. Bạn thấy điều đó nói gì về bức tranh?", [
   ("Rất nổi tiếng", "Bạn thấy nó rất nổi tiếng.", S4),
   ("Rất gần gũi", "Bạn thấy nó rất gần gũi với đời thường.", S4),
   ("Dễ nhận ra", "Bạn thấy nó dễ nhận ra.", S4),
 ], fb="Một bức tranh về đời thường dễ đi vào đời thường."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt cô dâu", "Bạn nhìn từ cô dâu: ngồi yên giữa cả làng đang ăn uống.", None),
   ("Qua mắt người thổi kèn", "Bạn nhìn từ người thổi kèn: thổi mãi mà chưa được ăn.", None),
   ("Qua mắt cậu bé", "Bạn nhìn từ cậu bé: một đĩa cháo là cả thế giới.", None),
   ("Qua mắt tu sĩ", "Bạn nhìn từ tu sĩ ở góc phải: một bữa tiệc của người khác.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước bữa tiệc ấy cũng là một nguồn hiểu rất thật.", None),
   ("Thông tin mình đã đọc", "Bạn dựa vào những gì đã đọc, và thông tin ấy giúp bạn nhìn rõ hơn những gì vốn có trên tranh.", None),
   ("Kết hợp tất cả", "Bạn kết hợp tất cả, và mắt, cảm xúc, thông tin đỡ nhau thành một cách hiểu khá vững.", None),
 ], fb="Biết mình hiểu dựa vào đâu giúp mình tự tin hơn với cách hiểu ấy.", d=q("Q3E.3_C")),
 "Q3E.3_C": Q("Mình thử đặt cách hiểu của bạn trước một câu hỏi nhỏ nhé. Có chi tiết nào trong tranh có thể khiến bạn nghĩ khác đi không?", [
   ("Có", "Bạn thấy có một chi tiết có thể đổi cách hiểu, mình cùng thử nhìn từ chi tiết ấy nhé.", q("Q3E.2_A")),
   ("Không", "Cách hiểu của bạn đã đi qua được câu hỏi này, vì chưa có chi tiết nào trong tranh nói ngược lại nó.", S4),
   ("Mình muốn tìm hiểu thêm thông tin về bức tranh", "Bạn muốn biết thêm: mình cùng xem những câu chuyện phía sau bức tranh nhé.", b("BRANCH_3D")),
 ], fb="Tự đặt câu hỏi cho cách hiểu của mình là một cách nhìn tranh rất tỉnh táo."),
}

STAGE4 = stage4(BRIEF, [
  "Bạn đã nhìn cô dâu má hồng ngồi lặng dưới tấm vải xanh và vương miện giấy.",
  "Bạn đã để ý khay cháo trên cánh cửa tháo bản lề, và bí ẩn bàn chân thứ ba.",
  "Bạn nhớ người thổi kèn túi áo đỏ dõi mắt theo đĩa cháo đi qua.",
  "Bạn đã nhìn cậu bé đội mũ đỏ to quá cỡ ngồi bệt liếm đĩa.",
  "Bạn nhớ hai bó lúa trên tường và người rót bia chăm chú ở góc trái.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
