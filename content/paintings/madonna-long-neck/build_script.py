"""Kịch bản Socratic: Đức Mẹ cổ dài (Parmigianino). Chạy: python content/paintings/madonna-long-neck/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Madonna with the Long Neck"
WI = "Wikipedia (it): Madonna dal collo lungo"
U = "Gallerie degli Uffizi: Madonna col Bambino e angeli (Madonna dal collo lungo), Palatina n. 230"
BRIEF = {
 "title_vi": "Đức Mẹ cổ dài", "artist_vi": "Parmigianino", "painting_type": "figure",
 "figure_terms": "Đức Mẹ, Hài Nhi, các thiên thần và nhà tiên tri dưới hàng cột",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Chiếc cổ thiên nga", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "cổ dài", "thiên nga", "ngọc trai", "gương mặt", "ngón tay dài"]},
  {"id": "BRANCH_2B", "title": "Hài Nhi chênh vênh", "short": "Hài Nhi",
   "keywords": ["hài nhi", "em bé", "ngủ say", "chênh vênh", "sắp rơi", "to lớn"]},
  {"id": "BRANCH_2C", "title": "Sáu thiên thần chen chúc", "short": "Thiên thần",
   "keywords": ["thiên thần", "chen chúc", "bình bạc", "góc trái", "đôi chân dài", "cây thánh giá"]},
  {"id": "BRANCH_2D", "title": "Hàng cột và người tí hon", "short": "Hàng cột",
   "keywords": ["hàng cột", "cây cột", "người tí hon", "nhà tiên tri", "cuộn giấy", "thánh giêrônimô"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "vẻ thanh lịch lạ lùng, vừa đẹp vừa bất an"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng ngay dưới chân Đức Mẹ, trước bàn thờ"},
                 "BRANCH_3C": {"title": "Đẹp theo quy tắc hay phá quy tắc", "focus": "vẻ đẹp cân đối tự nhiên và vẻ đẹp cố ý kéo dài, lệch lạc"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": U + "; " + W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "parmigianino", "uffizi", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Parmigianino (Francesco Mazzola, người Parma) vẽ bức tranh bằng sơn dầu trên gỗ trong những năm 1534–1540. Tranh cao 216,5 cm, rộng 132,5 cm. Đây được coi là một trong những bức tiêu biểu nhất của trường phái Kiểu cách Ý. Tranh nay ở Phòng trưng bày Uffizi, Florence."},
  {"code": "C2", "topic": "Hợp đồng năm tháng, sáu năm chưa xong", "source": U + "; " + WI,
   "keywords": ["hợp đồng", "đặt vẽ", "tagliaferri", "năm tháng", "ngôi nhà", "santa maria dei servi"],
   "trigger_condition": "Hỏi ai đặt vẽ, vẽ cho đâu",
   "content": "Ngày 23 tháng 12 năm 1534, bà Elena Baiardi Tagliaferri ký hợp đồng đặt Parmigianino vẽ tranh cho nhà nguyện của bà ở nhà thờ Santa Maria dei Servi tại Parma. Họa sĩ nhận trước 33 đồng scudi, hứa vẽ xong trong năm tháng, và lấy ngôi nhà của gia đình làm bảo đảm. Hạn chót trôi qua mà tranh vẫn chưa xong."},
  {"code": "C3", "topic": "Dang dở vì số phận", "source": U + "; " + WI,
   "keywords": ["dang dở", "chưa xong", "số phận", "dòng chữ", "một bàn chân", "năm 1540"],
   "trigger_condition": "Hỏi vì sao tranh chưa vẽ xong",
   "content": "Năm 1540, Parmigianino bỏ đến Casalmaggiore rồi mất ở đó; bức tranh vẫn nằm dở dang trong xưởng. Hàng cột chỉ có một cây được vẽ trọn, cạnh nhà tiên tri chỉ có một bàn chân của người thứ hai, đầu một thiên thần dưới khuỷu tay Đức Mẹ chưa xong. Năm 1542 tranh được đặt lên bàn thờ, kèm dòng chữ La-tinh trên bậc đá: 'Số phận nghiệt ngã đã không cho Francesco Mazzola người Parma hoàn thành tác phẩm này'."},
  {"code": "C4", "topic": "Chiếc cổ thiên nga", "source": W + "; " + WI,
   "keywords": ["cổ dài", "cổ thiên nga", "thanh lịch", "kéo dài", "tỉ lệ"],
   "trigger_condition": "Hỏi vì sao cổ Đức Mẹ dài",
   "content": "Tranh được gọi là 'Đức Mẹ cổ dài' vì họa sĩ, muốn Đức Mẹ trông thật duyên dáng, thanh lịch, đã cho bà một chiếc cổ như cổ thiên nga. Không chỉ cổ: ngón tay bà, chân của thiên thần bên trái và cả thân hình Đức Mẹ, lớn gần gấp đôi các thiên thần, đều bị kéo dài. Đó là cách làm đẹp có chủ ý, cho dáng người vẻ tinh tế, cầu kỳ."},
  {"code": "C5", "topic": "Cổ như cây cột", "source": WI + "; " + U, "certainty": "contested",
   "keywords": ["cây cột", "collum tuum", "diễm ca", "thánh ca", "vô nhiễm"],
   "trigger_condition": "Hỏi cây cột bên phải có ý nghĩa gì",
   "content": "Cây cột cạnh Đức Mẹ có thể gợi tới câu thánh ca 'Collum tuum ut columna' (cổ em như một cây cột), lấy từ sách Diễm ca trong Kinh Thánh; câu ấy cũng giải thích vì sao chiếc cổ được nhấn mạnh. Cột còn là biểu tượng của sự Vô Nhiễm Nguyên Tội. Các nhà nghiên cứu đưa ra nhiều cách đọc khác nhau cho hàng cột."},
  {"code": "C6", "topic": "Hài Nhi chênh vênh", "source": W + "; " + WI,
   "keywords": ["hài nhi", "to lớn", "sắp rơi", "ngủ", "pietà", "michelangelo"],
   "trigger_condition": "Hỏi về Hài Nhi, vì sao em bé to vậy",
   "content": "Hài Nhi to khác thường, như một cậu bé khoảng sáu tuổi, nằm ngủ chênh vênh trên đùi mẹ như sắp tuột xuống. Tư thế mẹ con giống, nhưng đảo ngược, bức tượng Pietà của Michelangelo ở Vatican, nơi Đức Mẹ ôm xác Chúa; Đức Mẹ ở đây cũng đeo một dải băng chéo ngực như trong bức tượng. Giấc ngủ của Hài Nhi vì thế gợi trước cái chết của Chúa."},
  {"code": "C7", "topic": "Thiên thần và chiếc bình bạc", "source": W + "; " + WI,
   "keywords": ["chiếc bình", "bình bạc", "cây thánh giá", "phục chế", "antea", "thiên thần"],
   "trigger_condition": "Hỏi về các thiên thần, chiếc bình bạc",
   "content": "Sáu thiên thần chen chúc trong góc trái để nhìn Hài Nhi; đầu của thiên thần thứ sáu chưa vẽ xong, nằm ngay dưới khuỷu tay Đức Mẹ. Thiên thần đứng trước ôm một chiếc bình bạc, trên đó phản chiếu mờ mờ một cây thánh giá, gợi trước cuộc Khổ nạn. Sau lần phục chế gần đây, thiên thần ở giữa hàng dưới lại nhìn vào chiếc bình thay vì nhìn Hài Nhi. Thiên thần nhìn thẳng ra người xem giống bức chân dung 'Antea' của Parmigianino."},
  {"code": "C8", "topic": "Người tí hon dưới hàng cột", "source": W + "; " + WI, "certainty": "contested",
   "keywords": ["người tí hon", "nhà tiên tri", "thánh giêrônimô", "cuộn giấy", "đầu gối"],
   "trigger_condition": "Hỏi người nhỏ xíu bên phải là ai",
   "content": "Ở góc dưới bên phải, một người đàn ông gầy gò đang mở cuộn giấy, nhỏ đến mức 'hầu như không cao tới đầu gối Đức Mẹ'. Người ta thường cho đó là Thánh Giêrônimô, vị thánh mà người đặt vẽ yêu cầu có mặt; cũng có ý kiến cho là một nhà tiên tri. Bên cạnh ông đáng lẽ còn một người nữa, có lẽ là Thánh Phanxicô, nhưng họa sĩ mới kịp vẽ một bàn chân."},
  {"code": "C9", "topic": "Cố ý phá cân đối", "source": W,
   "keywords": ["gombrich", "phá cân đối", "bất đối xứng", "hiện đại", "kiểu cách", "mannerism"],
   "trigger_condition": "Hỏi về bố cục lệch, vì sao không cân đối, Mannerism là gì",
   "content": "Nhà sử học nghệ thuật E. H. Gombrich viết: thay vì xếp người cân đều hai bên Đức Mẹ, họa sĩ dồn cả đám thiên thần vào một góc hẹp, và để trống bên kia cho thấy nhà tiên tri nhỏ xíu. 'Nếu đây là điên rồ thì nó có phương pháp': Parmigianino muốn chứng tỏ sự hài hòa cổ điển không phải lời giải duy nhất. Theo Gombrich, ông và các họa sĩ cùng thời cố tìm cái mới lạ có lẽ là những nghệ sĩ 'hiện đại' đầu tiên."},
  {"code": "C10", "topic": "Bàn chân bước ra khỏi tranh, và hành trình của bức tranh", "source": W + "; " + U,
   "keywords": ["bàn chân", "chiếc gối", "ra khỏi tranh", "medici", "napoleon", "marfan"],
   "trigger_condition": "Hỏi về bàn chân Đức Mẹ, bức tranh đến Florence thế nào",
   "content": "Bàn chân phải của Đức Mẹ đặt trên những chiếc gối sát mép tranh, nhưng như chìa ra ngoài, sang phía người xem, phá vỡ khung tranh. Năm 1698, Đại thân vương Ferdinando de' Medici mua tranh về Florence; năm 1799 quân Napoléon mang nó sang Paris, đến 1815 mới trả lại; từ 1948 tranh ở Uffizi. Một nhà khoa học y học còn đoán người mẫu có bàn tay, ngón tay dài như mắc hội chứng Marfan."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao cổ Đức Mẹ dài vậy?",
                     "Người tí hon bên phải là ai?", "Vì sao tranh chưa vẽ xong?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: Đức Mẹ cao lớn với chiếc cổ dài, Hài Nhi ngủ trên đùi, các thiên thần chen chúc bên trái, hàng cột trắng và một người nhỏ xíu bên phải. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Thanh lịch", "Bạn cảm được vẻ thanh lịch, kiêu sa.", q("Q1.1_A")),
   ("Kỳ lạ", "Bạn thấy có gì đó kỳ lạ, không bình thường.", q("Q1.1_B")),
   ("Lệch lạc", "Bạn thấy bức tranh như bị lệch.", q("Q1.1_C")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng của người mẹ.", q("Q1.1_D")),
   ("Mơ màng", "Bạn thấy như một giấc mơ.", q("Q1.1_E")),
   ("Bất an", "Bạn thấy hơi bất an.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Vẻ thanh lịch ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Chiếc cổ cong", "Bạn thấy nó ở chiếc cổ cong của Đức Mẹ.", b("BRANCH_2A")),
   ("Ngón tay thon", "Bạn thấy nó ở những ngón tay thon dài.", b("BRANCH_2A")),
   ("Đôi chân thiên thần", "Bạn thấy nó ở đôi chân dài của thiên thần bên trái.", b("BRANCH_2C")),
   ("Cây cột trắng", "Bạn thấy nó ở cây cột trắng cao vút.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem vẻ thanh lịch ấy được làm nên từ gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Điều kỳ lạ ấy nằm ở đâu, theo bạn?", [
   ("Cổ quá dài", "Bạn thấy nó ở chiếc cổ quá dài.", b("BRANCH_2A")),
   ("Em bé quá to", "Bạn thấy nó ở em bé to như cậu bé lớn.", b("BRANCH_2B")),
   ("Người tí hon", "Bạn thấy nó ở người đàn ông nhỏ xíu bên phải.", b("BRANCH_2D")),
   ("Tỉ lệ khắp tranh", "Bạn thấy nó ở tỉ lệ người khắp tranh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần từng điều kỳ lạ ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác lệch ấy đến từ đâu, theo bạn?", [
   ("Góc trái chật kín", "Bạn thấy góc trái chật kín người.", b("BRANCH_2C")),
   ("Bên phải trống", "Bạn thấy bên phải trống trải.", b("BRANCH_2D")),
   ("Em bé sắp tuột", "Bạn thấy em bé như sắp tuột khỏi đùi mẹ.", b("BRANCH_2B")),
   ("Hai bên không đều", "Bạn thấy hai bên tranh không đều nhau.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự lệch ấy có phải là cố ý không nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự dịu dàng ấy hiện ra ở đâu, theo bạn?", [
   ("Ánh mắt nhìn xuống", "Bạn thấy nó ở ánh mắt Đức Mẹ nhìn xuống.", b("BRANCH_2A")),
   ("Giấc ngủ say", "Bạn thấy nó ở giấc ngủ say của em bé.", b("BRANCH_2B")),
   ("Bàn tay trên ngực", "Bạn thấy nó ở bàn tay đặt nhẹ lên ngực.", b("BRANCH_2A")),
   ("Các thiên thần ngắm", "Bạn thấy nó ở các thiên thần chăm chú ngắm em bé.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm nơi sự dịu dàng ấy tỏa ra nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác mơ màng ấy đến từ đâu, theo bạn?", [
   ("Màu áo óng ánh", "Bạn thấy nó ở màu áo óng ánh như kim loại.", b("BRANCH_2E"), CL),
   ("Bầu trời bên phải", "Bạn thấy nó ở bầu trời và hàng cột xa xa.", b("BRANCH_2D")),
   ("Gương mặt nhìn xuống", "Bạn thấy nó ở gương mặt mơ màng của Đức Mẹ.", b("BRANCH_2A")),
   ("Gương mặt thiên thần", "Bạn thấy nó ở những gương mặt thiên thần.", b("BRANCH_2C")),
 ], fb="Mình cùng lần theo giấc mơ ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự bất an ấy hiện ra ở đâu, theo bạn?", [
   ("Em bé chênh vênh", "Bạn thấy nó ở em bé nằm chênh vênh.", b("BRANCH_2B")),
   ("Chiếc bình bạc", "Bạn thấy nó ở chiếc bình bạc trong tay thiên thần.", b("BRANCH_2C")),
   ("Khoảng trống bên phải", "Bạn thấy nó ở khoảng trống bên phải.", b("BRANCH_2D")),
   ("Không gian khó hiểu", "Bạn thấy nó ở không gian khó hiểu, không rõ xa gần.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nơi sự bất an ấy bắt đầu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đức Mẹ", "Bạn chọn Đức Mẹ và chiếc cổ dài, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Hài Nhi", "Bạn chọn Hài Nhi đang ngủ, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Thiên thần", "Bạn chọn các thiên thần bên trái, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Hàng cột", "Bạn chọn hàng cột và người tí hon, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cả cách sắp xếp và màu sắc nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn Đức Mẹ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chiếc cổ dài", "Bạn để ý chiếc cổ dài cong xuống.", q("Q2A.2_A")),
   ("Mái tóc cài ngọc", "Bạn để ý mái tóc vàng cài ngọc trai.", q("Q2A.2_A")),
   ("Ngón tay thon", "Bạn để ý những ngón tay thon dài đặt trên ngực.", q("Q2A.2_B")),
   ("Thân hình cao lớn", "Bạn để ý thân hình cao lớn của bà.", q("Q2A.2_C")),
 ], fb="Đức Mẹ là trung tâm và cũng là người kỳ lạ nhất trong tranh."),
 "Q2A.2_A": Q("Mình đã phóng to Đức Mẹ rồi đó: gương mặt nhỏ, mắt nhìn xuống, mái tóc vàng cài một chuỗi ngọc trai; chiếc cổ dài cong xuống bờ vai, tay đặt lên ngực. Bạn thấy chiếc cổ ấy thế nào?", [
   ("Duyên dáng", "Bạn thấy duyên dáng.", None),
   ("Như thiên nga", "Bạn thấy như cổ thiên nga.", None),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu vì dài quá.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so chiều dài cổ với khuôn mặt nhé.", None),
 ], fb="Họa sĩ cố ý kéo dài cổ để Đức Mẹ trông thanh lịch như thiên nga.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao cổ Đức Mẹ dài", "C4")),
 "Q2A.3_A": Q("Bạn nghĩ người mẫu thật có chiếc cổ dài như vậy, hay họa sĩ tự kéo dài ra?", [
   ("Họa sĩ kéo dài", "Bạn nghĩ họa sĩ tự kéo dài.", None),
   ("Người mẫu thật", "Bạn nghĩ có một người mẫu thật như vậy.", None),
   ("Mình không chắc", "Không chắc cũng không sao, đây là câu hỏi người ta vẫn bàn.", None),
 ], fb="Phần lớn ý kiến cho rằng đó là sự kéo dài có chủ ý.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu Đức Mẹ có thể nói một câu với người đứng trước tranh, bạn nghĩ đó sẽ là câu gì?", [
   ("Con tôi đang ngủ", "Bạn nghe bà khẽ nhắc con đang ngủ.", None),
   ("Hãy nhìn kỹ", "Bạn nghe bà mời người xem nhìn kỹ.", None),
   ("Đừng sợ", "Bạn nghe bà trấn an.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ánh mắt bà có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Ngón tay Đức Mẹ thon, dài, uốn nhẹ trên ngực. Bạn thấy bàn tay ấy thế nào?", [
   ("Như múa", "Bạn thấy như đang múa.", None),
   ("Quý phái", "Bạn thấy quý phái.", None),
   ("Không thật", "Bạn thấy không thật lắm.", None),
 ], fb="Không chỉ cổ: ngón tay, thân hình bà đều được kéo dài.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Có nhà khoa học còn đoán người mẫu mắc một bệnh làm ngón tay dài. Bạn thấy cách giải thích ấy thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Hơi quá", "Bạn thấy hơi quá, họa sĩ cố ý mà.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đó chỉ là một giả thuyết.", None),
 ], fb="Một bác sĩ người Ý từng đoán người mẫu mắc hội chứng Marfan.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về ngón tay dài", "C10")),
 "Q2A.2_C": Q("Đức Mẹ lớn gần gấp đôi các thiên thần bên cạnh. Bạn thấy bà trong tranh thế nào?", [
   ("Như nữ hoàng", "Bạn thấy bà như một nữ hoàng.", None),
   ("Như pho tượng", "Bạn thấy bà như một pho tượng.", None),
   ("Xa cách", "Bạn thấy bà xa cách.", None),
 ], fb="Kích thước khác thường làm Đức Mẹ vượt lên mọi người.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bà ngồi mà không thấy rõ ghế ngồi. Bạn có tìm thấy bà ngồi trên gì không?", [
   ("Không thấy", "Bạn không thấy ghế đâu.", None),
   ("Như lơ lửng", "Bạn thấy bà như lơ lửng.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn dưới tà áo bà nhé.", None),
 ], fb="Bà ngồi trên một chiếc ghế không nhìn thấy.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn Hài Nhi trên đùi Đức Mẹ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Em bé to", "Bạn để ý em bé to như một cậu bé lớn.", q("Q2B.2_A")),
   ("Ngủ say", "Bạn để ý em đang ngủ say.", q("Q2B.2_A")),
   ("Sắp tuột", "Bạn để ý em nằm như sắp tuột khỏi đùi mẹ.", q("Q2B.2_B")),
   ("Tay buông thõng", "Bạn để ý cánh tay buông thõng.", q("Q2B.2_C")),
 ], fb="Hài Nhi nằm ngay giữa bức tranh."),
 "Q2B.2_A": Q("Mình đã phóng to Hài Nhi rồi đó: Hài Nhi to lớn nằm ngửa ngủ say trên tấm áo xanh, một tay buông thõng, chân dang ra, đầu ngả vào ngực mẹ. Bạn thấy em bé thế nào?", [
   ("Bình yên", "Bạn thấy em bình yên.", None),
   ("Nặng nề", "Bạn thấy em nặng nề.", None),
   ("Quá lớn", "Bạn thấy em lớn quá so với một em bé.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so em với bàn tay mẹ nhé.", None),
 ], fb="Hài Nhi to như cậu bé sáu tuổi.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi vì sao em bé to vậy", "C6")),
 "Q2B.3_A": Q("Một em bé quá lớn, lại ngủ say, nằm vắt ngang lòng mẹ. Bạn có thấy dáng ấy giống một hình ảnh quen thuộc nào không?", [
   ("Giống mẹ ôm con", "Bạn thấy giống mẹ ôm con bình thường.", None),
   ("Giống cảnh ôm xác", "Bạn thấy giống cảnh mẹ ôm xác con.", None),
   ("Mình không nghĩ ra", "Không nghĩ ra cũng không sao, mình kể thêm nhé.", None),
 ], fb="Tư thế ấy giống, nhưng đảo ngược, bức tượng Pietà của Michelangelo.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi Hài Nhi giống tượng Pietà", "C6")),
 "Q2B.4_A": Q("Nếu Hài Nhi đang mơ, bạn nghĩ em mơ thấy gì?", [
   ("Một điều êm đềm", "Bạn nghĩ em mơ một điều êm đềm.", None),
   ("Tương lai của mình", "Bạn nghĩ em mơ thấy tương lai.", None),
   ("Các thiên thần", "Bạn nghĩ em mơ thấy các thiên thần.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, giấc ngủ ấy cứ để nguyên là bí mật.", None),
 ], fb="Giấc ngủ của Hài Nhi có thể gợi trước một giấc ngủ khác.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Em bé nằm chênh vênh, đầu một phía, chân một phía, như sắp tuột xuống. Bạn cảm thấy thế nào?", [
   ("Lo lắng", "Bạn thấy lo lắng.", None),
   ("Muốn đỡ em", "Bạn muốn đưa tay đỡ em.", None),
   ("Không để ý", "Bạn không thấy em sắp rơi.", None),
 ], fb="Sự chênh vênh làm người xem không yên.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Đức Mẹ không ôm chặt con, tay bà đặt trên ngực mình. Bạn thấy điều đó thế nào?", [
   ("Lạ", "Bạn thấy lạ.", None),
   ("Bà tin con không rơi", "Bạn thấy bà tin con không rơi.", None),
   ("Bà như xa cách", "Bạn thấy bà như xa cách với con.", None),
 ], fb="Mẹ và con ở đây như hai pho tượng hơn là một cái ôm.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Cánh tay Hài Nhi buông thõng xuống. Bạn thấy cánh tay ấy gợi điều gì?", [
   ("Giấc ngủ sâu", "Bạn thấy nó gợi giấc ngủ sâu.", None),
   ("Sự mệt mỏi", "Bạn thấy nó gợi sự mệt mỏi.", None),
   ("Một điều buồn", "Bạn thấy nó gợi điều gì đó buồn.", None),
 ], fb="Cánh tay buông thõng thường gặp trong những cảnh than khóc Chúa.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Đức Mẹ đeo một dải băng chéo ngực, giống bức tượng Pietà của Michelangelo. Bạn thấy chi tiết ấy nói gì?", [
   ("Một lời nhắc", "Bạn thấy đó là một lời nhắc kín đáo.", None),
   ("Chỉ là trang phục", "Bạn thấy đó chỉ là trang phục.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn đường chéo trên ngực Đức Mẹ nhé.", None),
 ], fb="Giấc ngủ của con gợi trước cái chết của Chúa.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về dải băng chéo ngực", "C6")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn các thiên thần bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt chen chúc", "Bạn để ý những gương mặt chen chúc.", q("Q2C.2_A")),
   ("Người nhìn ra", "Bạn để ý một thiên thần nhìn thẳng ra ngoài.", q("Q2C.2_A")),
   ("Chiếc bình bạc", "Bạn để ý chiếc bình bạc lớn.", q("Q2C.2_B")),
   ("Đôi chân dài", "Bạn để ý đôi chân dài của thiên thần đứng trước.", q("Q2C.2_C")),
 ], fb="Các thiên thần dồn cả vào một góc hẹp."),
 "Q2C.2_A": Q("Mình đã phóng to các thiên thần rồi đó: năm gương mặt trẻ chen sát nhau; một người tóc xoăn vàng nghiêng nhìn sang, một người con gái nhìn thẳng ra phía người xem. Bạn thấy họ thế nào?", [
   ("Tò mò", "Bạn thấy họ tò mò.", None),
   ("Như đám đông", "Bạn thấy họ như một đám đông chen lấn.", None),
   ("Không giống thiên thần", "Bạn thấy họ giống những người trẻ hơn là thiên thần.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm xem có ai có cánh không nhé.", None),
 ], fb="Có người còn hỏi đó là thiên thần hay những chàng trai, cô gái trẻ.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi về các thiên thần", "C7")),
 "Q2C.3_A": Q("Thiên thần nhìn thẳng ra người xem giống một bức chân dung khác của họa sĩ. Bạn thấy ánh nhìn ấy làm gì?", [
   ("Kéo mình vào", "Bạn thấy nó kéo mình vào tranh.", None),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu như bị nhìn.", None),
   ("Mình không để ý", "Không để ý cũng không sao, bạn thử tìm gương mặt nhìn ra nhé.", None),
 ], fb="Thiên thần ấy giống bức chân dung 'Antea' của Parmigianino.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn là một thiên thần trong góc chật ấy, bạn muốn làm gì?", [
   ("Chen lên nhìn", "Bạn muốn chen lên nhìn em bé.", None),
   ("Ra chỗ rộng", "Bạn muốn ra chỗ rộng bên phải.", None),
   ("Đứng yên ngắm", "Bạn muốn đứng yên ngắm.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng chỗ đứng ấy là đủ.", None),
 ], fb="Đặt mình vào đám đông là cách cảm được sự chật chội.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Thiên thần đứng trước ôm một chiếc bình bạc lớn. Nhìn kỹ mặt bình, bạn thấy gì?", [
   ("Ánh phản chiếu", "Bạn thấy ánh phản chiếu.", None),
   ("Một cây thánh giá", "Bạn thấy hình một cây thánh giá mờ.", None),
   ("Mình không nhìn thấy", "Không sao, hình ấy rất mờ; bạn thử nhìn mặt bình sáng nhất nhé.", None),
 ], fb="Trên bình phản chiếu mờ một cây thánh giá.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi chiếc bình bạc có gì", "C7")),
 "Q2C.3_B": Q("Cây thánh giá trên bình gợi trước cái chết của Chúa, khi em bé còn đang ngủ. Bạn thấy chi tiết ấy thế nào?", [
   ("Buồn", "Bạn thấy buồn.", None),
   ("Thông minh", "Bạn thấy rất khéo.", None),
   ("Khó thấy", "Bạn thấy nó quá khó thấy.", None),
 ], fb="Sau lần phục chế, một thiên thần giờ nhìn vào chiếc bình thay vì nhìn Hài Nhi.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Thiên thần đứng trước có đôi chân rất dài, gần như chạm mép dưới tranh. Bạn thấy đôi chân ấy thế nào?", [
   ("Duyên dáng", "Bạn thấy duyên dáng.", None),
   ("Như người mẫu", "Bạn thấy như một người mẫu.", None),
   ("Quá dài", "Bạn thấy dài quá mức.", None),
 ], fb="Chân thiên thần cũng bị kéo dài như cổ Đức Mẹ.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Hình chiếc bình và hình đôi chân thiên thần khá giống nhau. Bạn có nhận ra không?", [
   ("Có, giống thật", "Bạn nhận ra.", None),
   ("Không nhận ra", "Không sao, bạn thử so dáng chiếc bình với đôi chân nhé.", None),
   ("Một trò chơi hình", "Bạn thấy họa sĩ như chơi trò lặp hình.", None),
 ], fb="Những sự lặp hình như vậy dành cho người xem tinh ý.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn sang bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người tí hon", "Bạn để ý người đàn ông nhỏ xíu dưới hàng cột.", q("Q2D.2_A")),
   ("Cuộn giấy", "Bạn để ý cuộn giấy người ấy đang mở.", q("Q2D.2_A")),
   ("Cây cột cao", "Bạn để ý cây cột trắng cao vút.", q("Q2D.2_B")),
   ("Khoảng trống", "Bạn để ý khoảng trống rộng bên phải.", q("Q2D.2_C")),
 ], fb="Bên phải gần như trống, trái hẳn bên trái chật kín."),
 "Q2D.2_A": Q("Mình đã phóng to dưới hàng cột rồi đó: một người đàn ông hói, gầy gò, quấn tấm vải, giơ tay mở một cuộn giấy dài, đứng dưới chân cột trước những bậc đá. Bạn thấy ông thế nào?", [
   ("Cô độc", "Bạn thấy ông cô độc.", None),
   ("Như đang giảng", "Bạn thấy ông như đang giảng giải.", None),
   ("Lạc lõng", "Bạn thấy ông lạc lõng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so ông với đầu gối Đức Mẹ nhé.", None),
 ], fb="Ông nhỏ đến mức hầu như không cao tới đầu gối Đức Mẹ.", d=q("Q2D.3_A"),
    **trig("Người dùng hỏi người tí hon là ai", "C8")),
 "Q2D.3_A": Q("Người ta thường cho ông là Thánh Giêrônimô, vị thánh mà người đặt vẽ yêu cầu có mặt. Bạn thấy họa sĩ cho ông một chỗ thế nào?", [
   ("Quá nhỏ", "Bạn thấy chỗ ấy quá nhỏ cho một vị thánh.", None),
   ("Khéo léo", "Bạn thấy khéo léo: có mặt mà không chiếm chỗ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, có người còn cho ông là một nhà tiên tri.", None),
 ], fb="Có ý kiến khác cho rằng ông là một nhà tiên tri.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu ông đọc to cuộn giấy, bạn nghĩ trên đó viết gì?", [
   ("Một lời tiên tri", "Bạn nghĩ đó là một lời tiên tri.", None),
   ("Một câu thánh ca", "Bạn nghĩ đó là một câu thánh ca.", None),
   ("Một tờ hợp đồng", "Bạn đùa rằng đó là hợp đồng vẽ tranh quá hạn.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cuộn giấy cứ để nguyên là bí mật.", None),
 ], fb="Tưởng tượng lời trên cuộn giấy là cách bước vào câu chuyện.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Hàng cột trắng cao vút, nhưng nhìn kỹ thì phía trên chỉ có một cây được vẽ trọn. Bạn thấy điều đó thế nào?", [
   ("Như chưa xong", "Bạn thấy như chưa vẽ xong.", None),
   ("Như cố ý", "Bạn thấy như cố ý.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử đếm chân cột ở dưới và đỉnh cột ở trên nhé.", None),
 ], fb="Bức tranh thật sự còn dở dang khi họa sĩ mất.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi vì sao tranh chưa xong", "C3")),
 "Q2D.3_B": Q("Cây cột đứng cạnh Đức Mẹ, cao và thẳng như chiếc cổ của bà. Bạn có thấy hai hình ấy liên quan không?", [
   ("Có", "Bạn thấy chúng giống nhau.", None),
   ("Không", "Bạn thấy không liên quan.", None),
   ("Thú vị", "Bạn thấy đó là một ý thú vị.", None),
 ], fb="Một câu thánh ca nói: 'Cổ em như một cây cột'.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cây cột có ý nghĩa gì", "C5")),
 "Q2D.2_C": Q("Bên phải tranh để trống, chỉ có trời, cột và bậc đá. Bạn thấy khoảng trống ấy làm gì?", [
   ("Cho mắt nghỉ", "Bạn thấy nó cho mắt nghỉ.", None),
   ("Mở ra chiều sâu", "Bạn thấy nó mở ra một chiều sâu rất xa.", None),
   ("Làm tranh lệch", "Bạn thấy nó làm tranh lệch.", None),
 ], fb="Khoảng trống này là một lựa chọn có chủ ý.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Từ góc trái chật kín nhìn sang góc phải trống trải, mắt bạn đi một quãng rất xa. Bạn thấy quãng ấy dài hay ngắn?", [
   ("Rất xa", "Bạn thấy rất xa.", None),
   ("Khó đoán", "Bạn thấy khó đoán xa gần.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn từ thiên thần sang người tí hon nhé.", None),
 ], fb="Không gian ở đây khó đo, gần xa lẫn lộn.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy các nhân vật được xếp hai bên Đức Mẹ thế nào?", [
   ("Dồn về một bên", "Bạn thấy họ dồn về bên trái.", None),
   ("Cân đối", "Bạn thấy khá cân đối.", None),
   ("Như đổ nghiêng", "Bạn thấy cả tranh như đổ nghiêng.", None),
   ("Mình không chắc", "Không sao, bạn thử chia tranh làm đôi bằng một đường dọc nhé.", None),
 ], fb="Họa sĩ cố ý không xếp người cân đều hai bên.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục lệch", "C9")),
 "Q2E.2": Q("Có nhà sử học nói: 'nếu đây là điên rồ thì nó có phương pháp'. Bạn có đồng ý rằng sự lệch lạc này là có chủ ý không?", [
   ("Đồng ý", "Bạn đồng ý, mọi thứ đều cố ý.", None),
   ("Không chắc", "Bạn chưa chắc lắm.", None),
   ("Có lẽ là sai sót", "Bạn nghĩ có thể là sai sót.", None),
 ], fb="Gombrich cho rằng Parmigianino muốn chứng tỏ hài hòa không phải lời giải duy nhất.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng Đức Mẹ có chiếc cổ bình thường và em bé nhỏ như một em bé thật. Bạn thấy bức tranh khác đi thế nào?", [
   ("Bình thường hơn", "Bạn thấy bức tranh bình thường hơn.", None),
   ("Mất vẻ đặc biệt", "Bạn thấy nó mất đi vẻ đặc biệt.", None),
   ("Dễ chịu hơn", "Bạn thấy dễ chịu hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại chiếc cổ một lần nữa nhé.", None),
 ], fb="Sự kéo dài là thứ làm bức tranh trở nên đáng nhớ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi Mannerism là gì", "C9")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Thân em bé", "Bạn thấy thân em bé sáng nhất.", q("Q2E.3_A")),
   ("Áo Đức Mẹ", "Bạn thấy tà áo óng ánh của Đức Mẹ sáng nhất.", q("Q2E.3_B")),
   ("Cây cột trắng", "Bạn thấy cây cột trắng sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ở đây lạnh và trong như ánh trăng.", _light_entry=True),
 "Q2E.3_A": Q("Thân em bé trắng sáng, nổi lên giữa áo xanh của mẹ. Bạn thấy ánh sáng trên em thế nào?", [
   ("Như sứ", "Bạn thấy như làn da bằng sứ.", None),
   ("Như cẩm thạch", "Bạn thấy như cẩm thạch.", None),
   ("Ấm áp", "Bạn thấy ấm áp.", None),
 ], fb="Da thịt ở đây mịn như được tạc.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Áo Đức Mẹ óng ánh như kim loại, màu nhẹ và trong. Bạn thấy chất liệu ấy giống gì?", [
   ("Như lụa ướt", "Bạn thấy như lụa ướt.", None),
   ("Như bạc", "Bạn thấy như bạc.", None),
   ("Như khói", "Bạn thấy như khói mỏng.", None),
 ], fb="Màu sắc ở đây nhẹ, trong, có ánh như kim loại hiếm.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Cây cột trắng sáng bên phải, xa và lạnh. Bạn thấy nó dẫn mắt đi đâu?", [
   ("Lên trời", "Bạn thấy nó dẫn mắt lên trời.", None),
   ("Xuống người tí hon", "Bạn thấy nó dẫn mắt xuống người tí hon.", None),
   ("Mình chưa để ý", "Không sao, bạn thử đi theo cây cột từ trên xuống nhé.", None),
 ], fb="Cây cột nối bầu trời với nhà tiên tri tí hon.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to phía dưới cùng rồi đó: bàn chân trần của Đức Mẹ đặt trên chiếc gối xanh, bên dưới là chiếc gối đỏ lớn, sát mép dưới khung tranh. Bạn thấy bàn chân ấy ở trong hay ngoài tranh?", [
   ("Như chìa ra ngoài", "Bạn thấy nó như chìa ra ngoài, sang phía mình.", None),
   ("Ở trong tranh", "Bạn thấy nó vẫn ở trong tranh.", None),
   ("Rất gần mình", "Bạn thấy nó rất gần mình.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn những chiếc gối ở mép dưới nhé.", None),
 ], fb="Bàn chân như bước ra khỏi khung, sang phía người xem.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về bàn chân Đức Mẹ", "C10")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đức Mẹ nhìn xuống, nhưng tay không ôm con. Bạn thấy mẹ và con gắn với nhau thế nào?",
   "Nếu Đức Mẹ ôm chặt con trong tay, bạn nghĩ cảm giác chênh vênh có còn không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Hài Nhi ngủ, còn thiên thần ôm chiếc bình có cây thánh giá. Bạn thấy hai chi tiết ấy nói chung một điều gì?",
   "Nếu không có chiếc bình, bạn có còn nghĩ tới điều buồn khi nhìn em bé ngủ không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Bên trái chật kín thiên thần, bên phải chỉ một người tí hon. Bạn thấy hai góc ấy đặt cạnh nhau thế nào?",
   "Nếu các thiên thần đứng rải ra cả hai bên, bạn nghĩ bức tranh có còn lạ không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Chiếc cổ dài và cây cột cao đứng cạnh nhau. Bạn thấy họa sĩ nối chúng với nhau thế nào?",
   "Nếu bỏ cây cột đi, bạn nghĩ chiếc cổ có còn nổi bật như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Cổ, ngón tay, thân hình Đức Mẹ đều kéo dài. Bạn thấy sự kéo dài ấy làm cả bức tranh thế nào?",
   "Nếu chỉ kéo dài chiếc cổ mà không kéo dài gì khác, bạn nghĩ Đức Mẹ trông ra sao?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Hàng cột còn dở dang, người tí hon rất xa. Bạn thấy góc phải làm bức tranh thêm bí ẩn thế nào?",
   "Nếu góc phải được vẽ xong đầy đủ, bạn nghĩ bức tranh có còn để lại câu hỏi không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Thanh lịch", "Bạn thấy vẻ thanh lịch.", q("Q3A.2_A")),
   ("Bất an", "Bạn thấy sự bất an.", q("Q3A.2_B")),
   ("Huyền bí", "Bạn thấy sự huyền bí.", q("Q3A.2_C")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy thanh lịch, bất an, huyền bí cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Vẻ thanh lịch hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở chiếc cổ", "Bạn thấy nó ở chiếc cổ.", None),
   ("Ở những bàn tay", "Bạn thấy nó ở những bàn tay.", None),
   ("Ở màu áo", "Bạn thấy nó ở màu áo óng ánh.", None),
 ], fb="Thanh lịch là mục đích của sự kéo dài.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bất an ấy làm bạn cảm thấy thế nào?", [
   ("Không yên", "Bạn thấy không yên.", None),
   ("Tò mò", "Bạn tò mò muốn hiểu.", None),
   ("Hơi lạnh", "Bạn thấy hơi lạnh người.", None),
 ], fb="Bất an đến từ nhiều thứ không như mình chờ đợi.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm cảm giác bất an rõ hơn. Đó là chi tiết nào?", [
   ("Em bé sắp tuột", "Bạn chọn em bé nằm chênh vênh.", q("Q3A.4")),
   ("Cây thánh giá trên bình", "Bạn chọn cây thánh giá mờ trên chiếc bình.", q("Q3A.4")),
   ("Tỉ lệ lệch lạc", "Bạn chọn những tỉ lệ lệch lạc; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự huyền bí hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở hàng cột", "Bạn thấy nó ở hàng cột dở dang.", None),
   ("Ở người tí hon", "Bạn thấy nó ở người tí hon với cuộn giấy.", None),
   ("Ở ánh nhìn thiên thần", "Bạn thấy nó ở thiên thần nhìn ra ngoài.", None),
 ], fb="Phần dở dang làm bức tranh thêm bí ẩn.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự dịu dàng đến từ đâu, theo bạn?", [
   ("Từ Đức Mẹ", "Bạn thấy nó từ ánh mắt Đức Mẹ.", None),
   ("Từ giấc ngủ em bé", "Bạn thấy nó từ giấc ngủ của em bé.", None),
   ("Từ màu sắc nhẹ", "Bạn thấy nó từ màu sắc nhẹ nhàng.", None),
 ], fb="Dịu dàng vẫn còn đó, dưới mọi sự kéo dài.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ chật đến trống", "Bạn thấy từ chật chội đến trống trải.", None),
   ("Từ gần đến xa", "Bạn thấy từ rất gần đến rất xa.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Bức tranh chia thành hai thế giới rất khác.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay về chiếc cổ nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Đẹp theo quy tắc hay phá quy tắc", "Bạn chọn nghĩ về hai kiểu đẹp.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bức tranh được làm cho một bàn thờ, để người ta cầu nguyện trước nó. Theo bạn, một Đức Mẹ kỳ lạ như vậy có hợp với việc cầu nguyện không?", [
   ("Hợp", "Bạn thấy hợp, vẻ đẹp khác thường làm bà thêm thiêng.", None),
   ("Không hợp lắm", "Bạn thấy không hợp lắm, quá cầu kỳ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Tranh được đặt lên bàn thờ ở Parma dù còn dở dang.", d=q("Q3A.6"),
    **trig("Người dùng hỏi ai đặt vẽ", "C2")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng để ý chiếc cổ dài.", None),
   ("Có lẽ khác", "Bạn nghĩ người thích sự cân đối sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý chiếc cổ, người để ý em bé, người để ý người tí hon.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trước bàn thờ, ngay dưới bàn chân Đức Mẹ đang như chìa ra khỏi tranh. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người cầu nguyện", "Bạn thấy mình như người đến cầu nguyện.", q("Q3B.2_A")),
   ("Như người ngắm tác phẩm", "Bạn thấy mình như người ngắm một tác phẩm lạ.", q("Q3B.2_B")),
   ("Như thiên thần thứ bảy", "Bạn thấy mình như một thiên thần nữa đứng chen vào.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn đến cầu nguyện, bạn sẽ nhìn vào đâu trước?", [
   ("Gương mặt Đức Mẹ", "Bạn sẽ nhìn gương mặt Đức Mẹ.", None),
   ("Em bé", "Bạn sẽ nhìn em bé.", None),
   ("Bàn chân gần mình", "Bạn sẽ nhìn bàn chân gần mình nhất.", None),
 ], fb="Bàn chân gần người xem như mời họ đến gần.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Người sành tranh thời ấy thích những trò chơi hình kín đáo. Bạn có thấy mình như đang giải một câu đố không?", [
   ("Có", "Bạn thấy đúng là đang giải đố.", None),
   ("Không", "Bạn chỉ thấy đang ngắm tranh.", None),
   ("Một chút", "Bạn thấy một chút.", None),
 ], fb="Gombrich nói tranh làm cho những người yêu nghệ thuật tinh tế.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn chen vào góc thiên thần, bạn sẽ đứng sau ai?", [
   ("Sau người ôm bình", "Bạn sẽ đứng sau người ôm chiếc bình.", None),
   ("Sau người nhìn ra", "Bạn sẽ đứng sau thiên thần nhìn ra.", None),
   ("Không chen được", "Bạn thấy không còn chỗ chen.", None),
 ], fb="Góc trái chật đến mức không còn chỗ cho ai.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người tí hon dưới hàng cột ngẩng lên nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Tôi ở xa quá", "Bạn nghe ông than mình ở xa quá.", None),
   ("Đọc giúp tôi", "Bạn nghe ông nhờ đọc cuộn giấy.", None),
   ("Mình không đoán được", "Một người nhỏ xíu như vậy thì khó nghe, có lẽ ông để người xem tự đoán.", None),
 ], fb="Cho một nhân vật nhỏ cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Bức tranh đã đi từ một nhà thờ ở Parma tới Florence, sang Paris, rồi về Uffizi. Bạn thấy nó thay đổi thế nào khi rời bàn thờ?", [
   ("Mất ánh nến", "Bạn thấy nó mất ánh nến nhà thờ.", None),
   ("Được nhiều người xem", "Bạn thấy nhiều người được ngắm hơn.", None),
   ("Thành tác phẩm nghệ thuật", "Bạn thấy nó thành một tác phẩm nghệ thuật hơn là tranh thờ.", None),
 ], fb="Chỗ đứng của bức tranh cũng là một phần ý nghĩa của nó.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bức tranh đến Florence thế nào", "C10")),
}

B3C = {
 "Q3C.1": Q("Thời Phục Hưng, vẻ đẹp thường là cân đối, tự nhiên. Bức tranh này lại kéo dài, dồn lệch, phá quy tắc. Bạn thấy kiểu đẹp nào hấp dẫn hơn?", [
   ("Đẹp cân đối", "Bạn thích vẻ đẹp cân đối hơn.", q("Q3C.2_A")),
   ("Đẹp phá quy tắc", "Bạn thích vẻ đẹp phá quy tắc hơn.", q("Q3C.2_B")),
   ("Mỗi kiểu một vẻ", "Bạn thấy mỗi kiểu có cái hay riêng.", q("Q3C.2_C")),
 ], fb="Gombrich gọi những họa sĩ như Parmigianino là những nghệ sĩ 'hiện đại' đầu tiên.",
    **trig("Người dùng hỏi Mannerism là gì", "C9")),
 "Q3C.2_A": Q("Nhớ lại một thứ bạn thấy đẹp chính vì nó khác thường. Bạn có thấy bức tranh này giống vậy không?", [
   ("Có, rất giống", "Bạn nhận ra cái khác thường cũng có thể đẹp.", None),
   ("Không, khác lắm", "Bạn thấy bức tranh này khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay thời trang, ảnh, hoạt hình cũng hay kéo dài dáng người cho đẹp. Bạn thấy bức tranh này giống điều đó không?", [
   ("Rất giống", "Bạn thấy rất giống.", None),
   ("Hơi giống", "Bạn thấy hơi giống.", None),
   ("Khác", "Bạn thấy khác.", None),
 ], fb="Câu hỏi về cái đẹp 'thật' hay cái đẹp 'tô vẽ' vẫn còn nguyên.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có người nói phá quy tắc chỉ hay khi người vẽ đã thật giỏi quy tắc. Bạn thấy sao?", [
   ("Đồng ý", "Bạn đồng ý.", None),
   ("Không cần", "Bạn thấy không cần thiết.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là câu hỏi lớn của nghệ thuật.", None),
 ], fb="Parmigianino được người thời ấy khen là vẽ 'như Raphael'.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như cuộc gặp giữa hai kiểu đẹp. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như cuộc gặp giữa vẻ đẹp cân đối và vẻ đẹp phá quy tắc. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó hiện đại hơn", "Bạn thấy bức tranh gần với thời mình hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại chiếc cổ", "Bạn muốn nhìn lại chiếc cổ, mình cùng quay về Đức Mẹ nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Vì sao chưa vẽ xong?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Chiếc cổ và cây cột?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Hài Nhi và tượng Pietà?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Thiên thần và chiếc bình?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Người tí hon là ai?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Vì sao cố ý lệch?", "", q("Q3D.2_G"), {"context": ["C9", "C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Họa sĩ hứa vẽ xong trong năm tháng, lấy cả ngôi nhà làm bảo đảm, nhưng kéo dài sáu năm. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó công phu hơn", "Bạn thấy bức tranh công phu hơn.", S4),
   ("Có, thấy họa sĩ cầu toàn", "Bạn thấy họa sĩ quá cầu toàn.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Câu chuyện của người vẽ cũng là một phần của bức tranh."),
 "Q3D.2_B": Q("Họa sĩ mất khi tranh còn dở; dòng chữ trên bậc đá đổ lỗi cho 'số phận nghiệt ngã'. Bạn có muốn nhìn lại hàng cột dở dang không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng sang góc phải nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Chiếc cổ thiên nga và câu thánh ca 'cổ em như cây cột'. Bạn có muốn nhìn lại Đức Mẹ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về chiếc cổ nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một câu thánh ca có thể giải thích một chiếc cổ."),
 "Q3D.2_D": Q("Hài Nhi ngủ trong tư thế giống, nhưng đảo ngược, tượng Pietà của Michelangelo. Bạn có muốn nhìn lại Hài Nhi không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Hài Nhi nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một giấc ngủ có thể báo trước một nỗi buồn."),
 "Q3D.2_E": Q("Chiếc bình bạc có bóng cây thánh giá; thiên thần nhìn ra giống chân dung 'Antea'; một đầu thiên thần còn dở dang. Bạn thấy chi tiết nào thú vị nhất?", [
   ("Cây thánh giá trên bình", "Bạn thấy cây thánh giá trên bình thú vị nhất.", None),
   ("Gương mặt như Antea", "Bạn thấy gương mặt giống Antea thú vị nhất.", None),
   ("Đầu thiên thần dở dang", "Bạn thấy đầu thiên thần dở dang thú vị nhất.", None),
 ], fb="Góc thiên thần chứa nhiều bí mật nhỏ.", d=S4),
 "Q3D.2_F": Q("Người tí hon thường được cho là Thánh Giêrônimô; bên cạnh ông chỉ có một bàn chân của người thứ hai chưa vẽ. Bạn thấy điều đó thế nào?", [
   ("Như một bí ẩn", "Bạn thấy như một bí ẩn.", S4),
   ("Tiếc", "Bạn thấy tiếc vì chưa vẽ xong.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là chỗ người ta vẫn bàn.", S4),
 ], fb="Một bàn chân lẻ loi kể lại câu chuyện dang dở."),
 "Q3D.2_G": Q("Gombrich nói sự lệch lạc này 'có phương pháp'; bàn chân Đức Mẹ còn như chìa ra khỏi khung tranh. Theo bạn, điều gì táo bạo nhất?", [
   ("Bố cục lệch", "Bạn thấy bố cục lệch táo bạo nhất.", S4),
   ("Chiếc cổ dài", "Bạn thấy chiếc cổ dài táo bạo nhất.", S4),
   ("Bàn chân ra khỏi tranh", "Bạn thấy bàn chân ra khỏi tranh táo bạo nhất.", S4),
 ], fb="Bức tranh phá quy tắc ở nhiều chỗ cùng lúc."),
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
   ("Qua mắt người đặt vẽ", "Bạn nhìn từ bà Tagliaferri: chờ mãi một bức tranh hứa năm tháng.", None),
   ("Qua mắt thiên thần ôm bình", "Bạn nhìn từ thiên thần: thấy cây thánh giá mà em bé chưa biết.", None),
   ("Qua mắt người tí hon", "Bạn nhìn từ dưới hàng cột: Đức Mẹ cao như một tòa tháp.", None),
   ("Qua mắt họa sĩ", "Bạn nhìn từ Parmigianino: một tác phẩm không kịp làm xong.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước chiếc cổ dài ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn chiếc cổ dài như thiên nga và những ngón tay thon của Đức Mẹ.",
  "Bạn đã để ý Hài Nhi to lớn ngủ say, nằm chênh vênh trên đùi mẹ.",
  "Bạn nhớ góc trái chật kín thiên thần, chiếc bình bạc có bóng cây thánh giá.",
  "Bạn đã nhìn hàng cột dở dang và người tí hon mở cuộn giấy dưới chân cột.",
  "Bạn nhớ bàn chân Đức Mẹ trên những chiếc gối, như bước ra khỏi khung tranh.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
