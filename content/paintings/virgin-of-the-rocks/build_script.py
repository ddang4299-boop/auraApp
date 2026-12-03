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
   ("Bí ẩn", "Bạn cảm thấy sự bí ẩn: ánh sáng mờ, vách đá tối, và những ánh mắt, bàn tay không nói rõ điều gì.", q("Q1.1_A")),
   ("Dịu dàng", "Bạn cảm thấy sự dịu dàng: người mẹ cúi đầu, hai em bé mũm mĩm, ánh sáng mềm trên da.", q("Q1.1_B")),
   ("Hoang dã", "Bạn cảm thấy sự hoang dã: vách đá lởm chởm vây quanh như một hang động giữa núi rừng.", q("Q1.1_C")),
   ("Mờ ảo như trong sương", "Bạn để ý sự mờ ảo: đường viền các nhân vật nhòa vào bóng tối, như nhìn qua một làn khói mỏng.", q("Q1.1_D")),
   ("Yên tĩnh, linh thiêng", "Bạn cảm thấy sự yên tĩnh: không ai nói, không ai cử động mạnh, cả hang đá như đang nín thở.", q("Q1.1_E")),
   ("Hơi u tối", "Bạn để ý vẻ u tối: nền đá nâu sẫm chiếm gần hết khung, chỉ các nhân vật được chiếu sáng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa gọi được cảm xúc cũng không sao, mình cùng nhìn chậm từng nhân vật, rồi cảm nhận sẽ tự đến.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự bí ẩn thường đến từ những điều chưa được giải thích. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ánh mắt thiên thần nhìn ra", "Bạn để ý ánh mắt thiên thần: người duy nhất nhìn thẳng ra phía người xem, như biết điều gì đó.", b("BRANCH_2B")),
   ("Những bàn tay chỉ trỏ", "Bạn để ý những bàn tay: tay chỉ, tay giơ, tay chắp, tay xòe, như một cuộc trò chuyện không lời.", b("BRANCH_2C")),
   ("Hang đá tối", "Bạn để ý hang đá tối: một nơi rất lạ để những nhân vật dịu dàng như vậy gặp nhau.", b("BRANCH_2D")),
   ("Ánh sáng mờ ảo", "Bạn để ý ánh sáng: nó rọi lên các nhân vật nhưng không rõ đến từ đâu trong hang đá.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo những manh mối của sự bí ẩn ấy nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự dịu dàng thường hiện ra qua những cử chỉ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Người mẹ cúi xuống", "Bạn để ý người mẹ: đầu cúi, mắt nhìn xuống, một cánh tay ôm lấy em bé bên trái.", b("BRANCH_2A")),
   ("Hai em bé mũm mĩm", "Bạn để ý hai em bé: tròn trịa, da sáng, một em quỳ chắp tay, một em ngồi giơ tay.", b("BRANCH_2C")),
   ("Gương mặt thiên thần", "Bạn để ý gương mặt thiên thần: nghiêng đầu, môi khẽ cười, những lọn tóc xoăn mềm.", b("BRANCH_2B")),
   ("Ánh sáng nhẹ trên da", "Bạn để ý ánh sáng trên da: làn da các em bé như tự phát sáng giữa nền đá tối.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nơi sự dịu dàng ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác hoang dã đến từ khung cảnh. Bạn muốn nhìn kỹ phần nào?", [
   ("Những vách đá phía sau", "Bạn chọn vách đá: những khối đá cao, tối, vươn lên như những ngọn tháp kỳ lạ.", b("BRANCH_2D")),
   ("Cây cỏ mọc giữa đá", "Bạn chọn cây cỏ: giữa khe đá và dưới chân các nhân vật có lá, có hoa nhỏ mọc lên.", b("BRANCH_2D")),
   ("Núi xa trong sương", "Bạn chọn núi xa: qua những khe hở phía trên bên trái thấy núi xanh mờ trong sương.", b("BRANCH_2E"), CL),
   ("Những nhân vật giữa nơi hoang dã", "Bạn chọn sự đối lập: những nhân vật mềm mại đặt giữa một nơi đá cứng hoang sơ.", b("BRANCH_2A")),
 ], fb="Mình cùng xem nơi hoang dã ấy được vẽ thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Cảm giác mờ ảo đến từ cách vẽ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Gương mặt các nhân vật", "Bạn để ý gương mặt: sáng chuyển sang tối rất mềm, không có một đường viền cứng nào.", b("BRANCH_2A")),
   ("Núi xa", "Bạn để ý núi xa: xanh nhạt, mờ dần, như nhìn qua hơi nước buổi sớm.", b("BRANCH_2D")),
   ("Toàn bộ bức tranh", "Bạn thấy cả bức tranh mờ ảo: như được phủ một lớp sương mỏng từ trên xuống dưới.", b("BRANCH_2E"), CL),
   ("Thiên thần", "Bạn để ý thiên thần: đôi cánh gần như chìm vào bóng đá, như không hoàn toàn có thật.", b("BRANCH_2B")),
 ], fb="Sự mờ ảo ấy là một kỹ thuật đặc trưng của họa sĩ.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác yên tĩnh, linh thiêng thường đến từ đâu, theo bạn?", [
   ("Từ người mẹ ở giữa", "Bạn thấy sự lặng đến từ người mẹ: ngồi giữa, cúi đầu, như trung tâm tĩnh của bức tranh.", b("BRANCH_2A")),
   ("Từ em bé chắp tay", "Bạn thấy sự lặng ở em bé chắp tay: quỳ gối, hai bàn tay áp vào nhau như đang cầu nguyện.", b("BRANCH_2C")),
   ("Từ hang đá kín", "Bạn thấy sự lặng ở hang đá: kín đáo, tách biệt, như một nơi thế giới bên ngoài không chạm tới.", b("BRANCH_2D")),
   ("Từ ánh sáng dịu", "Bạn thấy sự lặng ở ánh sáng: dịu, không gắt, chỉ chạm nhẹ lên gương mặt và làn da.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lắng nghe sự yên tĩnh ấy trên bức tranh nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Vẻ u tối của nền đá rất đáng để ý. Bạn muốn nhìn vào điều gì trước?", [
   ("Các nhân vật nổi lên trên nền tối", "Bạn muốn xem ánh sáng tách nhân vật khỏi nền: da sáng, áo sáng nổi lên trên đá tối.", b("BRANCH_2E"), CL),
   ("Vách đá tối", "Bạn muốn nhìn vách đá: mình cùng xem những khối đá tối và khe sáng phía sau nhé.", b("BRANCH_2D")),
   ("Thiên thần áo đỏ", "Bạn để ý thiên thần áo đỏ: mảng đỏ ở góc dưới bên phải là chỗ ấm nhất giữa nền tối.", b("BRANCH_2B")),
   ("Áo xanh của người mẹ", "Bạn để ý áo xanh của người mẹ: một mảng xanh đậm ở giữa, gần như hòa vào bóng tối.", b("BRANCH_2A")),
 ], fb="Bóng tối trong tranh có câu chuyện riêng của nó.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người phụ nữ ở giữa", "Bạn chọn người phụ nữ ở giữa: mình cùng nhìn gần gương mặt cúi xuống và đôi tay của bà nhé.", b("BRANCH_2A")),
   ("Nhân vật bên phải", "Bạn chọn nhân vật bên phải: mình cùng nhìn gần ánh mắt và ngón tay của thiên thần áo đỏ nhé.", b("BRANCH_2B")),
   ("Hai nhân vật nhỏ", "Bạn chọn hai nhân vật nhỏ: mình cùng nhìn gần hai em bé, một em chắp tay, một em giơ tay nhé.", b("BRANCH_2C")),
   ("Khung cảnh đá", "Bạn chọn khung cảnh: mình cùng nhìn gần vách đá, cây cỏ và núi xa mờ nhé.", b("BRANCH_2D")),
   ("Ánh sáng và bố cục", "Bạn chọn lùi lại: mình cùng nhìn cách bốn nhân vật và ánh sáng được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ áo xanh ở giữa nhé. Điều gì ở bà giữ mắt bạn lại đầu tiên?", [
   ("Gương mặt cúi xuống", "Bạn để ý gương mặt: nghiêng xuống, mí mắt khép hờ, nhìn về phía em bé bên trái.", q("Q2A.2_A")),
   ("Bàn tay trái giơ ra", "Bạn để ý bàn tay xòe: lơ lửng ngay trên đầu em bé bên phải, như một mái che nhỏ.", q("Q2A.2_B")),
   ("Cánh tay phải ôm em bé", "Bạn để ý cánh tay ôm: vòng qua vai em bé bên trái, kéo em vào gần mình.", q("Q2A.2_C")),
   ("Tấm choàng lót vàng", "Bạn để ý tấm choàng: xanh đậm gần như đen, lật ra một lớp lót vàng sáng ở giữa.", q("Q2A.2_C")),
 ], fb="Người phụ nữ ở giữa là trung tâm nối mọi nhân vật lại với nhau."),
 "Q2A.2_A": Q("Bạn thử nhìn thật lâu vào gương mặt người phụ nữ: mắt cúi, môi khép. Gương mặt ấy gợi cho bạn cảm giác gì?", [
   ("Dịu dàng", "Bạn đọc thấy sự dịu dàng: mắt cúi, khóe môi mềm, một gương mặt hiền hậu của người mẹ.", None),
   ("Trầm tư", "Bạn đọc thấy sự trầm tư: mí mắt khép hờ như bà đang nghĩ về một điều rất sâu.", None),
   ("Buồn nhẹ", "Bạn đọc thấy một nỗi buồn nhẹ: gương mặt không cười, cúi xuống, như mang một điều khó nói.", None),
   ("Bình yên", "Bạn đọc thấy sự bình yên: không một nếp nhăn, không xao động, chỉ có sự lặng lẽ.", None),
 ], fb="Gương mặt mờ ảo kiểu Leonardo luôn để lại nhiều cách đọc.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bạn thử để ý: gương mặt bà không có đường viền rõ, sáng tối chuyển rất mềm. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Như có làn khói phủ", "Bạn thấy như có làn khói: sáng tối chuyển mềm tới mức gương mặt như nhìn qua một lớp sương.", None),
   ("Như đang sống", "Bạn thấy gương mặt như đang sống: không có viền cứng, da như chuyển động theo ánh sáng.", None),
   ("Bí ẩn", "Bạn thấy sự bí ẩn: khi nét mặt không rõ ràng, cảm xúc của bà cũng khó đoán hơn.", None),
 ], fb="Cách vẽ mờ như khói này có một cái tên riêng.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi về kỹ thuật vẽ mờ", "C4")),
 "Q2A.4_A": Q("Nếu phải đặt cho gương mặt người phụ nữ một từ, bạn chọn từ nào?", [
   ("Hiền hậu", "Bạn chọn \"hiền hậu\": mắt cúi, môi mềm, một gương mặt của lòng tốt.", None),
   ("Lặng lẽ", "Bạn chọn \"lặng lẽ\": một gương mặt không cần nói gì, chỉ nhìn xuống.", None),
   ("Che chở", "Bạn chọn \"che chở\": gương mặt đi cùng hai cánh tay, một ôm, một xòe trên đầu hai em.", None),
   ("Mơ hồ", "Bạn chọn \"mơ hồ\": nét mặt nhòa trong sáng tối, khó nắm bắt điều bà đang nghĩ.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Mình đã phóng to bàn tay trái của người phụ nữ trên màn hình rồi đó: xòe ra, lơ lửng ngay trên đầu em bé bên phải. Cử chỉ ấy gợi cho bạn điều gì?", [
   ("Che chở", "Bạn thấy sự che chở: bàn tay xòe ra như một mái che lơ lửng trên đầu em bé.", None),
   ("Ban phúc", "Bạn thấy một lời chúc phúc: bàn tay mở ra phía trên, như ban điều tốt lành xuống.", None),
   ("Như đang dừng lại", "Bạn thấy bàn tay như dừng lại: định chạm mà chưa chạm, giữ một khoảng cách rất nhỏ.", None),
 ], fb="Bàn tay giơ ra là một trong những cử chỉ quan trọng nhất của bức tranh.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ngay dưới bàn tay bà là ngón tay chỉ của thiên thần và bàn tay giơ lên của em bé. Bạn thấy những bàn tay ấy tạo thành gì?", [
   ("Một chuỗi nối nhau", "Bạn thấy một chuỗi: bàn tay bà ở trên, ngón tay thiên thần ở giữa, bàn tay em bé ở dưới.", None),
   ("Một cuộc trò chuyện không lời", "Bạn thấy một cuộc trò chuyện không lời: mỗi bàn tay như một câu nói hướng về người khác.", None),
   ("Mình chưa thấy chúng gần nhau", "Chưa thấy cũng dễ hiểu: bạn thử nhìn khoảng giữa bức tranh, ngay bên phải người mẹ nhé.", None),
 ], fb="Những bàn tay xếp chồng lên nhau là trung tâm bí ẩn của bức tranh.", d=q("Q2A.4_B")),
 "Q2A.4_B": Q("Mình đã phóng to cổ áo người phụ nữ trên màn hình rồi đó: tấm choàng xanh được giữ bằng một chiếc trâm tròn nhỏ. Nhìn gần, bạn thấy chiếc trâm thế nào?", [
   ("Lấp lánh như một viên ngọc", "Bạn để ý một điểm sáng nhỏ trên trâm, như ánh sáng bắt vào một viên đá quý giữa nền áo tối.", None),
   ("Giản dị, gần như chìm vào áo", "Bạn thấy chiếc trâm nhỏ và tối, không phô trương, hợp với dáng cúi đầu lặng lẽ của bà.", None),
   ("Như một điểm giữa", "Bạn thấy chiếc trâm nằm ngay giữa ngực, như tâm điểm nhỏ của cả hình tam giác.", None),
   ("Mình không chắc", "Không sao, bạn thử tìm chỗ tấm choàng xanh gặp nhau ngay dưới cổ bà nhé.", None),
 ], fb="Một chi tiết nhỏ trên áo có thể là nơi ánh sáng dừng lại lâu nhất.", d=b("BRANCH_3B")),
 "Q2A.2_C": Q("Tay phải bà ôm lấy em bé bên trái, tay trái giơ trên em bé bên phải. Bà đang gắn với ai nhiều hơn?", [
   ("Em bé bên trái", "Bạn thấy bà gắn với em bé bên trái: cánh tay ôm qua vai, ánh mắt cũng cúi về phía em.", None),
   ("Em bé bên phải", "Bạn thấy bà gắn với em bé bên phải: bàn tay xòe che chở hướng hẳn về em ấy.", None),
   ("Cả hai như nhau", "Bạn thấy cả hai như nhau: một tay ôm, một tay che, bà như vòng tay ôm lấy cả hai.", None),
 ], fb="Người mẹ như một mái vòm bao bọc tất cả các nhân vật.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bà ở giữa, cao nhất, hai tay vươn ra hai bên. Bạn thấy dáng ấy giống hình gì?", [
   ("Một hình tam giác", "Bạn thấy một hình tam giác: đầu bà ở đỉnh, hai em bé và thiên thần ở hai góc đáy.", b("BRANCH_3C")),
   ("Một mái che", "Bạn thấy một mái che: hai cánh tay bà vươn ra như mái nhà phủ lên các em bé.", b("BRANCH_3C")),
   ("Mình muốn nhìn lại bố cục", "Bạn muốn lùi lại: mình cùng nhìn cách bốn nhân vật được sắp xếp trong hang đá nhé.", b("BRANCH_2E")),
 ], fb="Hình khối ẩn trong dáng người tạo nên sự vững chãi cho bức tranh."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn thiên thần áo đỏ ở bên phải nhé. Điều gì ở thiên thần thu hút bạn đầu tiên?", [
   ("Ánh mắt nhìn ra ngoài", "Bạn để ý ánh mắt: thiên thần là nhân vật duy nhất quay ra nhìn thẳng phía người xem.", q("Q2B.2_A")),
   ("Ngón tay chỉ", "Bạn để ý ngón tay: một ngón trỏ duỗi thẳng, chỉ về phía em bé đang chắp tay bên trái.", q("Q2B.2_B")),
   ("Áo choàng đỏ", "Bạn để ý áo choàng đỏ: mảng màu ấm nhất trong tranh, ở góc dưới bên phải.", q("Q2B.2_C")),
   ("Gương mặt mềm mại", "Bạn để ý gương mặt: mềm mại, tóc xoăn, vừa như trai vừa như gái, khó gọi tên.", q("Q2B.2_A")),
 ], fb="Thiên thần là người dẫn đường bí ẩn của bức tranh."),
 "Q2B.2_A": Q("Bạn thử nhìn ánh mắt thiên thần: hướng ra ngoài, như nhìn thẳng vào bạn. Bạn cảm thấy thế nào?", [
   ("Như được mời vào", "Bạn cảm thấy được mời vào: ánh mắt ấy như mời người xem bước vào hang đá.", None),
   ("Như bị quan sát", "Bạn cảm thấy bị quan sát: như thiên thần biết rằng mình đang đứng nhìn.", None),
   ("Như được nhắc nhở", "Bạn cảm thấy được nhắc nhở: như thiên thần muốn mình chú ý tới điều ngón tay đang chỉ.", None),
   ("Bối rối", "Bạn thấy bối rối: một ánh nhìn thẳng từ trong tranh có thể làm người xem lúng túng.", None),
 ], fb="Ánh mắt nhìn ra là sợi dây nối người xem với câu chuyện bên trong.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi về hai bản khác nhau", "C3")),
 "Q2B.3_A": Q("Thiên thần nhìn ra phía bạn, còn mọi người khác nhìn nhau. Bạn nghĩ vì sao thiên thần lại khác?", [
   ("Thiên thần là người kể chuyện", "Bạn thấy thiên thần là người kể chuyện: như người dẫn chuyện quay ra nói với khán giả.", None),
   ("Thiên thần biết điều người khác chưa biết", "Bạn thấy thiên thần biết một bí mật: ánh mắt nhìn ra như chứa điều người khác chưa biết.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này còn mở, bạn cứ giữ nó lại: thử nhìn lại ánh mắt ấy sau khi xem hết các nhân vật nhé.", None),
 ], fb="Một nhân vật nhìn ra ngoài thường là người kết nối hai thế giới.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Bạn thử dõi theo ngón tay của thiên thần: nó chỉ về phía em bé bên trái. Bạn nghĩ thiên thần muốn nói gì?", [
   ("Hãy nhìn em bé kia", "Bạn nghe thấy \"hãy nhìn em bé kia\": ngón tay như đang giới thiệu em bé bên trái với người xem.", None),
   ("Em bé kia là người đặc biệt", "Bạn thấy ngón tay nhấn mạnh: em bé đang chắp tay kia là người có vai trò đặc biệt.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: một ngón tay chỉ mà không có lời vẫn là một bí ẩn của bức tranh.", None),
 ], fb="Ngón tay chỉ là một trong những chi tiết khác biệt giữa hai phiên bản của bức tranh.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Nếu thiên thần không chỉ tay mà chỉ ngồi yên, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất một manh mối", "Bạn thấy sẽ mất một manh mối: không còn ai dẫn mắt người xem tới em bé bên trái.", None),
   ("Yên tĩnh hơn", "Bạn thấy sẽ yên tĩnh hơn: bớt một chuyển động, hang đá sẽ càng lặng.", None),
   ("Không khác mấy", "Với bạn, ánh mắt đã đủ nói thay: thiên thần không cần chỉ tay cũng đã kéo người xem vào.", None),
 ], fb="Thử bỏ một cử chỉ là cách thấy cử chỉ ấy quan trọng thế nào.", d=b("BRANCH_3B"),
    **cond("Người dùng muốn biết về phiên bản thứ hai", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Áo choàng đỏ của thiên thần là mảng màu ấm nhất trong tranh. Bạn thấy nó làm gì cho bức tranh?", [
   ("Làm bên phải nổi bật", "Bạn thấy màu đỏ kéo mắt sang phải: một mảng ấm giữa đá tối, ngay sau lưng em bé.", None),
   ("Cân với áo xanh người mẹ", "Bạn thấy đỏ cân với xanh: áo đỏ thiên thần và áo xanh người mẹ thành một cặp đối nhau.", None),
   ("Mình chưa để ý màu đỏ", "Chưa để ý cũng không sao: bạn thử nheo mắt, mảng đỏ ở góc dưới bên phải sẽ hiện ra rõ nhất.", None),
   ("Làm bức tranh ấm hơn", "Bạn thấy hơi ấm: một chút đỏ làm cả hang đá lạnh lẽo bớt u tối.", None),
 ], fb="Một mảng màu ấm giữa nền lạnh luôn thu hút ánh nhìn.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Mình đã phóng to gương mặt thiên thần trên màn hình rồi đó: những lọn tóc xoăn, đầu hơi nghiêng, khóe môi khẽ nhếch. Nhìn gần, bạn thấy gương mặt ấy thế nào?", [
   ("Như đang mỉm cười", "Bạn để ý khóe môi hơi nhếch lên, một nụ cười rất khẽ như đang giữ một điều chưa nói.", None),
   ("Không rõ là trai hay gái", "Bạn thấy những nét mềm, mái tóc dài, gương mặt nằm giữa hai giới, khó gọi tên.", None),
   ("Như đang quay lại nhìn mình", "Bạn để ý đầu nghiêng qua vai, như thiên thần vừa ngoái lại khi nghe thấy người xem.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn đôi mắt rồi nhìn xuống khóe miệng của thiên thần nhé.", None),
 ], fb="Nhìn gần một gương mặt giúp mình thấy cảm xúc nằm ở những nét rất nhỏ.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn hai em bé phía dưới nhé. Điều gì ở hai em thu hút bạn đầu tiên?", [
   ("Em bé bên trái chắp tay", "Bạn để ý em bé bên trái: quỳ một gối, hai tay chắp lại, hướng về em bé bên phải.", q("Q2C.2_A")),
   ("Em bé bên phải giơ tay", "Bạn để ý em bé bên phải: ngồi trên đất, giơ hai ngón tay lên hướng về em bé kia.", q("Q2C.2_B")),
   ("Hai em nhìn nhau", "Bạn để ý ánh nhìn: hai em hướng về nhau qua một khoảng trống giữa tranh.", q("Q2C.2_C")),
   ("Em bé bên phải ngồi sát mép đá", "Bạn để ý vị trí: em bé bên phải ngồi sát mép đá, ngay trên mặt nước phía dưới.", q("Q2C.2_B")),
 ], fb="Hai em bé là trung tâm của cuộc gặp gỡ."),
 "Q2C.2_A": Q("Mình đã phóng to em bé bên trái trên màn hình rồi đó: quỳ một gối, hai tay chắp lại, hướng về em bé kia. Em bé ấy đang làm gì, theo bạn?", [
   ("Cầu nguyện", "Bạn thấy em đang cầu nguyện: quỳ gối, hai bàn tay áp vào nhau, mắt hướng về em bé kia.", None),
   ("Chào hỏi", "Bạn thấy một lời chào: hai tay chắp lại như một cách chào rất trang trọng.", None),
   ("Tỏ lòng kính trọng", "Bạn thấy sự kính trọng: em quỳ xuống trước em bé kia, như trước một người lớn hơn mình.", None),
 ], fb="Một em bé chắp tay trước một em bé khác là chi tiết rất đáng để ý.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi hai em bé là ai", "C2")),
 "Q2C.3_A": Q("Một em bé cầu nguyện trước một em bé khác. Bạn nghĩ điều đó nói gì về em bé được cầu nguyện?", [
   ("Em ấy đặc biệt", "Bạn thấy em bé kia đặc biệt: được người khác quỳ trước mặt là dấu hiệu của một vị trí cao.", None),
   ("Em ấy là người quan trọng", "Bạn thấy em bé kia quan trọng: lời cầu nguyện, ngón tay thiên thần, bàn tay người mẹ đều hướng về em.", None),
   ("Mình chưa nghĩ ra", "Không sao, bạn thử nhìn em bé bên phải: em ngồi, giơ tay, như đang đáp lại lời cầu nguyện.", None),
 ], fb="Quan hệ giữa hai em bé là chìa khóa của câu chuyện.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Mình đã phóng to em bé bên phải trên màn hình rồi đó: ngồi trên đất, giơ hai ngón tay lên. Cử chỉ ấy giống gì?", [
   ("Ban phép lành", "Bạn thấy một cử chỉ ban phép lành: hai ngón tay giơ lên, một dáng chúc phúc quen thuộc.", None),
   ("Đáp lại lời chào", "Bạn thấy em đang đáp lời: như trả lời lại em bé đang chắp tay bên trái.", None),
   ("Một trò chơi trẻ con", "Bạn thấy một trò chơi trẻ con: một cử chỉ tình cờ của em bé đang ngồi chơi.", None),
   ("Như chỉ đường", "Bạn thấy hai ngón tay như chỉ đường: hướng thẳng về phía em bé đối diện.", None),
 ], fb="Một em bé ban phép lành cho thấy em không phải một em bé bình thường.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Mình đã phóng to góc dưới bên phải trên màn hình rồi đó: em bé ngồi sát mép đá, ngay dưới là mặt nước tối. Bạn thấy vị trí ấy thế nào?", [
   ("Hơi nguy hiểm", "Bạn thấy hơi nguy hiểm: ngồi sát mép đá, ngay trên mặt nước, như có thể trượt xuống.", None),
   ("Được thiên thần giữ", "Bạn thấy em được giữ: thiên thần ngồi ngay sau lưng, một tay như đang đỡ lấy em.", None),
   ("Mình chưa để ý", "Chưa để ý cũng dễ hiểu: bạn thử nhìn góc dưới bên phải, ngay dưới chân em bé nhé.", None),
 ], fb="Vị trí của nhân vật cũng có thể kể một câu chuyện về sự che chở.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Hai em bé hướng về nhau qua một khoảng trống. Bạn thấy khoảng trống ấy thế nào?", [
   ("Như một khoảng cách cần vượt qua", "Bạn thấy một khoảng cách cần vượt qua: hai em gần nhau mà vẫn cách một khoảng tối.", None),
   ("Như một sân khấu nhỏ", "Bạn thấy một sân khấu nhỏ: khoảng trống giữa hai em là nơi cuộc gặp diễn ra.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao: bạn thử nhìn khoảng tối dưới tay người mẹ, giữa hai em bé nhé.", None),
 ], fb="Khoảng trống giữa hai nhân vật cũng là một phần câu chuyện.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Nếu hai em bé đổi chỗ cho nhau, bạn nghĩ câu chuyện có còn như cũ không?", [
   ("Ý nghĩa sẽ thay đổi", "Bạn thấy ý nghĩa sẽ thay đổi: người quỳ và người ban phép không thể đổi vai cho nhau.", b("BRANCH_3A")),
   ("Vẫn giống nhau", "Với bạn, hai em có vai trò như nhau: hai em bé gặp nhau, ai ngồi bên nào cũng vậy.", b("BRANCH_3A")),
   ("Mình muốn biết hai em là ai", "Bạn muốn biết hai em là ai: mình cùng giữ câu hỏi ấy, phần câu chuyện phía sau sẽ quay lại nhé.", b("BRANCH_3D")),
 ], fb="Thử đổi chỗ nhân vật giúp thấy rõ vai trò của từng người."),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn những vách đá và phong cảnh xa phía sau nhé. Điều gì ở đây bạn thấy trước tiên?", [
   ("Vách đá lởm chởm", "Bạn để ý vách đá: những khối cao, tối, có hình thù kỳ lạ, vươn lên tới mép trên.", q("Q2D.2_A")),
   ("Khoảng hở nhìn ra núi xa", "Bạn để ý khoảng hở: qua khe đá bên trái thấy núi xanh xa mờ và một chút trời sáng.", q("Q2D.2_B")),
   ("Cây cỏ và hoa", "Bạn để ý cây cỏ: lá, hoa nhỏ mọc giữa khe đá và quanh chân các nhân vật.", q("Q2D.2_C")),
   ("Mặt nước phía dưới", "Bạn để ý mặt nước: một vũng nước tối ở mép dưới, ngay trước các nhân vật.", q("Q2D.2_C")),
 ], fb="Khung cảnh đá là điều đặt tên cho bức tranh."),
 "Q2D.2_A": Q("Bạn thử nhìn những vách đá: tối, sắc, vươn lên cao. Chúng gợi cho bạn cảm giác gì?", [
   ("Hoang dã, nguyên sơ", "Bạn cảm thấy sự nguyên sơ: đá chưa từng bị đẽo gọt, như thiên nhiên chưa có bàn tay người.", None),
   ("Che chở", "Bạn cảm thấy sự che chở: đá vây quanh như những bức tường bảo vệ người bên trong.", None),
   ("Hơi đáng sợ", "Bạn cảm thấy hơi bất an: đá tối, nhọn, treo lơ lửng phía trên đầu các nhân vật.", None),
   ("Như một nhà thờ tự nhiên", "Bạn thấy một nhà thờ tự nhiên: những khối đá vươn cao như mái vòm của một thánh đường.", None),
 ], fb="Đá trong tranh vừa có thể là nơi trú ẩn, vừa có thể là thử thách.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Những nhân vật dịu dàng được đặt giữa một nơi rất hoang dã. Bạn thấy sự đối lập ấy thế nào?", [
   ("Làm họ nổi bật", "Bạn thấy họ nổi bật: da mềm, áo sáng nổi lên trên nền đá cứng và tối.", None),
   ("Như họ đang lánh nạn", "Bạn thấy họ như đang lánh nạn: một nhóm người trú ẩn ở một nơi rất xa xôi.", None),
   ("Hơi lạc lõng", "Với bạn, họ hơi lạc lõng: sự mềm mại ấy không hợp với vách đá cứng quanh mình.", None),
   ("Như một thế giới mới", "Bạn thấy một thế giới mới: như đá vừa mới hình thành và những sinh linh đầu tiên xuất hiện.", None),
 ], fb="Đặt sự dịu dàng giữa nơi hoang dã là một lựa chọn bất ngờ của họa sĩ.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Mình đã phóng to khe đá bên trái trên màn hình rồi đó: phía xa là những ngọn núi xanh mờ trong sương. Bạn thấy khoảng xa ấy khác gì so với hang đá?", [
   ("Sáng hơn, nhẹ hơn", "Bạn thấy phía xa sáng và nhẹ hơn: núi xanh nhạt, trái với đá nâu tối ngay gần.", None),
   ("Như một giấc mơ", "Bạn thấy phía xa như một giấc mơ: núi mờ đến mức như không có thật.", None),
   ("Như một lối thoát", "Bạn thấy một lối thoát: khe sáng xa như mở ra con đường ra khỏi hang đá.", None),
 ], fb="Khoảng xa mờ xanh là cách họa sĩ tạo chiều sâu cho bức tranh.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Núi gần thì tối và rõ, núi xa thì xanh và mờ. Bạn có từng thấy cảnh như vậy ngoài đời không?", [
   ("Có, khi nhìn núi từ xa", "Bạn nhớ cảnh núi xa ngoài đời: càng xa càng xanh và nhạt, vì lớp không khí ở giữa.", None),
   ("Có, trong sương sớm", "Bạn nhớ sương sớm: mọi thứ ở xa nhạt đi, chỉ những gì ở gần là còn rõ nét.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao: lần tới đứng trước một dãy núi, bạn thử so núi gần với núi xa nhé.", None),
 ], fb="Họa sĩ quan sát rất kỹ cách không khí làm mờ những thứ ở xa.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Mình đã phóng to mép nước phía dưới trên màn hình rồi đó. Bạn thử tìm những cây cỏ, bông hoa nhỏ mọc sát mặt nước. Bạn thấy họa sĩ vẽ chúng thế nào?", [
   ("Rất tỉ mỉ, như thật", "Bạn thấy sự tỉ mỉ: từng chiếc lá, từng cánh hoa như được quan sát từ cây thật.", None),
   ("Như điểm xuyết", "Bạn thấy chúng như điểm xuyết: những mảng xanh nhỏ làm đá bớt khô cằn.", None),
   ("Mình không thấy rõ", "Cây cỏ khá tối nên rất dễ lẫn: bạn thử phóng to phía dưới chân các nhân vật nhé.", None),
 ], fb="Leonardo là người quan sát cây cỏ rất kỹ, và điều ấy hiện rõ trong tranh.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Cây cỏ mọc lên từ đá cứng. Bạn thấy hình ảnh ấy gợi gì?", [
   ("Sự sống mạnh mẽ", "Bạn thấy sức sống: cây cỏ tìm được đường mọc lên ngay cả từ đá cứng.", None),
   ("Sự dịu dàng giữa khắc nghiệt", "Bạn thấy sự dịu dàng giữa khắc nghiệt: như chính các nhân vật mềm mại giữa hang đá.", None),
   ("Chỉ là chi tiết thiên nhiên", "Với bạn, đó chỉ là cây cỏ: chi tiết thiên nhiên làm hang đá thêm thật.", None),
 ], fb="Một chi tiết thiên nhiên có thể lặp lại ý nghĩa của cả bức tranh.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách bốn nhân vật được sắp xếp nhé. Bạn thấy họ tạo thành hình gì?", [
   ("Một hình tam giác", "Bạn thấy một hình tam giác: đầu người mẹ ở đỉnh, hai em bé và thiên thần ở hai góc đáy.", None),
   ("Một vòng tròn", "Bạn thấy một vòng tròn: ánh mắt và bàn tay nối từ người này sang người kia thành một vòng.", None),
   ("Hai cặp đối nhau", "Bạn thấy hai cặp: người mẹ với em bé bên trái, thiên thần với em bé bên phải.", None),
   ("Mình chưa thấy hình gì", "Chưa thấy hình cũng không sao: bạn thử nheo mắt, nối đầu người mẹ với hai em bé ở hai góc dưới nhé.", None),
 ], fb="Hình tam giác là một bố cục Leonardo rất ưa dùng.", d=q("Q2E.2")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Xanh lam của áo người mẹ", "Bạn để ý xanh lam: áo người mẹ là một mảng xanh đậm ngay giữa tranh.", None),
   ("Đỏ của áo thiên thần", "Bạn để ý đỏ: áo thiên thần là mảng ấm duy nhất, ở góc dưới bên phải.", None),
   ("Màu da sáng", "Bạn để ý màu da: những làn da sáng của hai em bé nổi lên trên nền tối.", None),
   ("Nâu tối của đá", "Bạn để ý nâu tối: màu đá phủ gần hết nền, làm mọi màu khác nổi lên.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che hết vách đá phía trên, chỉ để lại bốn nhân vật trên màn hình. Khi không còn thấy hang đá, bạn thấy nhóm người thế nào?", [
   ("Ấm áp, gần gũi hơn", "Bạn thấy không còn đá tối đè phía trên, nhóm người trở thành một gia đình nhỏ quây quần.", None),
   ("Mất đi sự bí ẩn", "Bạn để ý không còn hang đá, cuộc gặp không còn ở một nơi xa lạ, nên bớt khó đoán.", None),
   ("Vẫn như cũ", "Bạn thấy những bàn tay và ánh mắt vẫn đủ giữ mắt mình, dù không có vách đá.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn ánh sáng trên các nhân vật rồi so với lúc có vách đá nhé.", None),
 ], fb="Che hang đá đi giúp mình thấy khung cảnh đã làm gì cho các nhân vật.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt người mẹ", "Bạn tìm thấy gương mặt người mẹ: sáng dịu ở giữa, như được chiếu từ phía trên bên trái.", q("Q2E.3_A")),
   ("Hai em bé", "Bạn tìm thấy hai em bé: làn da sáng nhất tranh, nổi bật ở hai góc dưới.", q("Q2E.3_A")),
   ("Khoảng trời qua khe đá", "Bạn tìm thấy khe sáng xa: một mảng trời nhạt qua khe đá phía sau các nhân vật.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, ánh sáng ở đây rất mềm: mình thử nhìn đường viền các nhân vật nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu lên các nhân vật nhưng không lên đá phía sau. Bạn thấy điều đó làm gì?", [
   ("Tách nhân vật khỏi nền", "Bạn thấy nhân vật tách khỏi nền: da và áo sáng nổi lên trên vách đá tối.", None),
   ("Như có ánh sáng thiêng", "Bạn thấy một thứ ánh sáng thiêng: như chỉ dành riêng cho bốn nhân vật trong hang.", None),
   ("Tạo chiều sâu", "Bạn thấy chiều sâu: sáng ở phía trước, tối ở phía sau, hang đá như lùi vào trong.", None),
 ], fb="Ánh sáng có chủ đích là cách họa sĩ nói điều gì quan trọng.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Qua khe đá, ánh sáng mờ xanh của khoảng trời xa. Bạn thấy điều đó gợi gì?", [
   ("Một thế giới bên ngoài", "Bạn thấy một thế giới bên ngoài: qua khe đá, có núi, có trời, khác hẳn hang tối.", None),
   ("Hy vọng", "Bạn thấy hy vọng: khe sáng xa như một lời hứa ở cuối hang đá.", None),
   ("Chiều sâu", "Bạn thấy chiều sâu: khoảng sáng xa làm bức tranh kéo dài ra phía sau.", None),
 ], fb="Một khe sáng xa là cách mở bức tranh ra thế giới.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bạn thử nhìn đường viền của các nhân vật: chúng có rõ ràng không?", [
   ("Không, rất mềm và mờ", "Bạn thấy đường viền rất mềm: vai, tóc, má đều hòa vào bóng tối như làn khói.", None),
   ("Có, khá rõ", "Bạn thấy chúng khá rõ: thử nhìn lại phần vai và mái tóc, chúng mờ dần vào nền tối nhé.", None),
   ("Lúc rõ lúc mờ", "Bạn thấy lúc rõ lúc mờ: chỗ sáng thì nét rõ hơn, chỗ tối thì nét tan vào bóng.", None),
 ], fb="Không có đường viền cứng là đặc trưng của kỹ thuật mà Leonardo nổi tiếng.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về kỹ thuật vẽ mờ", "C4")),
 "Q2E.4": Q("Bức tranh này chưa từng được phục chế, nên lớp màu đã ngả tối theo thời gian. Bạn nghĩ điều đó ảnh hưởng thế nào?", [
   ("Làm tranh thêm bí ẩn", "Bạn thấy tranh thêm bí ẩn: lớp màu ngả tối làm mọi thứ sâu hơn, khó đoán hơn.", None),
   ("Làm khó nhìn chi tiết", "Bạn thấy khó nhìn chi tiết: nhiều cây cỏ, nếp áo đã chìm vào bóng tối.", None),
   ("Làm mình tò mò về màu gốc", "Bạn tò mò về màu gốc: bức tranh lúc mới vẽ có lẽ sáng và tươi hơn nhiều.", None),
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
   ("Dịu dàng", "Bạn thấy sự dịu dàng: vòng tay người mẹ, bàn tay che chở, ánh sáng mềm trên da.", q("Q3A.2_A")),
   ("Bí ẩn", "Bạn thấy sự bí ẩn: ngón tay chỉ, ánh mắt nhìn ra, hang đá không rõ ở đâu.", q("Q3A.2_B")),
   ("Thành kính", "Bạn thấy sự thành kính: một em bé chắp tay, một em bé giơ tay ban phép đáp lại.", q("Q3A.2_C")),
   ("Bình yên", "Bạn thấy sự bình yên: một nơi trú ẩn tĩnh lặng giữa vách đá, không ai cử động mạnh.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: người mẹ dịu dàng, thiên thần bí ẩn, hai em bé thành kính.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật: bức tranh vốn mờ như chính ánh sáng của nó.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự dịu dàng hiện rõ nhất ở ai?", [
   ("Người mẹ", "Bạn chọn người mẹ: vòng tay ôm em bé và ánh mắt cúi xuống là sự dịu dàng rõ nhất.", None),
   ("Thiên thần", "Bạn chọn thiên thần: gương mặt mềm và bàn tay đỡ sau lưng em bé bên phải.", None),
   ("Hai em bé", "Bạn chọn hai em bé: làn da tròn trịa, dáng quỳ, dáng ngồi đều rất ngây thơ.", None),
 ], fb="Sự dịu dàng có thể đọc qua nhiều nhân vật khác nhau.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bí ẩn đến từ đâu, theo bạn?", [
   ("Từ ánh mắt thiên thần", "Bạn thấy bí ẩn ở ánh mắt thiên thần: nhìn ra phía người xem như biết một điều chưa nói.", None),
   ("Từ những bàn tay", "Bạn thấy bí ẩn ở những bàn tay: tay chỉ, tay xòe, tay giơ, mỗi cử chỉ như một câu chưa trọn.", None),
   ("Từ hang đá tối", "Bạn thấy bí ẩn ở hang đá: một nơi xa lạ, tối tăm cho một cuộc gặp dịu dàng.", None),
 ], fb="Sự bí ẩn là một trong những điều khiến tranh Leonardo hấp dẫn.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bí ẩn ấy rõ hơn. Đó là chi tiết nào?", [
   ("Ngón tay thiên thần", "Bạn chọn ngón tay thiên thần: chỉ thẳng về em bé bên trái như một câu hỏi không lời.", q("Q3A.4")),
   ("Bàn tay người mẹ lơ lửng", "Bạn chọn bàn tay người mẹ: xòe ra, dừng lại giữa không trung, không chạm xuống.", q("Q3A.4")),
   ("Khe sáng xa", "Bạn chọn khe sáng xa: một nơi chưa ai biết phía sau hang đá, mình cùng nghĩ thêm về nó nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự thành kính hiện ra rõ nhất ở đâu?", [
   ("Em bé chắp tay", "Bạn chọn em bé chắp tay: quỳ gối, hai tay áp vào nhau, một dáng cầu nguyện rất rõ.", None),
   ("Em bé ban phép lành", "Bạn chọn em bé ban phép: giơ hai ngón tay lên, như đáp lại lời cầu nguyện.", None),
   ("Ánh mắt cúi của người mẹ", "Bạn chọn ánh mắt người mẹ: cúi xuống, khiêm nhường, lặng lẽ.", None),
 ], fb="Sự thành kính trong tranh được diễn tả qua những cử chỉ rất nhỏ.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự bình yên đến từ đâu, theo bạn?", [
   ("Từ hang đá che chở", "Bạn thấy bình yên đến từ hang đá: vách đá vây quanh như những bức tường che chở.", None),
   ("Từ ánh sáng dịu", "Bạn thấy bình yên đến từ ánh sáng: không có chỗ nào gắt, mọi thứ êm ả.", None),
   ("Từ các nhân vật lặng im", "Bạn thấy bình yên đến từ sự lặng im: không ai nói, không ai cử động mạnh.", None),
 ], fb="Sự bình yên làm bức tranh như một nơi để nghỉ ngơi của ánh mắt.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu so các nhân vật, bạn thấy mỗi người mang cảm xúc gì?", [
   ("Người mẹ dịu dàng, thiên thần bí ẩn", "Bạn thấy hai người lớn mang hai vẻ: người mẹ cúi xuống dịu dàng, thiên thần nhìn ra bí ẩn.", None),
   ("Hai em bé thành kính", "Bạn thấy hai em bé thành kính: một em cầu nguyện, một em ban phép, như một nghi lễ nhỏ.", None),
   ("Mình chưa so được", "Chưa so được cũng không sao: bạn thử nhìn từng nhân vật một, từ trái sang phải nhé.", None),
 ], fb="So các nhân vật là cách thấy mỗi người rõ hơn.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại người mẹ", "Bạn muốn quay lại người mẹ: gương mặt và đôi tay của bà vẫn còn nhiều điều để nhìn thêm.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn giữ nhiều khả năng: một bức tranh mờ ảo vốn cho phép nhiều cách đọc cùng lúc.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng: mình cùng nhìn bức tranh từ một góc khác, có khi sẽ thấy điều mới nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Ánh mắt thiên thần", "Bạn chọn ánh mắt thiên thần: mình cùng nghĩ về vị trí của người xem trước ánh nhìn ấy nhé.", b("BRANCH_3B")),
   ("Nơi trú ẩn giữa đá", "Bạn chọn nơi trú ẩn giữa đá: mình cùng nghĩ về hang đá là gì với các nhân vật nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một cuộc gặp gỡ. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Cuộc gặp gỡ của hai em bé", "Bạn thấy cuộc gặp gỡ của hai em bé: một em quỳ, một em giơ tay, giữa hang đá vắng.", None),
   ("Sự che chở", "Bạn thấy sự che chở: một người mẹ dang tay, một thiên thần ngồi sau, bảo vệ hai em.", None),
   ("Một bí ẩn", "Bạn thấy một bí ẩn: những cử chỉ không lời mà người xem phải tự đi tìm nghĩa.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao: bức tranh vừa như một cuộc gặp vừa như một câu đố, câu hỏi còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ người khác cũng thấy giống: sự dịu dàng trong vòng tay và ánh sáng đủ rõ để nhiều người cùng cảm.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác sẽ thấy khác: một bức tranh mờ ảo sẽ được mỗi người đọc một kiểu.", None),
   ("Người xem bản London sẽ thấy khác", "Bạn nghĩ tới bản thứ hai: ở bản London, thiên thần không nhìn ra, nên người xem có thể thấy khác.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình: nó đã dựa vào những chi tiết bạn tự thấy, như bàn tay và ánh mắt.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử hướng khác: mình cùng nhìn lại bức tranh từ một góc chưa đi qua nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Thiên thần là nhân vật duy nhất nhìn ra phía bạn, trong khi tay lại chỉ vào trong tranh. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Người được dẫn đường", "Bạn thấy mình được dẫn đường: thiên thần nhìn mình rồi chỉ tay, bảo mình nhìn vào trong.", q("Q3B.2_A")),
   ("Người được chọn để thấy", "Bạn thấy mình được chọn để thấy: được phép chứng kiến một cuộc gặp gỡ kín đáo.", q("Q3B.2_B")),
   ("Người ngoài cuộc", "Bạn thấy mình là người ngoài cuộc: ba nhân vật kia nhìn nhau, không ai để ý tới mình.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một vị trí: đứng trước hang đá, nhìn nó như nó vốn là.", q("Q3B.2_D")),
 ], fb="Một nhân vật nhìn ra là cánh cửa đưa người xem vào câu chuyện."),
 "Q3B.2_A": Q("Nếu thiên thần là người dẫn đường, bạn nghĩ thiên thần muốn bạn nhìn thấy điều gì trước tiên?", [
   ("Em bé bên trái", "Bạn nghĩ thiên thần muốn bạn thấy em bé bên trái: ngón tay chỉ thẳng về em bé đang chắp tay.", None),
   ("Cuộc gặp của hai em bé", "Bạn nghĩ thiên thần muốn bạn thấy cuộc gặp: mối quan hệ giữa hai em là điều quan trọng nhất.", None),
   ("Người mẹ", "Bạn nghĩ thiên thần muốn bạn thấy người mẹ: bà ở giữa, cao nhất, nối mọi người lại.", None),
 ], fb="Đi theo chỉ dẫn của nhân vật là một cách đọc tranh thú vị.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Cảm giác được chọn để chứng kiến một khoảnh khắc thiêng liêng là thế nào với bạn?", [
   ("Xúc động", "Bạn thấy xúc động: được nhìn thấy một khoảnh khắc quý giá như một đặc ân.", None),
   ("Hơi bối rối", "Bạn thấy hơi bối rối: được mời vào mà không chắc mình nên làm gì.", None),
   ("Tò mò", "Bạn thấy tò mò: muốn hiểu thêm điều đang diễn ra giữa các bàn tay ấy.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Là người ngoài cuộc, bạn thấy mình gần hay xa cảnh trong hang đá?", [
   ("Xa, vì không ai nhìn mình", "Bạn thấy mình xa: ba người kia không nhìn mình, một khoảng cách lặng lẽ.", None),
   ("Gần, vì thiên thần đã nhìn mình", "Bạn thấy mình gần: chỉ một ánh mắt của thiên thần là đủ kéo mình vào hang đá.", None),
   ("Vừa gần vừa xa", "Bạn thấy vừa gần vừa xa: gần nhờ ánh mắt thiên thần, xa vì hang đá kín đáo.", None),
 ], fb="Khoảng cách giữa người xem và tranh cũng là một phần ý nghĩa.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng thiên thần có thể nói một câu với bạn. Bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn kìa", "Bạn nghe câu \"hãy nhìn kìa\": hợp với ngón tay đang chỉ về em bé chắp tay.", None),
   ("Bạn có hiểu không?", "Bạn nghe câu \"bạn có hiểu không?\": một câu hỏi về điều bí ẩn đang diễn ra trong hang.", None),
   ("Mình không đoán được", "Một gương mặt như vậy thật khó đoán lời: có lẽ chính nụ cười khẽ ấy đã là câu trả lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Ở bản London, thiên thần không nhìn ra và không chỉ tay. Bạn nghĩ người xem bản ấy có cảm giác khác không?", [
   ("Có, ít được mời vào hơn", "Bạn thấy người xem ít được mời vào hơn: không có ánh mắt nhìn ra, ta đứng ngoài nhiều hơn.", None),
   ("Có, nhưng vẫn thấy dịu dàng", "Bạn thấy sự dịu dàng vẫn còn: vòng tay người mẹ và hai em bé vẫn ở đó dù không có lời mời.", None),
   ("Mình muốn biết thêm về bản kia", "Bạn muốn biết thêm về bản kia: mình cùng tìm hiểu câu chuyện hai phiên bản nhé.", None),
 ], fb="So sánh hai phiên bản giúp thấy một ánh mắt có sức mạnh lớn thế nào.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi hai bản khác nhau", "C3")),
}

B3C = {
 "Q3C.1": Q("Bốn nhân vật dịu dàng ngồi giữa những vách đá hoang dã. Bạn nghĩ hang đá ấy là gì với họ?", [
   ("Một nơi trú ẩn", "Bạn thấy một nơi trú ẩn: vách đá vây quanh như một mái nhà tự nhiên che chở họ.", q("Q3C.2_A")),
   ("Một nơi bí mật", "Bạn thấy một nơi bí mật: xa xôi, tách khỏi thế giới, chỉ có một khe nhìn ra núi xa.", q("Q3C.2_B")),
   ("Một thế giới nguyên sơ", "Bạn thấy một thế giới nguyên sơ: đá, nước, cây cỏ như vừa mới bắt đầu.", q("Q3C.2_C")),
 ], fb="Nơi chốn trong tranh thường kể phần câu chuyện mà nhân vật không nói."),
 "Q3C.2_A": Q("Nghĩ về một nơi bạn thấy bình yên nhất, nơi ấy có giống hang đá trong tranh không?", [
   ("Có, cũng yên tĩnh như vậy", "Bạn thấy giống: một nơi kín đáo, yên tĩnh như hang đá luôn mang lại cảm giác an toàn.", None),
   ("Có, nhưng không hoang dã", "Bạn thấy nơi của mình ấm cúng hơn: không hoang dã, nhưng cũng tách khỏi ồn ào như vậy.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn: ai cũng có một nơi để trú ẩn.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu đây là một nơi bí mật, bạn nghĩ vì sao các nhân vật lại ở đó?", [
   ("Để lánh xa thế giới", "Bạn nghĩ họ lánh xa thế giới: hang đá là một nơi an toàn, ít người tìm tới.", None),
   ("Để gặp nhau", "Bạn nghĩ họ đến để gặp nhau: hang đá là nơi hai em bé gặp nhau lần đầu.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao: câu chuyện vẫn còn bí ẩn, như chính hang đá.", None),
 ], fb="Một nơi bí mật làm cuộc gặp gỡ thêm đặc biệt.", d=q("Q3C.3"),
    **trig("Người dùng hỏi các nhân vật là ai", "C2")),
 "Q3C.2_C": Q("Nếu hang đá là một thế giới nguyên sơ, bạn thấy các nhân vật mang đến điều gì cho nó?", [
   ("Sự sống", "Bạn thấy họ mang đến sự sống: như những sinh linh đầu tiên giữa đá và nước.", None),
   ("Ánh sáng", "Bạn thấy họ mang đến ánh sáng: họ là những điểm sáng duy nhất trong hang tối.", None),
   ("Sự dịu dàng", "Bạn thấy họ mang đến sự dịu dàng: da mềm, cử chỉ nhẹ giữa đá cứng.", None),
 ], fb="Đặt con người giữa thiên nhiên nguyên sơ là một cách nói về khởi đầu.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về hang đá như một nơi trú ẩn. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên ấm áp hơn", "Bạn thấy bức tranh ấm áp hơn: hang đá tối giờ như một mái nhà cho bốn nhân vật.", b("BRANCH_3E")),
   ("Mình thấy nó bí ẩn hơn", "Bạn thấy nó bí ẩn hơn: một nơi xa xôi càng làm câu chuyện khó đoán.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững: những gì bạn thấy bằng mắt không cần đổi khi nghĩ thêm.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại vách đá", "Bạn muốn quay lại vách đá: mình cùng nhìn lại đá, cây cỏ và núi xa với những gì vừa nghĩ nhé.", b("BRANCH_2D")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết em bé bên trái là cậu bé Gioan và em bé bên phải là Chúa Hài Đồng, bạn nhìn lại hai cử chỉ có thấy khác không?", [
   ("Có, giờ cử chỉ rõ nghĩa hơn", "Bạn thấy cử chỉ rõ nghĩa hơn: em bé chắp tay và em bé ban phép giờ đã có tên gọi.", S4),
   ("Mình muốn nhìn lại hai em", "Bạn muốn nhìn lại hai em: mình cùng quay về hai em bé với những gì vừa biết nhé.", b("BRANCH_2C")),
   ("Cảm nhận vẫn như trước", "Cảm nhận của bạn vẫn như trước: những gì bạn tự thấy ở hai em đã đủ để hiểu.", S4),
 ], fb="Tên gọi giúp hiểu, nhưng cảm nhận của bạn vẫn là điểm khởi đầu."),
 "Q3D.2_B": Q("Một họa sĩ vẽ hai lần cùng một bức tranh. Bạn nghĩ điều đó thế nào?", [
   ("Thú vị", "Bạn thấy thú vị: hai bản như hai lần thử của cùng một ý tưởng, mỗi bản một chút khác.", S4),
   ("Lạ", "Bạn thấy lạ: một họa sĩ hiếm khi vẽ lại gần như y hệt một bức tranh của mình.", S4),
   ("Mình muốn biết bản nào hay hơn", "Bạn muốn biết bản nào hay hơn: mỗi bản có những điểm riêng, khó so hơn kém.", S4),
 ], fb="Hai phiên bản là một bí ẩn lớn trong sự nghiệp của Leonardo."),
 "Q3D.2_C": Q("Ánh mắt và ngón tay thiên thần là khác biệt lớn nhất giữa hai bản. Bạn có muốn nhìn lại thiên thần không?", [
   ("Có", "Bạn muốn nhìn lại: mình cùng quay về thiên thần áo đỏ, ánh mắt và ngón tay ấy nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một chi tiết nhỏ có thể làm hai bức tranh gần giống nhau trở nên rất khác."),
 "Q3D.2_D": Q("Hợp đồng yêu cầu vẽ Đức Mẹ với hai nhà tiên tri, nhưng Leonardo vẽ một cảnh khác hẳn. Bạn nghĩ sao về điều đó?", [
   ("Leonardo rất tự do", "Bạn thấy Leonardo rất tự do: ông vẽ theo ý mình hơn là theo những gì hợp đồng yêu cầu.", S4),
   ("Hơi liều", "Bạn thấy hơi liều: không làm đúng hợp đồng dễ dẫn tới tranh chấp, và thực tế đã có tranh chấp kéo dài.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Sự tự do của người nghệ sĩ đôi khi là nguồn của những kiệt tác và cả rắc rối."),
 "Q3D.2_E": Q("Tranh chấp tiền công kéo dài nhiều năm, phải nhờ cả công tước. Bạn thấy chuyện ấy thế nào?", [
   ("Rất đời thường", "Bạn thấy rất đời thường: một danh họa cũng phải đòi tiền công như mọi người thợ khác.", S4),
   ("Đáng tiếc", "Bạn thấy đáng tiếc: một kiệt tác lại gắn với nhiều năm tranh cãi về tiền.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Những câu chuyện đời thường làm người nghệ sĩ trở nên gần gũi hơn."),
 "Q3D.2_F": Q("Dưới lớp sơn bản London có một bản phác của bức tranh khác. Bạn thấy điều đó thế nào?", [
   ("Rất thú vị", "Bạn thấy rất thú vị: một bức tranh giấu bên dưới nó một bức tranh khác.", None),
   ("Cho thấy họa sĩ thay đổi ý", "Bạn thấy họa sĩ đổi ý: Leonardo cũng có lúc bắt đầu một hướng rồi chuyển sang hướng khác.", None),
   ("Mình muốn biết bức tranh ẩn trông ra sao", "Bạn muốn biết bức tranh ẩn trông ra sao: người ta đã dùng ảnh hồng ngoại để thử dựng lại nó.", None),
 ], fb="Những lớp ẩn dưới tranh cho ta nhìn vào suy nghĩ của người họa sĩ.", d=S4),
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
   ("Qua mắt em bé chắp tay", "Bạn nhìn qua mắt em bé chắp tay: em bé kia là người mình kính trọng, mình quỳ xuống trước em.", None),
   ("Qua mắt em bé ban phép", "Bạn nhìn qua mắt em bé ban phép: em bé kia là người mình giơ tay chúc phúc.", None),
   ("Qua mắt người mẹ", "Bạn nhìn qua mắt người mẹ: cả hai em đều cần được che chở, một tay ôm, một tay che.", None),
   ("Qua mắt thiên thần", "Bạn nhìn qua mắt thiên thần: người xem là người cần được dẫn đường vào hang đá.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy khác hẳn: chỉ cần đổi người kể, cả bức tranh đã mang một câu chuyện khác.", None),
   ("Có, một chút", "Bạn thấy khác một chút: một thay đổi nhỏ cũng cho thấy bạn đã thật sự nhìn lại bức tranh.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác: nó đã có những chi tiết trên tranh làm điểm tựa.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh: bàn tay, ánh mắt, ánh sáng là điểm tựa rõ nhất.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi gặp ánh mắt thiên thần cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn nhớ người mẹ: gương mặt cúi xuống, một tay ôm em bé, một tay xòe che phía trên.",
  "Bạn nhớ thiên thần: ánh mắt nhìn ra phía người xem và ngón tay chỉ về em bé bên trái.",
  "Bạn nhớ hai em bé: một em quỳ chắp tay, một em ngồi giơ tay, hướng về nhau.",
  "Bạn nhớ vách đá và núi xa: đá tối lởm chởm, cây cỏ mọc giữa khe, núi xanh mờ phía sau.",
  "Bạn nhớ cách ánh sáng và bố cục được dựng: một tam giác người sáng lên giữa hang đá tối.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
