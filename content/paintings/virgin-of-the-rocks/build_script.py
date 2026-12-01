"""Kịch bản Socratic: Đức Mẹ trong hang đá, bản Louvre (Leonardo da Vinci). Chạy: python content/paintings/virgin-of-the-rocks/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Virgin of the Rocks"
BRIEF = {
 "title_vi": "Đức Mẹ trong hang đá", "artist_vi": "Leonardo da Vinci", "painting_type": "religious",
 "figure_terms": "người phụ nữ / các nhân vật",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người phụ nữ áo xanh", "short": "Người phụ nữ áo xanh",
   "keywords": ["người phụ nữ", "áo xanh", "ở giữa", "bàn tay giơ ra", "cúi xuống", "đức mẹ"]},
  {"id": "BRANCH_2B", "title": "Thiên thần áo đỏ", "short": "Thiên thần áo đỏ",
   "keywords": ["thiên thần", "áo đỏ", "chỉ tay", "nhìn ra", "bên phải"]},
  {"id": "BRANCH_2C", "title": "Hai em bé", "short": "Hai em bé",
   "keywords": ["hai em bé", "chắp tay", "giơ tay", "em bé bên trái", "em bé bên phải"]},
  {"id": "BRANCH_2D", "title": "Vách đá và phong cảnh xa", "short": "Vách đá và phong cảnh",
   "keywords": ["vách đá", "hang đá", "núi xa", "cây cỏ", "hoa", "nước"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự dịu dàng và bí ẩn của bốn nhân vật"},
                 "BRANCH_3B": {"title": "Ánh mắt thiên thần", "focus": "thiên thần nhìn ra và chỉ dẫn người xem"},
                 "BRANCH_3C": {"title": "Nơi trú ẩn giữa đá", "focus": "một hang đá như nơi trú ẩn giữa thiên nhiên hoang dã"}},
 "facts": [
  {"code": "C1", "topic": "Hai bức tranh cùng tên", "source": W, "keywords": ["hai bức", "hai phiên bản", "london", "louvre", "bản nào"],
   "trigger_condition": "Hỏi vì sao có hai bức tranh",
   "content": "'Đức Mẹ trong hang đá' là tên của hai bức tranh của Leonardo da Vinci, cùng đề tài và bố cục gần như giống hệt. Bản ở Bảo tàng Louvre, Paris thường được coi là bản gốc, vẽ trước và chưa từng phục chế; bản kia ở Phòng trưng bày Quốc gia London, được phục chế năm 2008–2010. Cả hai đều cao gần 2 mét, vẽ sơn dầu; bản Louvre ban đầu vẽ trên gỗ, sau được chuyển sang vải."},
  {"code": "C2", "topic": "Bốn nhân vật", "source": W, "keywords": ["là ai", "nhân vật", "em bé là ai", "thiên thần là ai", "gioan"],
   "trigger_condition": "Hỏi các nhân vật là ai",
   "content": "Tranh vẽ Đức Mẹ, Chúa Hài Đồng, cậu bé Gioan Tẩy Giả và thiên thần Uriel trong một khung cảnh đầy đá, vì thế có tên như vậy."},
  {"code": "C3", "topic": "Khác biệt giữa hai bản", "source": W, "keywords": ["khác nhau", "chỉ tay", "ánh mắt thiên thần", "so sánh"],
   "trigger_condition": "Hỏi hai bản khác nhau thế nào",
   "content": "Khác biệt rõ nhất giữa hai bản nằm ở ánh mắt và bàn tay phải của thiên thần. Ở bản Louvre này, thiên thần nhìn ra phía người xem và chỉ tay. Hai bản còn khác ở nhiều điểm nhỏ: màu sắc, ánh sáng, cây cỏ và cách dùng kỹ thuật sfumato."},
  {"code": "C4", "topic": "Bản Louvre", "source": W, "keywords": ["vẽ khi nào", "ai vẽ", "sfumato", "mờ khói", "pháp"],
   "trigger_condition": "Hỏi bức tranh vẽ khi nào, có phải do Leonardo vẽ hết",
   "content": "Bản Louvre được vẽ khoảng 1483–1486 và hầu hết các chuyên gia đồng ý toàn bộ là tay Leonardo. Bản này cao hơn bản London khoảng 8 cm; ghi chép chắc chắn đầu tiên về nó là năm 1625, khi đã thuộc bộ sưu tập hoàng gia Pháp. Đây được coi là ví dụ hoàn hảo của kỹ thuật 'sfumato': chuyển màu mờ như khói, không có đường viền rõ."},
  {"code": "C5", "topic": "Hợp đồng năm 1483", "source": W, "keywords": ["hợp đồng", "đặt vẽ", "milan", "hội đoàn", "bảy tháng"],
   "trigger_condition": "Hỏi ai đặt vẽ",
   "content": "Ngày 25 tháng 4 năm 1483, Hội đoàn Đức Mẹ Vô Nhiễm ở Milan ký hợp đồng với Leonardo và hai anh em de Predis để vẽ tranh cho một bàn thờ. Hợp đồng mô tả Đức Mẹ và Hài Đồng cùng hai nhà tiên tri và các thiên thần, khác với bức tranh cuối cùng. Hạn giao là ngày 8 tháng 12 năm 1483, tức chỉ có bảy tháng."},
  {"code": "C6", "topic": "Cuộc tranh chấp tiền công", "source": W, "keywords": ["tiền", "tranh chấp", "trả công", "lire", "kiện"],
   "trigger_condition": "Hỏi chuyện tiền công, tranh chấp",
   "content": "Các họa sĩ nhận 800 lire rồi xin thêm 1.200 lire; hội đoàn chỉ đồng ý thêm 100. Leonardo và Ambrogio de Predis phải nhờ Công tước Ludovico Sforza can thiệp. Tranh chấp kéo dài nhiều năm, và bức tranh cho bàn thờ chỉ được giao năm 1508."},
  {"code": "C7", "topic": "Vì sao có hai bản", "source": W, "certainty": "contested", "keywords": ["vì sao hai bản", "bán riêng", "giả thuyết"],
   "trigger_condition": "Hỏi vì sao Leonardo vẽ hai bản",
   "content": "Một giả thuyết cho rằng Leonardo đã bán riêng bản Louvre, rồi vẽ bản London sau đó để hoàn thành hợp đồng. Ngoài ra còn nhiều giả thuyết khác; lịch sử đầy đủ của hai bức tranh vẫn chưa được biết."},
  {"code": "C8", "topic": "Hai thiên thần chơi nhạc", "source": W, "keywords": ["tấm hai bên", "thiên thần chơi nhạc", "bàn thờ", "học trò"],
   "trigger_condition": "Hỏi bàn thờ còn những phần nào",
   "content": "Hai bức tranh thiên thần chơi nhạc cụ từng nằm hai bên bức chính trên bàn thờ, nay ở London; chúng được cho là do các cộng sự của Leonardo hoàn thành, trong đó thiên thần áo đỏ có lẽ do Ambrogio de Predis vẽ."},
  {"code": "C9", "topic": "Bí mật dưới bản London", "source": W, "keywords": ["hồng ngoại", "vẽ dưới", "bản phác", "bí mật"],
   "trigger_condition": "Hỏi có gì giấu dưới lớp sơn không",
   "content": "Năm 2005, chụp hồng ngoại bản London cho thấy dưới lớp sơn là bản phác của một bức tranh khác: một người phụ nữ có lẽ đang quỳ, tay phải giơ ra, tay trái đặt lên ngực. Có nhà nghiên cứu cho rằng ban đầu Leonardo định vẽ cảnh thờ lạy Chúa Hài Đồng."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Các nhân vật trong tranh là ai?",
                     "Thiên thần đang chỉ vào ai?", "Vì sao có hai bức tranh giống nhau?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: bốn nhân vật ngồi giữa những vách đá tối, phía xa là núi mờ trong sương. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Bí ẩn", "Cảm giác ấy có cơ sở: ánh sáng mờ, đá tối và những ánh mắt khó đoán.", q("Q1.1_A")),
   ("Dịu dàng", "Người mẹ cúi xuống, những em bé mũm mĩm: một không khí rất êm.", q("Q1.1_B")),
   ("Hoang dã", "Những vách đá lởm chởm như một hang động giữa núi rừng.", q("Q1.1_C")),
   ("Mờ ảo như trong sương", "Bạn để ý đúng: các đường viền đều mờ, như nhìn qua làn khói.", q("Q1.1_D")),
   ("Yên tĩnh, linh thiêng", "Không ai nói, không ai cử động mạnh: một khoảnh khắc lặng.", q("Q1.1_E")),
   ("Hơi u tối", "Nền đá tối làm cả bức tranh trầm xuống.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự bí ẩn thường đến từ những điều chưa được giải thích. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ánh mắt thiên thần nhìn ra", "Thiên thần nhìn thẳng ra phía người xem, như biết điều gì đó.", b("BRANCH_2B")),
   ("Những bàn tay chỉ trỏ", "Có tay chỉ, tay giơ, tay chắp: như một cuộc trò chuyện không lời.", b("BRANCH_2C")),
   ("Hang đá tối", "Một nơi kỳ lạ để những nhân vật này gặp nhau.", b("BRANCH_2D")),
   ("Ánh sáng mờ ảo", "Ánh sáng như đến từ một nơi không rõ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo những manh mối của sự bí ẩn ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự dịu dàng thường hiện ra qua những cử chỉ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người mẹ cúi xuống", "Người mẹ cúi đầu, tay ôm một em bé.", b("BRANCH_2A")),
   ("Hai em bé mũm mĩm", "Hai em bé tròn trịa, ngây thơ.", b("BRANCH_2C")),
   ("Gương mặt thiên thần", "Thiên thần có gương mặt rất mềm mại.", b("BRANCH_2B")),
   ("Ánh sáng nhẹ trên da", "Ánh sáng mềm làm da như phát sáng nhẹ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nơi sự dịu dàng ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác hoang dã đến từ khung cảnh. Bạn muốn nhìn kỹ phần nào?", [
   ("Những vách đá phía sau", "Đá lởm chởm vươn lên như những ngọn tháp.", b("BRANCH_2D")),
   ("Cây cỏ mọc giữa đá", "Giữa những khe đá có cây cỏ, hoa mọc.", b("BRANCH_2D")),
   ("Núi xa trong sương", "Qua những khe hở thấy núi xa xanh mờ.", b("BRANCH_2E"), CL),
   ("Những nhân vật giữa nơi hoang dã", "Những nhân vật dịu dàng đặt giữa nơi hoang sơ.", b("BRANCH_2A")),
 ], fb="Mình cùng xem nơi hoang dã ấy được vẽ thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cảm giác mờ ảo đến từ cách vẽ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Gương mặt các nhân vật", "Gương mặt chuyển từ sáng sang tối rất mềm, không có viền.", b("BRANCH_2A")),
   ("Núi xa", "Núi xa xanh mờ như trong hơi nước.", b("BRANCH_2D")),
   ("Toàn bộ bức tranh", "Cả bức tranh như được phủ một lớp sương.", b("BRANCH_2E"), CL),
   ("Thiên thần", "Thiên thần mờ ảo như không hoàn toàn có thật.", b("BRANCH_2B")),
 ], fb="Sự mờ ảo ấy là một kỹ thuật đặc trưng của họa sĩ.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác yên tĩnh, linh thiêng thường đến từ đâu, theo bạn?", [
   ("Từ người mẹ ở giữa", "Người mẹ như trung tâm tĩnh lặng của bức tranh.", b("BRANCH_2A")),
   ("Từ em bé chắp tay", "Em bé bên trái chắp tay như đang cầu nguyện.", b("BRANCH_2C")),
   ("Từ hang đá kín", "Hang đá như một nơi tách biệt khỏi thế giới.", b("BRANCH_2D")),
   ("Từ ánh sáng dịu", "Ánh sáng nhẹ chiếu lên những gương mặt.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lắng nghe sự yên tĩnh ấy trên bức tranh nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Vẻ u tối của nền đá rất đáng để ý. Bạn muốn nhìn vào điều gì trước?", [
   ("Các nhân vật nổi lên trên nền tối", "Mình cùng xem ánh sáng tách các nhân vật khỏi nền nhé.", b("BRANCH_2E"), CL),
   ("Vách đá tối", "Mình cùng nhìn những vách đá nhé.", b("BRANCH_2D")),
   ("Thiên thần áo đỏ", "Màu đỏ của thiên thần nổi bật trên nền tối.", b("BRANCH_2B")),
   ("Áo xanh của người mẹ", "Màu xanh đậm của áo người mẹ.", b("BRANCH_2A")),
 ], fb="Bóng tối trong tranh có câu chuyện riêng của nó.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người phụ nữ ở giữa", "Mình cùng nhìn người phụ nữ áo xanh nhé.", b("BRANCH_2A")),
   ("Nhân vật bên phải", "Mình cùng nhìn thiên thần áo đỏ nhé.", b("BRANCH_2B")),
   ("Hai nhân vật nhỏ", "Mình cùng nhìn hai em bé nhé.", b("BRANCH_2C")),
   ("Khung cảnh đá", "Mình cùng nhìn vách đá và phong cảnh nhé.", b("BRANCH_2D")),
   ("Ánh sáng và bố cục", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ áo xanh ở giữa nhé. Điều gì ở bà giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt cúi xuống", "Gương mặt nghiêng, mắt nhìn xuống em bé bên trái.", q("Q2A.2_A")),
   ("Bàn tay trái giơ ra", "Bàn tay trái xòe ra phía trên em bé bên phải, như che chở.", q("Q2A.2_B")),
   ("Cánh tay phải ôm em bé", "Tay phải ôm lấy vai em bé bên trái.", q("Q2A.2_C")),
   ("Tấm choàng lót vàng", "Tấm choàng xanh đậm với lớp lót vàng.", q("Q2A.2_C")),
 ], fb="Người phụ nữ ở giữa là trung tâm nối mọi nhân vật lại với nhau."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt người phụ nữ: mắt cúi, môi khép. Gương mặt ấy gợi cho bạn cảm giác gì?", [
   ("Dịu dàng", "Một gương mặt hiền hậu của người mẹ.", None),
   ("Trầm tư", "Như bà đang nghĩ về một điều sâu xa.", None),
   ("Buồn nhẹ", "Có một nỗi buồn khó gọi tên trên gương mặt.", None),
   ("Bình yên", "Một sự bình yên sâu, không xao động.", None),
 ], fb="Gương mặt mờ ảo kiểu Leonardo luôn để lại nhiều cách đọc.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bạn thử để ý: gương mặt bà không có đường viền rõ, sáng tối chuyển rất mềm. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Như có làn khói phủ", "Gương mặt như nhìn qua một làn khói mỏng.", None),
   ("Như đang sống", "Không có viền cứng, gương mặt như đang thở.", None),
   ("Bí ẩn", "Nét mặt không rõ ràng làm cảm xúc khó đoán.", None),
 ], fb="Cách vẽ mờ như khói này có một cái tên riêng.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi về kỹ thuật vẽ mờ", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho gương mặt người phụ nữ một từ, bạn chọn từ nào?", [
   ("Hiền hậu", "Một gương mặt của lòng tốt.", None),
   ("Lặng lẽ", "Một gương mặt không cần nói gì.", None),
   ("Che chở", "Một gương mặt của người bảo vệ.", None),
   ("Mơ hồ", "Một gương mặt khó nắm bắt.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn bàn tay trái của bà: xòe ra, lơ lửng ngay trên đầu em bé bên phải. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Che chở", "Như một mái che bảo vệ em bé.", None),
   ("Ban phúc", "Như một lời chúc phúc.", None),
   ("Như đang dừng lại", "Như bàn tay đang định chạm mà dừng lại.", None),
 ], fb="Bàn tay giơ ra là một trong những cử chỉ quan trọng nhất của bức tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ngay dưới bàn tay bà là ngón tay chỉ của thiên thần và bàn tay giơ lên của em bé. Bạn thấy những bàn tay ấy tạo thành gì?", [
   ("Một chuỗi nối nhau", "Những bàn tay như nối tiếp nhau từ trên xuống.", None),
   ("Một cuộc trò chuyện không lời", "Mỗi bàn tay như một câu nói.", None),
   ("Mình chưa thấy chúng gần nhau", "Thử nhìn khoảng giữa bức tranh, phía bên phải người mẹ nhé.", None),
 ], fb="Những bàn tay xếp chồng lên nhau là trung tâm bí ẩn của bức tranh.", d=b("BRANCH_3B")),
 "Q2A.2_C": Q("Tay phải bà ôm lấy em bé bên trái, tay trái giơ trên em bé bên phải. Bà đang gắn với ai nhiều hơn?", [
   ("Em bé bên trái", "Bà ôm và nhìn em bé bên trái.", None),
   ("Em bé bên phải", "Bàn tay che chở hướng về em bé bên phải.", None),
   ("Cả hai như nhau", "Bà như vòng tay ôm lấy cả hai.", None),
 ], fb="Người mẹ như một mái vòm bao bọc tất cả các nhân vật.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bà ở giữa, cao nhất, hai tay vươn ra hai bên. Bạn thấy dáng ấy giống hình gì?", [
   ("Một hình tam giác", "Đầu bà ở đỉnh, các nhân vật ở hai góc đáy.", b("BRANCH_3C")),
   ("Một mái che", "Như một mái nhà che cho các em bé.", b("BRANCH_3C")),
   ("Mình muốn nhìn lại bố cục", "Mình cùng lùi lại nhìn cách các nhân vật được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Hình khối ẩn trong dáng người tạo nên sự vững chãi cho bức tranh."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn thiên thần áo đỏ ở bên phải nhé. Điều gì ở thiên thần thu hút bạn đầu tiên?", [
   ("Ánh mắt nhìn ra ngoài", "Thiên thần là nhân vật duy nhất nhìn thẳng ra phía người xem.", q("Q2B.2_A")),
   ("Ngón tay chỉ", "Một ngón tay chỉ về phía em bé bên trái.", q("Q2B.2_B")),
   ("Áo choàng đỏ", "Áo choàng đỏ là mảng màu ấm nhất tranh.", q("Q2B.2_C")),
   ("Gương mặt mềm mại", "Gương mặt thiên thần vừa như nam vừa như nữ.", q("Q2B.2_A")),
 ], fb="Thiên thần là người dẫn đường bí ẩn của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn ánh mắt thiên thần: hướng ra ngoài, như nhìn thẳng vào bạn. Bạn cảm thấy thế nào?", [
   ("Như được mời vào", "Ánh mắt như mời người xem bước vào hang đá.", None),
   ("Như bị quan sát", "Như thiên thần biết mình đang nhìn.", None),
   ("Như được nhắc nhở", "Như thiên thần muốn mình chú ý tới điều gì.", None),
   ("Bối rối", "Một ánh nhìn thẳng từ trong tranh có thể làm người xem lúng túng.", None),
 ], fb="Ánh mắt nhìn ra là sợi dây nối người xem với câu chuyện bên trong.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi về hai bản khác nhau", "C3")),
 "Q2B.3_A": Q("Thiên thần nhìn ra phía bạn, còn mọi người khác nhìn nhau. Bạn nghĩ vì sao thiên thần lại khác?", [
   ("Thiên thần là người kể chuyện", "Như người dẫn chuyện quay ra nói với khán giả.", None),
   ("Thiên thần biết điều người khác chưa biết", "Ánh mắt như chứa một bí mật.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, mình cứ giữ nó lại nhé.", None),
 ], fb="Một nhân vật nhìn ra ngoài thường là người kết nối hai thế giới.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử dõi theo ngón tay của thiên thần: nó chỉ về phía em bé bên trái. Bạn nghĩ thiên thần muốn nói gì?", [
   ("Hãy nhìn em bé kia", "Như đang giới thiệu em bé bên trái với người xem.", None),
   ("Em bé kia là người đặc biệt", "Như nhấn mạnh vai trò của em bé.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, cử chỉ này vẫn là một bí ẩn.", None),
 ], fb="Ngón tay chỉ là một trong những chi tiết khác biệt giữa hai phiên bản của bức tranh.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Nếu thiên thần không chỉ tay mà chỉ ngồi yên, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất một manh mối", "Không còn ai dẫn mắt người xem tới em bé bên trái.", None),
   ("Yên tĩnh hơn", "Bớt một chuyển động, bức tranh sẽ lặng hơn.", None),
   ("Không khác mấy", "Với bạn, ánh mắt đã đủ nói thay.", None),
 ], fb="Thử bỏ một cử chỉ là cách thấy cử chỉ ấy quan trọng thế nào.", d=b("BRANCH_3B"),
    **cond("Người dùng muốn biết về phiên bản thứ hai", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Áo choàng đỏ của thiên thần là mảng màu ấm nhất trong tranh. Bạn thấy nó làm gì cho bức tranh?", [
   ("Làm bên phải nổi bật", "Màu đỏ kéo mắt sang phía thiên thần.", None),
   ("Cân với áo xanh người mẹ", "Đỏ và xanh tạo một cặp đối nhau.", None),
   ("Mình chưa để ý màu đỏ", "Thử nheo mắt, mảng đỏ bên phải sẽ hiện ra rõ nhất.", None),
   ("Làm bức tranh ấm hơn", "Một chút ấm áp giữa đá tối lạnh.", None),
 ], fb="Một mảng màu ấm giữa nền lạnh luôn thu hút ánh nhìn.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn hai em bé phía dưới nhé. Điều gì ở hai em thu hút bạn đầu tiên?", [
   ("Em bé bên trái chắp tay", "Em bé quỳ, chắp tay hướng về em bé bên phải.", q("Q2C.2_A")),
   ("Em bé bên phải giơ tay", "Em bé ngồi, giơ hai ngón tay như ban phép lành.", q("Q2C.2_B")),
   ("Hai em nhìn nhau", "Hai em như đang nhìn nhau qua khoảng trống.", q("Q2C.2_C")),
   ("Em bé bên phải ngồi sát mép đá", "Em bé ngồi gần một mỏm đá và mặt nước.", q("Q2C.2_B")),
 ], fb="Hai em bé là trung tâm của cuộc gặp gỡ."),
 "Q2C.2_A": Q("Bạn thử nhìn em bé bên trái: quỳ gối, chắp tay, hướng về em bé kia. Em bé ấy đang làm gì, theo bạn?", [
   ("Cầu nguyện", "Chắp tay như đang cầu nguyện.", None),
   ("Chào hỏi", "Như một lời chào trang trọng.", None),
   ("Tỏ lòng kính trọng", "Như một em bé kính trọng người kia.", None),
 ], fb="Một em bé chắp tay trước một em bé khác là chi tiết rất đáng để ý.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi hai em bé là ai", "C2")),
 "Q2C.3_A": Q("Một em bé cầu nguyện trước một em bé khác. Bạn nghĩ điều đó nói gì về em bé được cầu nguyện?", [
   ("Em ấy đặc biệt", "Như em ấy có một vị trí cao hơn.", None),
   ("Em ấy là người quan trọng", "Như một nhân vật được tôn kính.", None),
   ("Mình chưa nghĩ ra", "Không sao, mình cùng nhìn em bé bên phải nhé.", None),
 ], fb="Quan hệ giữa hai em bé là chìa khóa của câu chuyện.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Bạn thử nhìn em bé bên phải: ngồi, giơ hai ngón tay lên. Cử chỉ ấy giống gì?", [
   ("Ban phép lành", "Một cử chỉ ban phúc quen thuộc.", None),
   ("Đáp lại lời chào", "Như đang đáp lại em bé bên trái.", None),
   ("Một trò chơi trẻ con", "Một cử chỉ tình cờ của em bé.", None),
   ("Như chỉ đường", "Hai ngón tay như đang chỉ về phía em bé đối diện.", None),
 ], fb="Một em bé ban phép lành cho thấy em không phải một em bé bình thường.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Em bé bên phải ngồi sát mép đá, phía dưới là nước. Bạn thấy vị trí ấy thế nào?", [
   ("Hơi nguy hiểm", "Ngồi sát mép đá như có thể trượt ngã.", None),
   ("Được thiên thần giữ", "Thiên thần ngồi ngay sau như đang đỡ.", None),
   ("Mình chưa để ý", "Thử nhìn góc dưới bên phải nhé.", None),
 ], fb="Vị trí của nhân vật cũng có thể kể một câu chuyện về sự che chở.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Hai em bé hướng về nhau qua một khoảng trống. Bạn thấy khoảng trống ấy thế nào?", [
   ("Như một khoảng cách cần vượt qua", "Hai em gần nhau mà vẫn có khoảng cách.", None),
   ("Như một sân khấu nhỏ", "Khoảng trống là nơi cuộc gặp diễn ra.", None),
   ("Mình chưa để ý", "Thử nhìn khoảng giữa hai em bé nhé.", None),
 ], fb="Khoảng trống giữa hai nhân vật cũng là một phần câu chuyện.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nếu hai em bé đổi chỗ cho nhau, bạn nghĩ câu chuyện có còn như cũ không?", [
   ("Ý nghĩa sẽ thay đổi", "Vị trí và cử chỉ của mỗi em đều có lý do.", b("BRANCH_3A")),
   ("Vẫn giống nhau", "Với bạn, hai em có vai trò như nhau.", b("BRANCH_3A")),
   ("Mình muốn biết hai em là ai", "Mình cùng tìm hiểu câu chuyện phía sau nhé.", b("BRANCH_3D")),
 ], fb="Thử đổi chỗ nhân vật giúp thấy rõ vai trò của từng người."),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn những vách đá và phong cảnh xa phía sau nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Vách đá lởm chởm", "Những khối đá cao, tối, có hình thù kỳ lạ.", q("Q2D.2_A")),
   ("Khoảng hở nhìn ra núi xa", "Qua khe đá thấy núi xanh xa mờ.", q("Q2D.2_B")),
   ("Cây cỏ và hoa", "Cây cỏ, hoa nhỏ mọc giữa khe đá và dưới chân.", q("Q2D.2_C")),
   ("Mặt nước phía dưới", "Góc dưới có một vũng nước nhỏ.", q("Q2D.2_C")),
 ], fb="Khung cảnh đá là điều đặt tên cho bức tranh."),
 "Q2D.2_A": Q("Bạn thử nhìn những vách đá: tối, sắc, vươn lên cao. Chúng gợi cho bạn cảm giác gì?", [
   ("Hoang dã, nguyên sơ", "Như thiên nhiên chưa có bàn tay con người.", None),
   ("Che chở", "Như những bức tường bảo vệ những người bên trong.", None),
   ("Hơi đáng sợ", "Đá tối và nhọn có thể gợi cảm giác bất an.", None),
   ("Như một nhà thờ tự nhiên", "Những khối đá vươn cao như mái vòm của một thánh đường.", None),
 ], fb="Đá trong tranh vừa có thể là nơi trú ẩn, vừa có thể là thử thách.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Những nhân vật dịu dàng được đặt giữa một nơi rất hoang dã. Bạn thấy sự đối lập ấy thế nào?", [
   ("Làm họ nổi bật", "Sự mềm mại nổi bật trên nền đá cứng.", None),
   ("Như họ đang lánh nạn", "Như một gia đình đang trú ẩn nơi xa xôi.", None),
   ("Hơi lạc lõng", "Với bạn, những nhân vật mềm mại không hợp với đá cứng.", None),
   ("Như một thế giới mới", "Như thế giới vừa mới được tạo ra.", None),
 ], fb="Đặt sự dịu dàng giữa nơi hoang dã là một lựa chọn bất ngờ của họa sĩ.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Qua khe đá, phía xa là núi xanh mờ trong sương. Bạn thấy khoảng xa ấy khác gì so với hang đá?", [
   ("Sáng hơn, nhẹ hơn", "Phía xa sáng và nhẹ, trái với đá tối gần.", None),
   ("Như một giấc mơ", "Núi xa mờ ảo như không có thật.", None),
   ("Như một lối thoát", "Khoảng xa như mở ra một con đường.", None),
 ], fb="Khoảng xa mờ xanh là cách họa sĩ tạo chiều sâu cho bức tranh.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Núi gần thì tối và rõ, núi xa thì xanh và mờ. Bạn có từng thấy cảnh như vậy ngoài đời không?", [
   ("Có, khi nhìn núi từ xa", "Núi xa ngoài đời cũng xanh và mờ vì không khí.", None),
   ("Có, trong sương sớm", "Sương làm mọi thứ ở xa nhạt đi.", None),
   ("Mình chưa để ý", "Lần tới đứng trước núi, thử để ý nhé.", None),
 ], fb="Họa sĩ quan sát rất kỹ cách không khí làm mờ những thứ ở xa.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Bạn thử tìm những cây cỏ, bông hoa nhỏ mọc giữa đá và dưới chân các nhân vật. Bạn thấy họa sĩ vẽ chúng thế nào?", [
   ("Rất tỉ mỉ, như thật", "Từng chiếc lá, từng cánh hoa đều được quan sát kỹ.", None),
   ("Như điểm xuyết", "Những mảng xanh nhỏ làm đá bớt khô cằn.", None),
   ("Mình không thấy rõ", "Cây cỏ khá tối, thử phóng to phía dưới chân các nhân vật nhé.", None),
 ], fb="Leonardo là người quan sát cây cỏ rất kỹ, và điều ấy hiện rõ trong tranh.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Cây cỏ mọc lên từ đá cứng. Bạn thấy hình ảnh ấy gợi gì?", [
   ("Sự sống mạnh mẽ", "Sự sống tìm được đường đi ngay cả nơi khó khăn.", None),
   ("Sự dịu dàng giữa khắc nghiệt", "Như những nhân vật dịu dàng giữa hang đá.", None),
   ("Chỉ là chi tiết thiên nhiên", "Với bạn, đó chỉ là cây cỏ.", None),
 ], fb="Một chi tiết thiên nhiên có thể lặp lại ý nghĩa của cả bức tranh.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách bốn nhân vật được sắp xếp nhé. Bạn thấy họ tạo thành hình gì?", [
   ("Một hình tam giác", "Người mẹ ở đỉnh, các nhân vật khác ở hai góc đáy.", None),
   ("Một vòng tròn", "Những ánh mắt và bàn tay nối thành một vòng.", None),
   ("Hai cặp đối nhau", "Người mẹ với em bé trái, thiên thần với em bé phải.", None),
   ("Mình chưa thấy hình gì", "Thử nheo mắt, nối đầu người mẹ với hai em bé ở hai góc dưới nhé.", None),
 ], fb="Hình tam giác là một bố cục Leonardo rất ưa dùng.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Xanh lam của áo người mẹ", "Một mảng xanh đậm ở giữa.", None),
   ("Đỏ của áo thiên thần", "Một mảng đỏ ấm bên phải.", None),
   ("Màu da sáng", "Những làn da sáng nổi trên nền tối.", None),
   ("Nâu tối của đá", "Màu đá tối chiếm phần lớn nền.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt người mẹ", "Gương mặt người mẹ sáng dịu ở giữa.", q("Q2E.3_A")),
   ("Hai em bé", "Làn da hai em bé sáng nổi bật.", q("Q2E.3_A")),
   ("Khoảng trời qua khe đá", "Khe sáng phía xa sau các nhân vật.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn đường viền các nhân vật nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu lên các nhân vật nhưng không lên đá phía sau. Bạn thấy điều đó làm gì?", [
   ("Tách nhân vật khỏi nền", "Nhân vật sáng nổi trên đá tối.", None),
   ("Như có ánh sáng thiêng", "Như ánh sáng chỉ dành cho họ.", None),
   ("Tạo chiều sâu", "Sáng phía trước, tối phía sau.", None),
 ], fb="Ánh sáng có chủ đích là cách họa sĩ nói điều gì quan trọng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Qua khe đá, ánh sáng mờ xanh của khoảng trời xa. Bạn thấy điều đó gợi gì?", [
   ("Một thế giới bên ngoài", "Bên ngoài hang đá có một thế giới khác.", None),
   ("Hy vọng", "Ánh sáng xa như một lời hứa.", None),
   ("Chiều sâu", "Khoảng sáng xa làm bức tranh sâu hơn.", None),
 ], fb="Một khe sáng xa là cách mở bức tranh ra thế giới.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn đường viền của các nhân vật: chúng có rõ ràng không?", [
   ("Không, rất mềm và mờ", "Các đường viền hòa vào bóng tối như khói.", None),
   ("Có, khá rõ", "Thử nhìn lại phần vai, phần tóc nhé, chúng mờ dần vào nền.", None),
   ("Lúc rõ lúc mờ", "Chỗ sáng thì rõ hơn, chỗ tối thì mờ hơn.", None),
 ], fb="Không có đường viền cứng là đặc trưng của kỹ thuật mà Leonardo nổi tiếng.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về kỹ thuật vẽ mờ", "C4")),
 "Q2E.4": Q("Bức tranh này chưa từng được phục chế, nên lớp màu đã ngả tối theo thời gian. Bạn nghĩ điều đó ảnh hưởng thế nào?", [
   ("Làm tranh thêm bí ẩn", "Bóng tối làm mọi thứ thêm sâu và khó đoán.", None),
   ("Làm khó nhìn chi tiết", "Nhiều chi tiết đã chìm trong tối.", None),
   ("Làm mình tò mò về màu gốc", "Mình muốn biết bức tranh từng tươi sáng thế nào.", None),
 ], fb="Thời gian cũng là một người họa sĩ thầm lặng trên mỗi bức tranh.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi tranh có được phục chế không", "C1")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Người mẹ nhìn xuống em bé, còn thiên thần nhìn ra người xem. Bạn thấy hai ánh mắt ấy dẫn mình đi đâu?",
   "Nếu thiên thần cũng nhìn xuống như người mẹ, bạn nghĩ mình có còn cảm thấy được mời vào không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Thiên thần chỉ về em bé bên trái, em bé bên phải giơ tay ban phép. Bạn thấy những cử chỉ ấy nói với nhau điều gì?",
   "Nếu thiên thần chỉ về em bé bên phải, bạn nghĩ câu chuyện sẽ thay đổi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Người mẹ ôm một em bé và che chở em bé kia. Bạn thấy bà nối hai em lại với nhau thế nào?",
   "Nếu người mẹ chỉ ôm một em bé, bạn nghĩ bức tranh có còn cân đối không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Một người mẹ dịu dàng giữa những vách đá tối. Bạn thấy hang đá là nơi trú ẩn hay một thử thách?",
   "Nếu cảnh này diễn ra trong một căn phòng sang trọng, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Đá gần tối, núi xa sáng. Bạn thấy ánh sáng và khung cảnh cùng nhau tạo nên không khí gì?",
   "Nếu cả hang đá được chiếu sáng rõ, bạn nghĩ bức tranh có còn bí ẩn không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Hai em bé là chỗ sáng ở hai góc dưới của hình tam giác. Bạn thấy ánh sáng nối hai em thế nào?",
   "Nếu hai em bé ngồi sát nhau ở giữa, bạn nghĩ bố cục tam giác có còn không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chính của bức tranh là gì?", [
   ("Dịu dàng", "Những cử chỉ che chở, ánh sáng mềm.", q("Q3A.2_A")),
   ("Bí ẩn", "Những bàn tay chỉ trỏ và ánh mắt khó đoán.", q("Q3A.2_B")),
   ("Thành kính", "Em bé chắp tay, em bé ban phép lành.", q("Q3A.2_C")),
   ("Bình yên", "Một nơi trú ẩn tĩnh lặng giữa đá.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Mỗi nhân vật một cảm xúc khác nhau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự dịu dàng hiện rõ nhất ở ai?", [
   ("Người mẹ", "Vòng tay và ánh mắt của bà.", None),
   ("Thiên thần", "Gương mặt mềm mại và bàn tay đỡ em bé.", None),
   ("Hai em bé", "Sự ngây thơ của tuổi thơ.", None),
 ], fb="Sự dịu dàng có thể đọc qua nhiều nhân vật khác nhau.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bí ẩn đến từ đâu, theo bạn?", [
   ("Từ ánh mắt thiên thần", "Ánh mắt nhìn ra như biết điều gì.", None),
   ("Từ những bàn tay", "Những cử chỉ không lời khó hiểu.", None),
   ("Từ hang đá tối", "Một nơi kỳ lạ cho cuộc gặp gỡ.", None),
 ], fb="Sự bí ẩn là một trong những điều khiến tranh Leonardo hấp dẫn.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bí ẩn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Ngón tay thiên thần", "Ngón tay chỉ như một câu hỏi.", q("Q3A.4")),
   ("Bàn tay người mẹ lơ lửng", "Bàn tay dừng lại giữa không trung.", q("Q3A.4")),
   ("Khe sáng xa", "Khe sáng xa như một nơi chưa ai biết, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự thành kính hiện ra rõ nhất ở đâu?", [
   ("Em bé chắp tay", "Một em bé đang cầu nguyện.", None),
   ("Em bé ban phép lành", "Một em bé đáp lại lời cầu.", None),
   ("Ánh mắt cúi của người mẹ", "Một sự khiêm nhường lặng lẽ.", None),
 ], fb="Sự thành kính trong tranh được diễn tả qua những cử chỉ rất nhỏ.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự bình yên đến từ đâu, theo bạn?", [
   ("Từ hang đá che chở", "Đá như những bức tường bảo vệ.", None),
   ("Từ ánh sáng dịu", "Không có ánh sáng gắt, mọi thứ êm ả.", None),
   ("Từ các nhân vật lặng im", "Không ai cử động mạnh, không ai nói.", None),
 ], fb="Sự bình yên làm bức tranh như một nơi để nghỉ ngơi của ánh mắt.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so các nhân vật, bạn thấy mỗi người mang cảm xúc gì?", [
   ("Người mẹ dịu dàng, thiên thần bí ẩn", "Hai người lớn mang hai vẻ khác nhau.", None),
   ("Hai em bé thành kính", "Hai em bé như đang làm một nghi lễ.", None),
   ("Mình chưa so được", "Thử nhìn từng nhân vật một nhé.", None),
 ], fb="So các nhân vật là cách thấy mỗi người rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người mẹ", "Mình cùng quay lại người phụ nữ áo xanh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Ánh mắt thiên thần", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Nơi trú ẩn giữa đá", "Mình cùng nghĩ về hang đá nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một cuộc gặp gỡ. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Cuộc gặp gỡ của hai em bé", "Hai em bé gặp nhau giữa hang đá.", None),
   ("Sự che chở", "Một người mẹ che chở tất cả.", None),
   ("Một bí ẩn", "Một điều mà người xem phải tự đi tìm.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Sự dịu dàng đủ rõ để nhiều người cùng cảm nhận.", None),
   ("Có lẽ khác", "Một bức tranh mờ ảo sẽ được mỗi người đọc một kiểu.", None),
   ("Người xem bản London sẽ thấy khác", "Một nhận xét tinh: hai bản có những khác biệt nhỏ.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Thiên thần là nhân vật duy nhất nhìn ra phía bạn, trong khi tay lại chỉ vào trong tranh. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người được dẫn đường", "Thiên thần nhìn mình rồi chỉ cho mình nhìn vào trong.", q("Q3B.2_A")),
   ("Người được chọn để thấy", "Như mình được phép chứng kiến cuộc gặp gỡ.", q("Q3B.2_B")),
   ("Người ngoài cuộc", "Mọi người khác không để ý tới mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Một nhân vật nhìn ra là cánh cửa đưa người xem vào câu chuyện."),
 "Q3B.2_A": Q("Nếu thiên thần là người dẫn đường, bạn nghĩ thiên thần muốn bạn nhìn thấy điều gì trước tiên?", [
   ("Em bé bên trái", "Ngón tay chỉ về em bé đang chắp tay.", None),
   ("Cuộc gặp của hai em bé", "Mối quan hệ giữa hai em là điều quan trọng nhất.", None),
   ("Người mẹ", "Người mẹ là trung tâm của mọi thứ.", None),
 ], fb="Đi theo chỉ dẫn của nhân vật là một cách đọc tranh thú vị.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Cảm giác được chọn để chứng kiến một khoảnh khắc thiêng liêng là thế nào với bạn?", [
   ("Xúc động", "Một đặc ân được nhìn thấy điều quý giá.", None),
   ("Hơi bối rối", "Mình không chắc mình nên làm gì.", None),
   ("Tò mò", "Mình muốn hiểu thêm điều đang diễn ra.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Là người ngoài cuộc, bạn thấy mình gần hay xa cảnh trong hang đá?", [
   ("Xa, vì không ai nhìn mình", "Một khoảng cách lặng lẽ.", None),
   ("Gần, vì thiên thần đã nhìn mình", "Một ánh mắt đủ kéo mình lại gần.", None),
   ("Vừa gần vừa xa", "Gần nhờ ánh mắt, xa vì hang đá kín.", None),
 ], fb="Khoảng cách giữa người xem và tranh cũng là một phần ý nghĩa.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng thiên thần có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn kìa", "Một câu hợp với ngón tay đang chỉ.", None),
   ("Bạn có hiểu không?", "Một câu hỏi về điều bí ẩn trong tranh.", None),
   ("Mình không đoán được", "Một gương mặt như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Ở bản London, thiên thần không nhìn ra và không chỉ tay. Bạn nghĩ người xem bản ấy có cảm giác khác không?", [
   ("Có, ít được mời vào hơn", "Không có ánh mắt nhìn ra, người xem đứng ngoài nhiều hơn.", None),
   ("Có, nhưng vẫn thấy dịu dàng", "Sự dịu dàng vẫn còn dù không có lời mời.", None),
   ("Mình muốn biết thêm về bản kia", "Mình cùng tìm hiểu câu chuyện hai phiên bản nhé.", None),
 ], fb="So sánh hai phiên bản giúp thấy một ánh mắt có sức mạnh lớn thế nào.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi hai bản khác nhau", "C3")),
}

B3C = {
 "Q3C.1": Q("Bốn nhân vật dịu dàng ngồi giữa những vách đá hoang dã. Bạn nghĩ hang đá ấy là gì với họ?", [
   ("Một nơi trú ẩn", "Như một mái nhà tự nhiên che chở họ.", q("Q3C.2_A")),
   ("Một nơi bí mật", "Một nơi xa xôi, tách khỏi thế giới.", q("Q3C.2_B")),
   ("Một thế giới nguyên sơ", "Như một thế giới vừa mới bắt đầu.", q("Q3C.2_C")),
 ], fb="Nơi chốn trong tranh thường kể phần câu chuyện mà nhân vật không nói."),
 "Q3C.2_A": Q("Nghĩ về một nơi bạn thấy bình yên nhất, nơi ấy có giống hang đá trong tranh không?", [
   ("Có, cũng yên tĩnh như vậy", "Một nơi kín đáo luôn mang lại cảm giác an toàn.", None),
   ("Có, nhưng không hoang dã", "Nơi trú ẩn của mình có lẽ ấm cúng hơn.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu đây là một nơi bí mật, bạn nghĩ vì sao các nhân vật lại ở đó?", [
   ("Để lánh xa thế giới", "Có lẽ họ cần một nơi an toàn.", None),
   ("Để gặp nhau", "Hang đá là nơi hai em bé gặp nhau.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, câu chuyện vẫn còn bí ẩn.", None),
 ], fb="Một nơi bí mật làm cuộc gặp gỡ thêm đặc biệt.", d=q("Q3C.3"),
    **trig("Người dùng hỏi các nhân vật là ai", "C2")),
 "Q3C.2_C": Q("Nếu hang đá là một thế giới nguyên sơ, bạn thấy các nhân vật mang đến điều gì cho nó?", [
   ("Sự sống", "Như những sinh linh đầu tiên giữa đá.", None),
   ("Ánh sáng", "Họ là những điểm sáng duy nhất trong hang.", None),
   ("Sự dịu dàng", "Sự mềm mại giữa đá cứng.", None),
 ], fb="Đặt con người giữa thiên nhiên nguyên sơ là một cách nói về khởi đầu.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về hang đá như một nơi trú ẩn. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ấm áp hơn", "Hang đá tối giờ như một mái nhà.", b("BRANCH_3E")),
   ("Mình thấy nó bí ẩn hơn", "Một nơi xa xôi càng làm câu chuyện khó đoán.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại vách đá", "Mình cùng quay lại vách đá và phong cảnh nhé.", b("BRANCH_2D")),
 ], fb="Nhìn các nhân vật cùng nơi chốn của họ thường làm bức tranh trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Các nhân vật là ai?", "", q("Q3D.2_A"), {"context": ["C2"]}),
   ("Vì sao có hai bức tranh giống nhau?", "", q("Q3D.2_B"), {"context": ["C1", "C7"]}),
   ("Hai bản khác nhau thế nào?", "", q("Q3D.2_C"), {"context": ["C3", "C4"]}),
   ("Ai đặt vẽ bức tranh?", "", q("Q3D.2_D"), {"context": ["C5", "C8"]}),
   ("Có chuyện tranh chấp gì không?", "", q("Q3D.2_E"), {"context": ["C6"]}),
   ("Có gì giấu dưới lớp sơn không?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết em bé bên trái là cậu bé Gioan và em bé bên phải là Chúa Hài Đồng, bạn nhìn lại hai cử chỉ có thấy khác không?", [
   ("Có, giờ cử chỉ rõ nghĩa hơn", "Em bé chắp tay và em bé ban phép giờ đã có tên.", S4),
   ("Mình muốn nhìn lại hai em", "Mình cùng quay lại hai em bé nhé.", b("BRANCH_2C")),
   ("Cảm nhận vẫn như trước", "Những gì bạn thấy bằng mắt đã đủ để cảm nhận.", S4),
 ], fb="Tên gọi giúp hiểu, nhưng cảm nhận của bạn vẫn là điểm khởi đầu."),
 "Q3D.2_B": Q("Một họa sĩ vẽ hai lần cùng một bức tranh. Bạn nghĩ điều đó thế nào?", [
   ("Thú vị", "Giống như hai bản nháp của cùng một ý tưởng.", S4),
   ("Lạ", "Họa sĩ hiếm khi vẽ lại y hệt một bức tranh.", S4),
   ("Mình muốn biết bản nào hay hơn", "Mỗi bản có những điểm riêng, khó so hơn kém.", S4),
 ], fb="Hai phiên bản là một bí ẩn lớn trong sự nghiệp của Leonardo."),
 "Q3D.2_C": Q("Ánh mắt và ngón tay thiên thần là khác biệt lớn nhất giữa hai bản. Bạn có muốn nhìn lại thiên thần không?", [
   ("Có", "Mình cùng quay lại thiên thần áo đỏ nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Một chi tiết nhỏ có thể làm hai bức tranh gần giống nhau trở nên rất khác."),
 "Q3D.2_D": Q("Hợp đồng yêu cầu vẽ Đức Mẹ với hai nhà tiên tri, nhưng Leonardo vẽ một cảnh khác hẳn. Bạn nghĩ sao về điều đó?", [
   ("Leonardo rất tự do", "Ông làm theo ý mình hơn là theo hợp đồng.", S4),
   ("Hơi liều", "Không làm đúng hợp đồng dễ dẫn tới tranh chấp.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Sự tự do của người nghệ sĩ đôi khi là nguồn của những kiệt tác và cả rắc rối."),
 "Q3D.2_E": Q("Tranh chấp tiền công kéo dài nhiều năm, phải nhờ cả công tước. Bạn thấy chuyện ấy thế nào?", [
   ("Rất đời thường", "Danh họa cũng phải đòi tiền công như mọi người.", S4),
   ("Đáng tiếc", "Một kiệt tác mà lại gắn với chuyện tranh cãi.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Những câu chuyện đời thường làm người nghệ sĩ trở nên gần gũi hơn."),
 "Q3D.2_F": Q("Dưới lớp sơn bản London có một bản phác của bức tranh khác. Bạn thấy điều đó thế nào?", [
   ("Rất thú vị", "Một bức tranh giấu một bức tranh.", None),
   ("Cho thấy họa sĩ thay đổi ý", "Leonardo cũng có lúc đổi ý giữa chừng.", None),
   ("Mình muốn biết bức tranh ẩn trông ra sao", "Các nhà nghiên cứu cũng đã thử tái tạo lại nó.", None),
 ], fb="Những lớp ẩn dưới tranh cho ta nhìn vào suy nghĩ của người họa sĩ.", d=S4),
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
   ("Qua mắt em bé chắp tay", "Nhìn từ đó, em bé kia là người mình kính trọng.", None),
   ("Qua mắt em bé ban phép", "Nhìn từ đó, em bé kia là người mình chúc phúc.", None),
   ("Qua mắt người mẹ", "Nhìn từ đó, cả hai em đều cần được che chở.", None),
   ("Qua mắt thiên thần", "Nhìn từ đó, người xem là người cần được dẫn đường.", None),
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
  "Người mẹ là trung tâm nối mọi nhân vật, và bạn đã dừng lại đúng chỗ ấy.",
  "Ánh mắt thiên thần là lời mời bí ẩn nhất, và bạn đã đáp lại nó.",
  "Hai em bé là cuộc gặp gỡ ở trung tâm câu chuyện, bạn đã nhìn thật chậm.",
  "Vách đá và núi xa là chỗ nhiều người lướt qua.",
  "Bạn nhớ cách ánh sáng và bố cục được dựng lên, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
