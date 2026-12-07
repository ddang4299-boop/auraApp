"""Kịch bản Socratic: Federico da Montefeltro và Battista Sforza (Piero della Francesca).
Chạy: python content/paintings/duke-and-duchess-of-urbino/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Diptych of Federico da Montefeltro and Battista Sforza"
WF = "Wikipedia (en): Federico da Montefeltro"
U = "Gallerie degli Uffizi: The Duke and Duchess of Urbino (Inv. 1890 nn. 1615, 3342)"
BRIEF = {
 "title_vi": "Federico da Montefeltro và Battista Sforza", "artist_vi": "Piero della Francesca", "painting_type": "portrait",
 "figure_terms": "Battista Sforza, Federico da Montefeltro và vùng đất phía sau họ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Battista Sforza", "short": "Battista",
   "keywords": ["battista", "người vợ", "da trắng", "trán cao", "tóc tết", "nhợt nhạt"]},
  {"id": "BRANCH_2B", "title": "Federico da Montefeltro", "short": "Federico",
   "keywords": ["federico", "người chồng", "sống mũi", "mũ đỏ", "da sạm", "nốt ruồi"]},
  {"id": "BRANCH_2C", "title": "Vùng đất Marche", "short": "Phong cảnh",
   "keywords": ["phong cảnh", "hồ nước", "thuyền buồm", "đồi núi", "marche", "chân trời"]},
  {"id": "BRANCH_2D", "title": "Ngọc trai và gấm", "short": "Trang sức",
   "keywords": ["trang sức", "ngọc trai", "cổ áo", "tay áo gấm", "đá quý", "trâm cài"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "vẻ điềm tĩnh, trang trọng, phảng phất nỗi buồn"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng giữa hai tấm tranh, giữa hai ánh nhìn"},
                 "BRANCH_3C": {"title": "Người sống và người đã khuất", "focus": "chân dung như cách giữ một người đã mất bên cạnh người còn sống"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": U + "; " + W,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "piero della francesca", "uffizi", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Piero della Francesca vẽ đôi chân dung bằng sơn dầu trên gỗ, khoảng năm 1473–1475. Mỗi tấm chỉ 47 × 33 cm. Đây là một trong những chân dung nổi tiếng nhất của thời Phục Hưng Ý. Hai tấm nay đặt chung một khung hiện đại ở Phòng trưng bày Uffizi, Florence."},
  {"code": "C2", "topic": "Cái tên gọi sai", "source": W,
   "keywords": ["công tước", "tên gọi", "gọi sai", "năm 1474", "nữ công tước"],
   "trigger_condition": "Hỏi vì sao gọi là công tước và nữ công tước",
   "content": "Bức tranh thường được gọi là 'Công tước và Nữ công tước xứ Urbino', kể cả trên trang của Uffizi, nhưng gọi vậy không đúng. Battista Sforza mất năm 1472, còn Federico đến năm 1474 mới được phong công tước, nên Battista chưa bao giờ mang tước nữ công tước."},
  {"code": "C3", "topic": "Hai người là ai", "source": U + "; " + W,
   "keywords": ["federico", "battista", "tướng đánh thuê", "condottiero", "urbino", "volterra"],
   "trigger_condition": "Hỏi hai người trong tranh là ai",
   "content": "Federico da Montefeltro (1422–1482) cai trị Urbino và là một trong những tướng đánh thuê lừng danh nhất Ý thời Phục Hưng; mùa hè năm 1472, Florence tổ chức lễ khải hoàn mừng ông chiếm Volterra cho nhà Medici. Battista Sforza (1446–1472) là vợ ông. Bà lâm bệnh khi chồng đi đánh trận và mất ít lâu sau khi ông trở về. Triều đình Urbino của họ trở thành một trung tâm văn hóa lớn của Ý."},
  {"code": "C4", "topic": "Vì sao vẽ nghiêng", "source": U,
   "keywords": ["chân dung nghiêng", "đồng tiền cổ", "huy chương", "giấu cảm xúc", "điềm tĩnh"],
   "trigger_condition": "Hỏi vì sao hai người quay mặt nghiêng",
   "content": "Theo truyền thống thế kỷ 14, lấy cảm hứng từ hình trên đồng tiền cổ, hai người được vẽ nghiêng. Góc nghiêng giữ đúng nét mặt và mọi chi tiết, nhưng không để lộ cảm xúc: hai người trông điềm tĩnh, không chút xao động. Họ quay mặt vào nhau, và dáng nghiêng làm họ thêm cao quý, xa cách, như đang nhìn xuống từ trên cao."},
  {"code": "C5", "topic": "Sống mũi gãy của Federico", "source": WF,
   "keywords": ["sống mũi", "mắt phải", "đấu thương", "vết thương", "mũi gãy"],
   "trigger_condition": "Hỏi vì sao mũi Federico gãy, mắt ông sao",
   "content": "Federico mất mắt phải trong một cuộc đấu thương. Sau tai nạn, ông cho các thầy thuốc cắt bỏ phần sống mũi bị thương cùng mí mắt. Vì vậy sống mũi ông trong tranh lõm sâu một khúc. Bức chân dung nghiêng chỉ cho thấy nửa mặt trái của ông."},
  {"code": "C6", "topic": "Da sạm và da trắng nhợt", "source": U,
   "keywords": ["màu da", "trắng nhợt", "da sạm", "tương phản", "cái chết sớm"],
   "trigger_condition": "Hỏi vì sao da Battista trắng nhợt",
   "content": "Sự tương phản giữa làn da màu đồng của Federico và làn da trắng nhợt của Battista rất rõ. Da trắng nhợt vừa theo chuẩn đẹp của phụ nữ thời Phục Hưng, vừa có thể ám chỉ cái chết sớm của bà năm 1472."},
  {"code": "C7", "topic": "Phong cảnh vùng Marche", "source": U + "; " + W,
   "keywords": ["phong cảnh", "marche", "vùng đất", "cai trị", "liền mạch", "nhìn từ trên cao"],
   "trigger_condition": "Hỏi phong cảnh phía sau là đâu",
   "content": "Phía sau hai người là vùng đồi núi liền một dải qua cả hai tấm tranh, chính là vùng Marche mà họ cai trị. Piero vẽ phong cảnh để cho thấy hai người là chủ và người cai trị vùng đất Urbino; ánh sáng và sự liền mạch của phong cảnh tạo chiều sâu nối hai tấm tranh."},
  {"code": "C8", "topic": "Phối cảnh Ý và lối vẽ Flanders", "source": U,
   "keywords": ["phối cảnh", "flanders", "tỉ mỉ", "sơn dầu", "chi tiết nhỏ"],
   "trigger_condition": "Hỏi về cách vẽ, kỹ thuật",
   "content": "Piero là khách quen của triều đình Montefeltro. Ở bức tranh này, ông kết hợp phép phối cảnh chặt chẽ học được ở Florence với lối vẽ tỉ mỉ, sáng trong như qua thấu kính của hội họa Flanders, đạt được một kết quả độc đáo."},
  {"code": "C9", "topic": "Mặt sau: hai cỗ xe khải hoàn", "source": W + "; " + U,
   "keywords": ["mặt sau", "xe khải hoàn", "kỳ lân", "ngựa trắng", "đức tính", "petrarca"],
   "trigger_condition": "Hỏi mặt sau tranh vẽ gì",
   "content": "Mặt sau hai tấm tranh vẽ hai vợ chồng ngồi trên xe khải hoàn kiểu La Mã, theo cảm hứng thơ 'Những cuộc khải hoàn' của Petrarca. Xe của Federico do ngựa trắng kéo, đi cùng bốn đức tính trụ: khôn ngoan, công bằng, can đảm, tiết độ. Xe của Battista do kỳ lân, biểu tượng của sự trong sạch, kéo, chở ba đức tính: đức tin, đức cậy, đức mến. Dòng chữ La-tinh bên dưới ca ngợi hai người. Vì có tranh ở mặt sau, hai tấm có lẽ từng gấp lại như một cuốn sách."},
  {"code": "C10", "topic": "Ai đặt vẽ?", "source": W, "certainty": "contested",
   "keywords": ["ai đặt vẽ", "đặt vẽ", "lorenzo de medici", "quà tặng", "an ủi"],
   "trigger_condition": "Hỏi ai đặt vẽ bức tranh",
   "content": "Người ta thường cho rằng chính Federico đặt vẽ, và nhà nghiên cứu James Banker tin Piero vẽ ngay sau khi Battista mất. Nhà nghiên cứu Michelle Marder Kamhi lại cho rằng dòng chữ quá đề cao chiến công của Federico, không hợp với một người chồng đang đau buồn; bà đoán người khác, có thể là Lorenzo de' Medici, đặt vẽ làm quà vừa mừng chiến thắng Volterra vừa an ủi ông."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao hai người quay mặt nghiêng?",
                     "Vì sao mũi Federico gãy?", "Mặt sau tranh vẽ gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: hai gương mặt nghiêng nhìn nhau, người phụ nữ da trắng bên trái, người đàn ông mũ đỏ bên phải, phía sau là đồi núi, sông hồ trải tới chân trời. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Trang trọng", "Bạn cảm được vẻ trang trọng.", q("Q1.1_A")),
   ("Lạnh lùng", "Bạn thấy hai người lạnh lùng, xa cách.", q("Q1.1_B")),
   ("Bình yên", "Bạn thấy một sự bình yên rộng lớn.", q("Q1.1_C")),
   ("Kỳ lạ", "Bạn thấy có gì đó kỳ lạ.", q("Q1.1_D")),
   ("Buồn", "Bạn thấy phảng phất nỗi buồn.", q("Q1.1_E")),
   ("Gắn bó", "Bạn thấy hai người gắn bó với nhau.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Vẻ trang trọng ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Mũ đỏ", "Bạn thấy nó ở chiếc mũ đỏ và áo đỏ.", b("BRANCH_2B")),
   ("Chuỗi ngọc trai", "Bạn thấy nó ở chuỗi ngọc trai và cổ áo đính đá.", b("BRANCH_2D")),
   ("Trán cao", "Bạn thấy nó ở vầng trán cao của người phụ nữ.", b("BRANCH_2A")),
   ("Dáng nghiêng như đồng tiền", "Bạn thấy nó ở dáng nghiêng như hình trên đồng tiền.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem vẻ trang trọng ấy được làm nên từ gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự lạnh lùng ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Da trắng", "Bạn thấy nó ở làn da trắng nhợt.", b("BRANCH_2A")),
   ("Ánh mắt nhìn thẳng", "Bạn thấy nó ở ánh mắt nhìn thẳng của người đàn ông.", b("BRANCH_2B")),
   ("Không ai cười", "Bạn thấy nó vì không ai cười.", b("BRANCH_2E"), CL),
   ("Khoảng trống giữa hai người", "Bạn thấy nó ở khoảng trống giữa hai tấm tranh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem sự xa cách ấy đến từ đâu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bình yên ấy đến từ đâu, theo bạn?", [
   ("Hồ nước", "Bạn thấy nó ở mặt hồ phẳng lặng.", b("BRANCH_2C")),
   ("Thuyền buồm", "Bạn thấy nó ở những chiếc thuyền nhỏ.", b("BRANCH_2C")),
   ("Bầu trời", "Bạn thấy nó ở bầu trời xanh nhạt.", b("BRANCH_2E"), CL),
   ("Gương mặt điềm tĩnh", "Bạn thấy nó ở gương mặt điềm tĩnh của hai người.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm nơi sự bình yên ấy tỏa ra nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Điều kỳ lạ ấy nằm ở đâu, theo bạn?", [
   ("Cái mũi", "Bạn thấy nó ở sống mũi gãy khúc của người đàn ông.", b("BRANCH_2B")),
   ("Mái tóc", "Bạn thấy nó ở mái tóc tết cầu kỳ.", b("BRANCH_2A")),
   ("Phong cảnh thấp", "Bạn thấy nó ở phong cảnh nằm thấp hẳn dưới vai.", b("BRANCH_2C")),
   ("Hai màu da", "Bạn thấy nó ở hai màu da quá khác nhau.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần từng điều kỳ lạ ấy nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Nỗi buồn ấy hiện ra ở đâu, theo bạn?", [
   ("Da trắng nhợt", "Bạn thấy nó ở làn da trắng nhợt của người vợ.", b("BRANCH_2A")),
   ("Đôi mắt chồng", "Bạn thấy nó ở đôi mắt người chồng.", b("BRANCH_2B")),
   ("Phong cảnh xa", "Bạn thấy nó ở phong cảnh mờ xa.", b("BRANCH_2C")),
   ("Hai người tách rời", "Bạn thấy nó ở việc hai người nằm ở hai tấm riêng.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nơi nỗi buồn ấy bắt đầu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự gắn bó ấy hiện ra ở đâu, theo bạn?", [
   ("Nhìn vào nhau", "Bạn thấy nó ở việc hai người nhìn vào nhau.", b("BRANCH_2E"), CL),
   ("Phong cảnh liền", "Bạn thấy nó ở phong cảnh liền một dải.", b("BRANCH_2C")),
   ("Trang phục hợp nhau", "Bạn thấy nó ở trang phục sang trọng như nhau.", b("BRANCH_2D")),
   ("Ánh mắt người chồng", "Bạn thấy nó ở ánh mắt chăm chú của người chồng.", b("BRANCH_2B")),
 ], fb="Mình cùng xem hai người được nối với nhau thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Battista", "Bạn chọn người phụ nữ bên trái, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Federico", "Bạn chọn người đàn ông bên phải, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Phong cảnh", "Bạn chọn vùng đất phía sau, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Trang sức", "Bạn chọn ngọc trai và áo gấm, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cả cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Da trắng", "Bạn để ý làn da trắng như sứ.", q("Q2A.2_A")),
   ("Trán cao", "Bạn để ý vầng trán cao, tóc kéo lên.", q("Q2A.2_A")),
   ("Mái tóc tết", "Bạn để ý mái tóc tết với dải băng trắng.", q("Q2A.2_B")),
   ("Vương miện nhỏ", "Bạn để ý vương miện nhỏ và trâm cài.", q("Q2A.2_C")),
 ], fb="Người phụ nữ là Battista Sforza, vợ của người đàn ông bên phải."),
 "Q2A.2_A": Q("Mình đã phóng to Battista rồi đó: gương mặt nghiêng trắng như sứ, trán cao, môi mím; tóc vàng tết thành từng cuộn với dải băng trắng, một trâm cài đá quý và vương miện nhỏ trên đỉnh đầu. Bạn thấy gương mặt ấy thế nào?", [
   ("Thanh tú", "Bạn thấy thanh tú.", None),
   ("Như tượng", "Bạn thấy như một pho tượng.", None),
   ("Mong manh", "Bạn thấy mong manh.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so màu da bà với da người chồng nhé.", None),
 ], fb="Làn da trắng nhợt là chuẩn đẹp thời ấy.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao da Battista trắng", "C6")),
 "Q2A.3_A": Q("Battista mất khi mới khoảng 26 tuổi, có lẽ trước khi bức tranh được vẽ. Biết vậy, bạn nhìn làn da trắng nhợt ấy khác đi không?", [
   ("Có, thấy buồn hơn", "Bạn thấy buồn hơn.", None),
   ("Có, như một kỷ niệm", "Bạn thấy bức chân dung như một kỷ niệm.", None),
   ("Không khác lắm", "Bạn thấy vẫn chỉ là chuẩn đẹp.", None),
 ], fb="Màu da nhợt có thể ám chỉ cái chết sớm của bà.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi Battista là ai", "C3")),
 "Q2A.4_A": Q("Nếu Battista có thể nói một câu với người chồng trước mặt, bạn nghĩ đó sẽ là câu gì?", [
   ("Em vẫn ở đây", "Bạn nghe bà nói mình vẫn ở đây.", None),
   ("Hãy giữ gìn vùng đất", "Bạn nghe bà dặn ông giữ gìn vùng đất.", None),
   ("Đừng buồn", "Bạn nghe bà an ủi ông.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, gương mặt bà có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Mái tóc vàng được tết thành từng cuộn, quấn dải băng trắng, kéo cao để lộ vầng trán. Bạn thấy kiểu tóc ấy thế nào?", [
   ("Cầu kỳ", "Bạn thấy cầu kỳ.", None),
   ("Sang trọng", "Bạn thấy sang trọng.", None),
   ("Lạ mắt", "Bạn thấy lạ mắt.", None),
 ], fb="Trán cao, tóc kéo lên là kiểu thời thượng của phụ nữ quý tộc thời ấy.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Mái tóc được vẽ tỉ mỉ đến từng sợi, từng nếp băng. Bạn thấy sự tỉ mỉ ấy cho biết gì về họa sĩ?", [
   ("Rất kiên nhẫn", "Bạn thấy họa sĩ rất kiên nhẫn.", None),
   ("Học từ nơi khác", "Bạn đoán họa sĩ học lối vẽ từ nơi khác.", None),
   ("Mình không chắc", "Không chắc cũng không sao, mình kể thêm nhé.", None),
 ], fb="Piero kết hợp phối cảnh Florence với lối vẽ tỉ mỉ của hội họa Flanders.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về cách vẽ", "C8")),
 "Q2A.2_C": Q("Trên đỉnh đầu bà có một vương miện nhỏ, bên tai là một trâm cài đá quý. Bạn thấy chúng nói gì về bà?", [
   ("Quyền quý", "Bạn thấy bà quyền quý.", None),
   ("Kín đáo", "Bạn thấy sự sang trọng kín đáo.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn trên đỉnh đầu và bên tai bà nhé.", None),
 ], fb="Trang sức nhỏ mà quý cho thấy địa vị của bà.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Dòng chữ ở mặt sau tranh khen bà 'giữ sự khiêm nhường trong lúc may mắn'. Bạn thấy lời khen ấy hợp với gương mặt bà không?", [
   ("Rất hợp", "Bạn thấy rất hợp.", None),
   ("Không hẳn", "Bạn thấy bà trông kiêu sa hơn là khiêm nhường.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mặt sau tranh còn nhiều điều thú vị.", None),
 ], fb="Lời khen bà gắn liền với chiến công của chồng.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi mặt sau tranh có gì", "C9")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người đàn ông bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Sống mũi gãy", "Bạn để ý sống mũi lõm sâu một khúc.", q("Q2B.2_A")),
   ("Mắt nhìn thẳng", "Bạn để ý đôi mắt nhìn thẳng sang trái.", q("Q2B.2_A")),
   ("Mũ đỏ", "Bạn để ý chiếc mũ đỏ và áo đỏ.", q("Q2B.2_B")),
   ("Da sạm", "Bạn để ý làn da sạm, có nốt ruồi.", q("Q2B.2_C")),
 ], fb="Người đàn ông là Federico da Montefeltro, người cai trị Urbino."),
 "Q2B.2_A": Q("Mình đã phóng to Federico rồi đó: gương mặt nghiêng da sạm, có mấy nốt ruồi, sống mũi lõm sâu một khúc, mắt nhìn thẳng sang trái, tóc đen xoăn dưới chiếc mũ đỏ. Bạn thấy gương mặt ấy thế nào?", [
   ("Cứng cỏi", "Bạn thấy cứng cỏi.", None),
   ("Từng trải", "Bạn thấy từng trải.", None),
   ("Không đẹp", "Bạn thấy không đẹp theo kiểu thông thường.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn đường sống mũi nhé.", None),
 ], fb="Họa sĩ không giấu những nét không hoàn hảo trên gương mặt ông.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Sống mũi lõm ấy là dấu vết của một tai nạn. Bạn đoán chuyện gì đã xảy ra?", [
   ("Bị thương khi đánh trận", "Bạn đoán ông bị thương khi đánh trận.", None),
   ("Một cuộc đấu", "Bạn đoán ông bị thương trong một cuộc đấu.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, mình kể thêm nhé.", None),
 ], fb="Federico mất mắt phải trong một cuộc đấu thương, rồi cho cắt bỏ phần sống mũi bị thương.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi vì sao mũi Federico gãy", "C5")),
 "Q2B.4_A": Q("Nếu Federico có thể nói một câu với người vợ trước mặt, bạn nghĩ đó sẽ là câu gì?", [
   ("Ta đã về", "Bạn nghe ông nói mình đã trở về.", None),
   ("Ta nhớ nàng", "Bạn nghe ông nói nhớ bà.", None),
   ("Vùng đất này là của chúng ta", "Bạn nghe ông nói về vùng đất của họ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ánh mắt ông có lẽ đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3C")),
 "Q2B.2_B": Q("Chiếc mũ đỏ cao và chiếc áo đỏ chiếm gần hết tấm tranh bên phải. Bạn thấy màu đỏ ấy thế nào?", [
   ("Quyền lực", "Bạn thấy màu của quyền lực.", None),
   ("Nổi bật", "Bạn thấy nó làm ông nổi bật giữa trời xanh.", None),
   ("Nặng nề", "Bạn thấy nặng nề.", None),
 ], fb="Màu đỏ đậm nổi hẳn lên trên nền trời và phong cảnh nhạt.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Áo và mũ được vẽ đơn giản, không hoa văn, trái hẳn bộ áo gấm của người vợ. Bạn thấy sự đơn giản ấy hợp với ông không?", [
   ("Hợp với một vị tướng", "Bạn thấy hợp với một vị tướng.", None),
   ("Như đồng phục", "Bạn thấy như một bộ đồng phục.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử so áo hai người nhé.", None),
 ], fb="Ông là một trong những tướng đánh thuê lừng danh nhất thời ấy.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi Federico là ai", "C3")),
 "Q2B.2_C": Q("Da Federico sạm màu đồng, có nốt ruồi, nếp nhăn ở cổ. Bạn thấy họa sĩ vẽ ông thật hay tô đẹp?", [
   ("Rất thật", "Bạn thấy rất thật.", None),
   ("Hơi tô đẹp", "Bạn thấy vẫn hơi được tô đẹp.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm những nốt ruồi trên má ông nhé.", None),
 ], fb="Những chi tiết nhỏ như nốt ruồi được vẽ tỉ mỉ theo lối Flanders.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Một người quyền lực chấp nhận để lộ khuyết điểm trên chân dung của mình. Bạn thấy điều đó nói gì về ông?", [
   ("Tự tin", "Bạn thấy ông rất tự tin.", None),
   ("Thật thà", "Bạn thấy ông thật thà.", None),
   ("Tự hào về vết thương", "Bạn thấy ông tự hào về dấu vết chiến trận.", None),
 ], fb="Gương mặt từng trải là một phần hình ảnh của ông.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn vùng đất phía sau hai người nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Hồ nước sáng", "Bạn để ý mặt hồ sáng uốn quanh đồi.", q("Q2C.2_A")),
   ("Thuyền buồm nhỏ", "Bạn để ý những chiếc thuyền buồm nhỏ.", q("Q2C.2_A")),
   ("Phong cảnh liền mạch", "Bạn để ý phong cảnh liền một dải qua hai tấm.", q("Q2C.2_B")),
   ("Dãy núi xa", "Bạn để ý dãy núi mờ xanh ở chân trời.", q("Q2C.2_C")),
 ], fb="Phong cảnh trải rộng sau lưng hai người."),
 "Q2C.2_A": Q("Mình đã phóng to phong cảnh rồi đó: một mặt hồ sáng uốn quanh những ngọn đồi, hai chiếc thuyền buồm nhỏ trôi trên mặt nước, xa xa là núi. Bạn thấy cảnh ấy thế nào?", [
   ("Yên bình", "Bạn thấy yên bình.", None),
   ("Rộng lớn", "Bạn thấy rộng lớn.", None),
   ("Như bản đồ", "Bạn thấy như một tấm bản đồ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử tìm hai chiếc thuyền nhé.", None),
 ], fb="Phong cảnh là vùng đất Marche mà hai người cai trị.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi phong cảnh phía sau là đâu", "C7")),
 "Q2C.3_A": Q("Phong cảnh nằm thấp dưới vai hai người, như được nhìn từ trên cao. Bạn thấy điều đó cho hai người vị trí thế nào?", [
   ("Như chủ vùng đất", "Bạn thấy họ như chủ của vùng đất.", None),
   ("Như người khổng lồ", "Bạn thấy họ to lớn như người khổng lồ.", None),
   ("Như đứng trên núi", "Bạn thấy họ như đứng trên đỉnh núi.", None),
 ], fb="Piero vẽ phong cảnh để cho thấy hai người là chủ và người cai trị vùng đất.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu bạn ngồi trên một chiếc thuyền nhỏ trên hồ, bạn sẽ thấy gì khi ngẩng lên?", [
   ("Hai gương mặt khổng lồ", "Bạn sẽ thấy hai gương mặt khổng lồ trên trời.", None),
   ("Núi và trời", "Bạn sẽ chỉ thấy núi và trời.", None),
   ("Lâu đài trên đồi", "Bạn sẽ thấy những lâu đài trên đồi.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào phong cảnh là cách bước vào thế giới của bức tranh.", d=b("BRANCH_3B")),
 "Q2C.2_B": Q("Phong cảnh sau lưng Battista và Federico nối liền nhau như một dải. Bạn thấy điều đó làm gì cho hai tấm tranh?", [
   ("Nối hai người", "Bạn thấy nó nối hai người với nhau.", None),
   ("Như một cửa sổ", "Bạn thấy như một cửa sổ chung.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn đường chân trời ở hai tấm nhé.", None),
 ], fb="Ánh sáng và sự liền mạch của phong cảnh nối hai tấm tranh.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nếu mỗi người có một phong cảnh riêng, không liền nhau, bạn nghĩ hai người còn gắn bó như vậy không?", [
   ("Không", "Bạn thấy họ sẽ xa nhau hơn.", None),
   ("Vẫn gắn bó", "Bạn thấy họ vẫn gắn bó qua ánh nhìn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, thử tưởng tượng giúp mình hiểu phong cảnh làm gì.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Dãy núi xa mờ dần sang màu xanh nhạt. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Rất xa", "Bạn thấy rất xa.", None),
   ("Mơ hồ", "Bạn thấy mơ hồ.", None),
   ("Trong trẻo", "Bạn thấy không khí trong trẻo.", None),
 ], fb="Vật càng xa càng nhạt và xanh: một cách tạo chiều sâu.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Phong cảnh được vẽ tỉ mỉ từng cái cây, từng con đường nhỏ. Bạn thấy họa sĩ giỏi điều gì nhất?", [
   ("Phối cảnh", "Bạn thấy ông giỏi phối cảnh.", None),
   ("Chi tiết nhỏ", "Bạn thấy ông giỏi chi tiết nhỏ.", None),
   ("Ánh sáng", "Bạn thấy ông giỏi ánh sáng.", None),
 ], fb="Piero là bậc thầy phối cảnh, lại học thêm lối vẽ tỉ mỉ của Flanders.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về cách vẽ", "C8")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn trang phục và trang sức của Battista nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chuỗi ngọc trai", "Bạn để ý chuỗi ngọc trai dài.", q("Q2D.2_A")),
   ("Cổ áo đính đá", "Bạn để ý cổ áo đính ngọc và đá quý.", q("Q2D.2_A")),
   ("Tay áo gấm", "Bạn để ý tay áo gấm vàng thêu hoa.", q("Q2D.2_B")),
   ("Áo đen", "Bạn để ý thân áo đen sẫm.", q("Q2D.2_C")),
 ], fb="Trang phục của Battista lộng lẫy hơn hẳn của chồng."),
 "Q2D.2_A": Q("Mình đã phóng to cổ áo rồi đó: cổ áo cao đính ngọc trai, đá đỏ và đá xanh; một chuỗi ngọc trai dài buông chéo trên áo đen. Bạn thấy những món trang sức ấy thế nào?", [
   ("Lộng lẫy", "Bạn thấy lộng lẫy.", None),
   ("Tinh xảo", "Bạn thấy tinh xảo.", None),
   ("Như phát sáng", "Bạn thấy chúng như phát sáng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đếm vài hạt ngọc trai nhé.", None),
 ], fb="Từng hạt ngọc có điểm sáng riêng, vẽ tỉ mỉ như dưới kính lúp.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Ngọc trai thường gắn với sự trong sạch. Bạn nghĩ họa sĩ cho bà đeo nhiều ngọc trai để nói gì?", [
   ("Bà trong sạch", "Bạn nghĩ để nói bà trong sạch.", None),
   ("Bà giàu có", "Bạn nghĩ để nói bà giàu có.", None),
   ("Chỉ là thời trang", "Bạn nghĩ chỉ là thời trang.", None),
 ], fb="Ở mặt sau tranh, xe của bà do kỳ lân, biểu tượng của sự trong sạch, kéo.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi mặt sau tranh có gì", "C9")),
 "Q2D.4_A": Q("Nếu bạn được chọn một món trang sức của Battista để giữ làm kỷ niệm, bạn chọn món nào?", [
   ("Chuỗi ngọc trai", "Bạn chọn chuỗi ngọc trai.", None),
   ("Trâm cài tóc", "Bạn chọn trâm cài tóc.", None),
   ("Vương miện nhỏ", "Bạn chọn vương miện nhỏ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, ngắm thôi cũng đủ.", None),
 ], fb="Một món trang sức có thể giữ lại ký ức về người đã mất.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Tay áo gấm vàng thêu hoa lớn, nổi trên nền áo đen. Bạn thấy tấm gấm ấy thế nào?", [
   ("Như vàng thật", "Bạn thấy như vàng thật.", None),
   ("Nặng", "Bạn thấy nặng.", None),
   ("Rất đẹp", "Bạn thấy rất đẹp.", None),
 ], fb="Gấm thêu là loại vải đắt nhất thời ấy.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Áo của Battista lộng lẫy, áo của Federico đơn giản. Bạn nghĩ vì sao có sự khác biệt ấy?", [
   ("Vợ thể hiện sự giàu sang", "Bạn nghĩ người vợ thể hiện sự giàu sang của gia đình.", None),
   ("Chồng là quân nhân", "Bạn nghĩ người chồng là quân nhân nên giản dị.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử so hai tấm tranh nhé.", None),
 ], fb="Mỗi người được vẽ theo vai trò của mình.", d=b("BRANCH_3A")),
 "Q2D.2_C": Q("Thân áo của Battista màu đen sẫm, làm nổi chuỗi ngọc và làn da trắng. Bạn thấy màu đen ấy gợi gì?", [
   ("Sang trọng", "Bạn thấy sang trọng.", None),
   ("Tang tóc", "Bạn thấy như màu tang.", None),
   ("Làm nổi bật", "Bạn thấy nó làm nổi bật trang sức.", None),
 ], fb="Màu đen làm mọi thứ sáng quanh nó nổi lên.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Áo đen, da trắng, ngọc trai sáng: ba lớp màu đặt cạnh nhau. Bạn thấy chúng hợp nhau thế nào?", [
   ("Rất hợp", "Bạn thấy rất hợp.", None),
   ("Tương phản mạnh", "Bạn thấy tương phản mạnh.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nheo mắt nhìn vùng cổ áo nhé.", None),
 ], fb="Tương phản sáng tối làm chân dung rõ nét.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy hai người được đặt với nhau thế nào?", [
   ("Đối diện nhau", "Bạn thấy họ đối diện nhau như hai bên một bàn.", None),
   ("Như hai đồng tiền", "Bạn thấy họ như hai mặt của hai đồng tiền.", None),
   ("Cách xa", "Bạn thấy họ cách xa nhau.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn hướng hai cái mũi nhé.", None),
 ], fb="Hai người quay mặt vào nhau, mỗi người một tấm tranh.", d=q("Q2E.2"),
    **trig("Người dùng hỏi vì sao hai người quay mặt nghiêng", "C4")),
 "Q2E.2": Q("Góc nghiêng giữ đúng nét mặt nhưng giấu cảm xúc. Bạn thấy hai người có cảm xúc gì không?", [
   ("Không có", "Bạn thấy họ không để lộ cảm xúc.", None),
   ("Có, rất kín", "Bạn thấy có cảm xúc nhưng rất kín.", None),
   ("Mình không chắc", "Không chắc cũng không sao, đó chính là điều góc nghiêng muốn.", None),
 ], fb="Hai người trông điềm tĩnh, không chút xao động.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng hai người quay mặt nhìn thẳng ra phía bạn. Bạn thấy bức tranh khác đi thế nào?", [
   ("Gần gũi hơn", "Bạn thấy gần gũi hơn.", None),
   ("Mất vẻ cao quý", "Bạn thấy mất vẻ cao quý.", None),
   ("Không còn nhìn nhau", "Bạn thấy hai người không còn nhìn nhau nữa.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại hai gương mặt nghiêng nhé.", None),
 ], fb="Quay mặt nghiêng, họ chỉ nhìn nhau, không nhìn người xem.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Da Battista", "Bạn thấy làn da trắng của Battista sáng nhất.", q("Q2E.3_A")),
   ("Bầu trời", "Bạn thấy bầu trời xanh nhạt sáng nhất.", q("Q2E.3_C")),
   ("Mặt hồ", "Bạn thấy mặt hồ sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ở đây đều và trong như buổi sáng.", _light_entry=True),
 "Q2E.3_A": Q("Da Battista sáng gần như trắng, da Federico tối màu đồng. Bạn thấy ánh sáng đặt hai người cạnh nhau thế nào?", [
   ("Như ngày và đêm", "Bạn thấy như ngày và đêm.", None),
   ("Như sống và chết", "Bạn thấy như sống và chết.", None),
   ("Chỉ là màu da", "Bạn thấy chỉ là màu da.", None),
 ], fb="Sự tương phản hai màu da rất rõ.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu da hai người", "C6")),
 "Q2E.3_B": Q("Đỏ, đen, trắng, xanh nhạt. Bạn thấy những màu ấy chia bức tranh thế nào?", [
   ("Mỗi người một màu", "Bạn thấy mỗi người một màu chủ đạo.", None),
   ("Trời và đất", "Bạn thấy trời xanh trên, đất vàng nâu dưới.", None),
   ("Hài hòa", "Bạn thấy hài hòa.", None),
 ], fb="Màu sắc giúp mắt nhận ra từng phần của tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bầu trời và mặt hồ sáng nhạt, làm hai gương mặt nổi lên như cắt ra. Bạn thấy điều đó thế nào?", [
   ("Rõ nét", "Bạn thấy rất rõ nét.", None),
   ("Như huy chương", "Bạn thấy như hình trên huy chương.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn đường viền gương mặt trên nền trời nhé.", None),
 ], fb="Đường viền gương mặt rõ trên nền trời, như hình đúc trên đồng tiền.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to sau lưng Battista rồi đó: những ngọn tháp trắng nhỏ của một thị trấn, một pháo đài trên mỏm đồi, con đường mòn quanh co qua đồng ruộng. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Cuộc sống của người dân", "Bạn thấy cuộc sống của người dân dưới quyền họ.", None),
   ("Sự tỉ mỉ", "Bạn thấy sự tỉ mỉ của họa sĩ.", None),
   ("Một vùng đất thật", "Bạn thấy như một vùng đất có thật.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn phong cảnh ngay dưới chuỗi ngọc trai nhé.", None),
 ], fb="Thị trấn nhỏ là một phần của vùng đất hai người cai trị.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi phong cảnh phía sau là đâu", "C7")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Da trắng nhợt và da sạm màu đồng nhìn nhau qua khung tranh. Bạn thấy hai người bổ sung cho nhau thế nào?",
   "Nếu hai người có màu da giống nhau, bạn nghĩ bức tranh có mất điều gì không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Gương mặt Battista trắng như sứ, trang sức lại lấp lánh. Bạn thấy trang sức làm bà trông thế nào?",
   "Nếu Battista không đeo trang sức nào, bạn có còn thấy bà quyền quý không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Federico đứng trước mặt hồ và những chiếc thuyền. Bạn thấy ông và vùng đất ấy gắn với nhau thế nào?",
   "Nếu phía sau ông là một bức tường trơn, bạn có còn thấy ông là người cai trị không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Battista đã mất, nhưng vùng đất sau lưng bà vẫn sáng và yên bình. Bạn thấy điều đó thế nào?",
   "Nếu phong cảnh sau lưng bà tối và mờ hơn, bạn nghĩ bức tranh sẽ nói gì khác?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Góc nghiêng giấu đi nửa mặt bên kia của Federico. Bạn thấy họa sĩ chọn cho ông góc nhìn thế nào?",
   "Nếu ông quay mặt nhìn thẳng, bạn nghĩ người xem sẽ thấy gì khác?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Phong cảnh liền một dải nối hai tấm tranh rời. Bạn thấy bố cục ấy nói gì về hai người?",
   "Nếu cắt rời hai tấm tranh, treo ở hai phòng, bạn nghĩ mỗi tấm còn trọn vẹn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Trang trọng", "Bạn thấy sự trang trọng.", q("Q3A.2_A")),
   ("Buồn lặng", "Bạn thấy một nỗi buồn lặng.", q("Q3A.2_B")),
   ("Bình yên", "Bạn thấy sự bình yên.", q("Q3A.2_C")),
   ("Gắn bó", "Bạn thấy sự gắn bó.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy trang trọng, buồn lặng, bình yên cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự trang trọng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở dáng nghiêng", "Bạn thấy nó ở dáng nghiêng.", None),
   ("Ở trang phục", "Bạn thấy nó ở trang phục.", None),
   ("Ở phong cảnh dưới chân", "Bạn thấy nó ở phong cảnh trải dưới chân họ.", None),
 ], fb="Dáng nghiêng như trên đồng tiền làm hai người thêm cao quý.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Nỗi buồn lặng ấy làm bạn cảm thấy thế nào?", [
   ("Lắng lại", "Bạn thấy lòng lắng lại.", None),
   ("Thương cảm", "Bạn thấy thương cảm.", None),
   ("Tò mò", "Bạn tò mò về câu chuyện của hai người.", None),
 ], fb="Nỗi buồn ở đây rất kín, không ai khóc.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm nỗi buồn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Da trắng nhợt", "Bạn chọn làn da trắng nhợt của Battista.", q("Q3A.4")),
   ("Hai tấm tách rời", "Bạn chọn hai tấm tranh tách rời.", q("Q3A.4")),
   ("Người đã khuất", "Bạn chọn ý nghĩ về người đã khuất; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự bình yên hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở mặt hồ", "Bạn thấy nó ở mặt hồ.", None),
   ("Ở bầu trời", "Bạn thấy nó ở bầu trời trong.", None),
   ("Ở gương mặt điềm tĩnh", "Bạn thấy nó ở gương mặt điềm tĩnh.", None),
 ], fb="Vùng đất yên bình là niềm tự hào của người cai trị.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự gắn bó đến từ đâu, theo bạn?", [
   ("Từ ánh nhìn", "Bạn thấy nó từ ánh nhìn vào nhau.", None),
   ("Từ phong cảnh chung", "Bạn thấy nó từ phong cảnh chung.", None),
   ("Từ câu chuyện", "Bạn thấy nó từ câu chuyện người chồng giữ hình người vợ.", None),
 ], fb="Hai tấm tranh có lẽ từng gấp lại như một cuốn sách.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ mong manh đến vững chãi", "Bạn thấy từ người vợ mong manh đến người chồng vững chãi.", None),
   ("Từ sáng đến đậm", "Bạn thấy từ màu sáng đến màu đỏ đậm.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Hai tấm tranh là hai nửa của một cuộc đối thoại im lặng.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Battista", "Bạn muốn nhìn lại Battista, mình cùng quay về tấm bên trái nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Người sống và người đã khuất", "Bạn chọn nghĩ về chân dung như cách giữ một người đã mất.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể để tưởng nhớ, cũng có thể để khoe quyền lực. Theo bạn, bức tranh này làm gì?", [
   ("Tưởng nhớ", "Bạn thấy bức tranh để tưởng nhớ.", None),
   ("Khoe quyền lực", "Bạn thấy bức tranh để khoe quyền lực.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Người ta vẫn bàn ai đặt vẽ và để làm gì.", d=q("Q3A.6"),
    **trig("Người dùng hỏi ai đặt vẽ bức tranh", "C10")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy vẻ trang trọng.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng mất người thân sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý cái mũi, người để ý ngọc trai, người để ý phong cảnh.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trước hai tấm tranh, giữa hai ánh nhìn không dành cho bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người thừa", "Bạn thấy mình như người thừa giữa hai người.", q("Q3B.2_A")),
   ("Như người chứng kiến", "Bạn thấy mình như người chứng kiến một cuộc gặp.", q("Q3B.2_B")),
   ("Như thần dân", "Bạn thấy mình như một thần dân nhìn lên.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Hai người chỉ nhìn nhau, không ai nhìn bạn. Bạn thấy điều đó thế nào?", [
   ("Hơi lạc lõng", "Bạn thấy hơi lạc lõng.", None),
   ("Tôn trọng", "Bạn thấy nên để họ yên.", None),
   ("Tò mò hơn", "Bạn thấy tò mò hơn.", None),
 ], fb="Chân dung nghiêng giữ người xem ở ngoài.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu đây là một cuộc gặp, bạn nghĩ hai người đang gặp nhau ở đâu?", [
   ("Trên đỉnh núi", "Bạn nghĩ họ gặp nhau trên đỉnh núi.", None),
   ("Trong ký ức", "Bạn nghĩ họ gặp nhau trong ký ức.", None),
   ("Ở cửa sổ lâu đài", "Bạn nghĩ họ gặp nhau bên cửa sổ lâu đài.", None),
 ], fb="Phong cảnh dưới thấp làm cuộc gặp như diễn ra trên cao.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Phong cảnh dưới chân họ là vùng đất của thần dân. Nếu bạn là một thần dân, bạn cảm thấy gì khi nhìn lên?", [
   ("Kính trọng", "Bạn thấy kính trọng.", None),
   ("Xa cách", "Bạn thấy xa cách.", None),
   ("Được bảo vệ", "Bạn thấy được bảo vệ.", None),
 ], fb="Hai người hiện ra như những người canh giữ vùng đất.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một người lái thuyền nhỏ trên hồ ngẩng lên nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hôm nay trời đẹp", "Bạn nghe ông nói trời hôm nay đẹp.", None),
   ("Ông chủ đã về", "Bạn nghe ông báo tin ông chủ đã về.", None),
   ("Mình không đoán được", "Một chiếc thuyền xa như vậy thì khó nghe, có lẽ người ấy để bạn tự đoán.", None),
 ], fb="Cho một nhân vật nhỏ cất lời là cách bước vào câu chuyện từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Hai tấm tranh có lẽ từng gấp lại như một cuốn sách, mặt sau có cảnh khải hoàn. Bạn thấy cầm một bức tranh gấp được khác treo trên tường thế nào?", [
   ("Riêng tư hơn", "Bạn thấy riêng tư hơn.", None),
   ("Như cuốn album", "Bạn thấy như một cuốn album gia đình.", None),
   ("Không khác lắm", "Bạn thấy không khác lắm.", None),
 ], fb="Ngày nay hai tấm nằm trong một khung hiện đại ở Uffizi.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi mặt sau tranh vẽ gì", "C9")),
}

B3C = {
 "Q3C.1": Q("Battista có lẽ đã mất khi bức tranh được vẽ, còn Federico vẫn sống. Bạn thấy bức chân dung đôi đặt người sống và người đã khuất cạnh nhau thế nào?", [
   ("Như giữ bà lại", "Bạn thấy như giữ bà lại bên ông.", q("Q3C.2_A")),
   ("Như một lời từ biệt", "Bạn thấy như một lời từ biệt.", q("Q3C.2_B")),
   ("Như vẫn còn bên nhau", "Bạn thấy như hai người vẫn còn bên nhau.", q("Q3C.2_C")),
 ], fb="Nhiều người tin Piero vẽ ngay sau khi Battista mất.",
    **trig("Người dùng hỏi Battista mất khi nào", "C3")),
 "Q3C.2_A": Q("Nhớ lại một tấm ảnh bạn giữ để nhớ một người. Bạn thấy cảm giác ấy có giống bức tranh này không?", [
   ("Có, rất giống", "Bạn nhận ra chân dung cũng là cách giữ người thân lại.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Dòng chữ sau tranh của Battista nói bà 'bay qua miệng mọi người, được tô điểm bằng chiến công của chồng'. Bạn thấy lời ấy thế nào?", [
   ("Cảm động", "Bạn thấy cảm động.", None),
   ("Hơi thiên về chồng", "Bạn thấy lời ấy thiên về chiến công của chồng.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, có nhà nghiên cứu cũng băn khoăn như vậy.", None),
 ], fb="Có người đoán chính vì lời ấy mà bức tranh không do Federico đặt vẽ.", d=q("Q3C.3"),
    **trig("Người dùng hỏi ai đặt vẽ", "C10")),
 "Q3C.2_C": Q("Trong tranh, hai người cùng một phong cảnh, cùng một bầu trời. Bạn nghĩ họa sĩ muốn nói gì?", [
   ("Họ không bao giờ xa nhau", "Bạn nghĩ họa sĩ muốn nói họ không bao giờ xa nhau.", None),
   ("Vùng đất là của cả hai", "Bạn nghĩ vùng đất là của cả hai người.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mỗi người đọc một cách.", None),
 ], fb="Phong cảnh chung là sợi dây nối hai tấm tranh.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như cuộc gặp giữa người sống và người đã khuất. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như cuộc gặp giữa người sống và người đã khuất. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó cảm động hơn", "Bạn thấy bức tranh cảm động hơn vẻ trang trọng bên ngoài.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại Battista", "Bạn muốn nhìn lại Battista, mình cùng quay về tấm bên trái nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Hai người là ai?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Vì sao vẽ nghiêng?", "", q("Q3D.2_C"), {"context": ["C4", "C6"]}),
   ("Sống mũi gãy?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Phong cảnh và cách vẽ?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Mặt sau tranh?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Ai đặt vẽ?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Tên 'Công tước và Nữ công tước' là gọi sai: Battista mất trước khi chồng được phong công tước. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó buồn hơn", "Bạn thấy bức tranh buồn hơn.", S4),
   ("Có, thấy tên gọi quan trọng", "Bạn thấy tên gọi cũng kể một câu chuyện.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Một cái tên sai cũng làm lộ ra một câu chuyện."),
 "Q3D.2_B": Q("Federico là tướng đánh thuê lừng danh, Battista mất sớm khi chồng vừa thắng trận trở về. Bạn có muốn nhìn lại Federico không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về tấm bên phải nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Góc nghiêng theo kiểu đồng tiền cổ giữ đúng nét mặt nhưng giấu cảm xúc; da nhợt của Battista có thể ám chỉ cái chết sớm. Bạn có muốn nhìn lại Battista không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về tấm bên trái nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một góc nhìn có thể giấu đi cả một nỗi buồn."),
 "Q3D.2_D": Q("Federico mất mắt phải trong một cuộc đấu thương, rồi cho cắt bỏ phần sống mũi bị thương. Bạn có muốn nhìn lại gương mặt ông không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Federico nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một vết thương cũng là một phần của chân dung."),
 "Q3D.2_E": Q("Phong cảnh là vùng Marche họ cai trị; Piero kết hợp phối cảnh Florence với lối vẽ tỉ mỉ Flanders. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Vùng đất của họ", "Bạn thấy vùng đất của họ đáng nhớ nhất.", None),
   ("Phối cảnh", "Bạn thấy phép phối cảnh đáng nhớ nhất.", None),
   ("Chi tiết tỉ mỉ", "Bạn thấy chi tiết tỉ mỉ đáng nhớ nhất.", None),
 ], fb="Phong cảnh vừa đẹp vừa kể chuyện quyền lực.", d=S4),
 "Q3D.2_F": Q("Mặt sau là hai cỗ xe khải hoàn: ngựa trắng kéo xe Federico, kỳ lân kéo xe Battista. Bạn thấy hình ảnh nào thú vị hơn?", [
   ("Xe ngựa trắng", "Bạn thấy xe ngựa trắng thú vị hơn.", S4),
   ("Xe kỳ lân", "Bạn thấy xe kỳ lân thú vị hơn.", S4),
   ("Cả hai", "Bạn thấy cả hai đều thú vị.", S4),
 ], fb="Mặt sau tranh ca ngợi đức tính của hai người."),
 "Q3D.2_G": Q("Người ta thường cho Federico đặt vẽ, nhưng có nhà nghiên cứu đoán đó là quà của Lorenzo de' Medici. Bạn nghiêng về ý nào?", [
   ("Federico đặt vẽ", "Bạn nghiêng về Federico.", S4),
   ("Một món quà", "Bạn nghiêng về giả thuyết món quà.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, chưa ai có bằng chứng chắc chắn.", S4),
 ], fb="Câu hỏi ai đặt vẽ đổi cách mình hiểu bức tranh."),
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
   ("Qua mắt Piero", "Bạn nhìn từ họa sĩ: vẽ người vợ đã khuất cho người chồng.", None),
   ("Qua mắt Federico", "Bạn nhìn từ Federico: ngắm mãi một gương mặt không còn.", None),
   ("Qua mắt một thần dân", "Bạn nhìn từ một thần dân: hai người cai trị trên cao.", None),
   ("Qua mắt người xem hôm nay", "Bạn nhìn như khách ở Uffizi: hai gương mặt từ năm trăm năm trước.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước hai gương mặt nghiêng ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn gương mặt nghiêng trắng nhợt của Battista, mái tóc tết với dải băng trắng.",
  "Bạn đã để ý sống mũi gãy khúc và làn da sạm của Federico dưới chiếc mũ đỏ.",
  "Bạn nhớ vùng đất Marche liền một dải, mặt hồ sáng và những chiếc thuyền nhỏ.",
  "Bạn đã nhìn chuỗi ngọc trai, cổ áo đính đá và tay áo gấm vàng.",
  "Bạn nhớ thị trấn nhỏ với những ngọn tháp trắng sau lưng Battista.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
