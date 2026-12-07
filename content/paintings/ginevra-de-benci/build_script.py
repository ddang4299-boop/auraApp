"""Kịch bản Socratic: Ginevra de' Benci (Leonardo da Vinci). Chạy: python content/paintings/ginevra-de-benci/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Ginevra de' Benci"
BRIEF = {
 "title_vi": "Ginevra de' Benci", "artist_vi": "Leonardo da Vinci", "painting_type": "portrait",
 "figure_terms": "cô gái Ginevra",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Gương mặt và ánh mắt", "short": "Gương mặt",
   "keywords": ["gương mặt", "ánh mắt", "đôi mắt", "không cười", "môi", "làn da", "nhợt"]},
  {"id": "BRANCH_2B", "title": "Mái tóc xoăn", "short": "Mái tóc",
   "keywords": ["mái tóc", "tóc xoăn", "lọn tóc", "dải băng", "tóc"]},
  {"id": "BRANCH_2C", "title": "Bụi bách xù", "short": "Bụi bách xù",
   "keywords": ["bụi cây", "bách xù", "lá kim", "ginepro", "cây sau đầu", "vầng tối"]},
  {"id": "BRANCH_2D", "title": "Phong cảnh bên phải", "short": "Phong cảnh",
   "keywords": ["phong cảnh", "mặt nước", "tháp nhọn", "hàng cây", "sương", "bên phải"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "vẻ đẹp nghiêm nghị, lạnh lùng và trầm tư"},
                 "BRANCH_3B": {"title": "Ánh mắt không chào đón", "focus": "cô nhìn ra phía trước nhưng như không để ý người xem"},
                 "BRANCH_3C": {"title": "Vẻ đẹp và đức hạnh", "focus": "bức tranh nói về vẻ đẹp đi cùng đức hạnh"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "washington", "châu mỹ", "1967"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Leonardo da Vinci vẽ chân dung này ở Florence trong khoảng 1474–1478. Tháng 2 năm 1967, Phòng trưng bày Nghệ thuật Quốc gia ở Washington mua bức tranh từ Thân vương Franz Joseph II của Liechtenstein với giá kỷ lục thời ấy, khoảng 5–6 triệu đô la. Đây là bức tranh duy nhất của Leonardo được trưng bày công khai ở châu Mỹ."},
  {"code": "C2", "topic": "Ginevra là ai", "source": W, "keywords": ["là ai", "ginevra", "quý tộc", "florence", "bốn chân dung"],
   "trigger_condition": "Hỏi Ginevra de' Benci là ai",
   "content": "Ginevra de' Benci (sinh khoảng 1458) là một cô gái quý tộc nổi tiếng ở Florence thế kỷ 15. Đây là một trong bốn bức chân dung phụ nữ của Leonardo, cùng với Mona Lisa, Người đàn bà với con chồn và La belle ferronnière. Anh trai cô, Giovanni, là bạn của Leonardo."},
  {"code": "C3", "topic": "Vẽ nhân dịp gì", "source": W, "certainty": "contested", "keywords": ["nhân dịp", "đính hôn", "đám cưới", "16 tuổi", "niccolini"],
   "trigger_condition": "Hỏi bức tranh vẽ nhân dịp gì",
   "content": "Có thể bức tranh được vẽ để kỷ niệm đám cưới của Ginevra với Luigi di Bernardo Niccolini khi cô 16 tuổi, nhưng nhiều khả năng hơn là kỷ niệm lễ đính hôn. Chân dung cưới thường làm thành đôi, người phụ nữ ở bên phải, quay sang trái; bức này quay sang phải nên có lẽ là chân dung đính hôn."},
  {"code": "C4", "topic": "Cây bách xù", "source": W, "keywords": ["bách xù", "ginepro", "cây sau đầu", "đức hạnh", "chơi chữ"],
   "trigger_condition": "Hỏi cây sau đầu cô là cây gì",
   "content": "Bụi bách xù bao quanh đầu Ginevra và chiếm phần lớn nền không chỉ để trang trí. Ở Ý thời Phục Hưng, bách xù là biểu tượng đức hạnh của phụ nữ, và tên tiếng Ý của nó, 'ginepro', là một cách chơi chữ với tên Ginevra."},
  {"code": "C5", "topic": "Mặt sau bức tranh", "source": W, "keywords": ["mặt sau", "khẩu hiệu", "virtutem forma decorat", "nguyệt quế", "cành cọ"],
   "trigger_condition": "Hỏi mặt sau bức tranh vẽ gì",
   "content": "Mặt sau tấm gỗ vẽ một nhành bách xù được vòng nguyệt quế và cành cọ bao quanh, kèm khẩu hiệu Latin 'Virtutem Forma Decorat' — 'Vẻ đẹp tô điểm đức hạnh'. Câu ấy nói về mối liên hệ giữa đức hạnh, trí tuệ của Ginevra và vẻ đẹp bên ngoài của cô."},
  {"code": "C6", "topic": "Bernardo Bembo", "source": W, "certainty": "contested", "keywords": ["bembo", "đại sứ", "venice", "thơ", "đặt vẽ"],
   "trigger_condition": "Hỏi ai đặt vẽ, Bembo là ai",
   "content": "Nguyệt quế và cành cọ là biểu tượng riêng của Bernardo Bembo, đại sứ Venice ở Florence, người có tình bạn tinh thần với Ginevra qua những bài thơ hai người gửi nhau. Chụp hồng ngoại cho thấy bên dưới khẩu hiệu của Ginevra là khẩu hiệu 'Đức hạnh và Danh dự' của Bembo, nên nhiều khả năng ông có liên quan đến việc đặt vẽ."},
  {"code": "C7", "topic": "Vẻ đẹp nghiêm nghị", "source": W, "keywords": ["không cười", "lạnh lùng", "nghiêm nghị", "tính cách", "thờ ơ"],
   "trigger_condition": "Hỏi vì sao cô không cười",
   "content": "Bức chân dung được ngưỡng mộ vì thể hiện được tính cách của Ginevra: cô đẹp nhưng nghiêm nghị, không có chút nụ cười, ánh mắt dù nhìn ra phía trước vẫn như thờ ơ với người xem."},
  {"code": "C8", "topic": "Đôi tay đã mất", "source": W, "keywords": ["đôi tay", "bị cắt", "phần dưới", "hư hỏng", "tỷ lệ vàng"],
   "trigger_condition": "Hỏi đôi tay của cô ở đâu",
   "content": "Có lúc phần dưới bức tranh đã bị cắt đi, có lẽ vì hư hỏng, và đôi tay của Ginevra được cho là đã mất theo. Dựa trên tỷ lệ vàng và những bản vẽ bàn tay của Leonardo có thể là nghiên cứu cho bức này, Susan Dorothea White đã vẽ lại cách đôi tay có thể được đặt ban đầu."},
  {"code": "C9", "topic": "Thơ về Ginevra", "source": W, "keywords": ["thơ", "lorenzo de' medici", "sonnet", "landino"],
   "trigger_condition": "Hỏi Ginevra có nổi tiếng không",
   "content": "Là người đẹp nổi tiếng, Ginevra là đề tài của mười bài thơ do Cristoforo Landino và Alessandro Braccesi trong giới nhà Medici viết, và hai bài sonnet của chính Lorenzo de' Medici."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Ginevra de' Benci là ai?",
                     "Cây sau đầu cô là cây gì?", "Đôi tay của cô đâu rồi?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức chân dung một lượt: gương mặt nhợt sáng, mái tóc xoăn, bụi cây sẫm sau đầu và phong cảnh bên phải. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Lạnh lùng", "Bạn cảm thấy sự lạnh lùng: cô không cười, ánh mắt xa cách.", q("Q1.1_A")),
   ("Buồn", "Bạn thấy một nỗi buồn lặng lẽ trên gương mặt.", q("Q1.1_B")),
   ("Đẹp", "Bạn thấy vẻ đẹp thanh tú của một cô gái trẻ.", q("Q1.1_C")),
   ("Nghiêm nghị", "Bạn thấy vẻ nghiêm nghị, đứng đắn.", q("Q1.1_D")),
   ("Bí ẩn", "Bạn thấy bí ẩn: cô đang nghĩ gì?", q("Q1.1_E")),
   ("Yên tĩnh", "Bạn thấy sự yên tĩnh, như thời gian ngừng lại.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự lạnh lùng trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Đôi mắt sụp mi", "Bạn thấy sự lạnh lùng ở đôi mắt hơi sụp mi, không nhìn ai.", b("BRANCH_2A")),
   ("Bụi cây sẫm màu", "Bạn thấy bụi cây tối sau đầu làm cô xa cách.", b("BRANCH_2C")),
   ("Làn da nhợt", "Bạn thấy làn da nhợt sáng như đá.", b("BRANCH_2E"), CL),
   ("Phong cảnh sương xanh", "Bạn thấy phong cảnh bên phải lạnh và xa.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm xem sự lạnh lùng ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Nỗi buồn thường hiện trên gương mặt. Bạn thấy nó ở đâu?", [
   ("Đôi môi mím", "Bạn thấy nỗi buồn ở đôi môi mím, không cười.", b("BRANCH_2A")),
   ("Đôi mắt sụp mi", "Bạn thấy nỗi buồn ở đôi mắt nặng mí.", b("BRANCH_2A")),
   ("Vầng tối sau đầu", "Bạn thấy vầng lá tối như một đám mây buồn.", b("BRANCH_2C")),
   ("Phong cảnh sương xanh", "Bạn thấy phong cảnh xa mờ gợi nỗi nhớ.", b("BRANCH_2D")),
 ], fb="Mình cùng đi tìm nơi nỗi buồn ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Vẻ đẹp trong tranh hiện ra qua nhiều chi tiết. Bạn thấy nó rõ nhất ở đâu?", [
   ("Những lọn tóc xoăn", "Bạn thấy vẻ đẹp ở những lọn tóc xoăn tinh tế.", b("BRANCH_2B")),
   ("Làn da nhợt", "Bạn thấy làn da mịn sáng như sứ.", b("BRANCH_2E"), CL),
   ("Gương mặt thanh tú", "Bạn thấy gương mặt thanh tú, cân đối.", b("BRANCH_2A")),
   ("Phong cảnh sương xanh", "Bạn thấy phong cảnh xa đẹp như một giấc mơ.", b("BRANCH_2D")),
 ], fb="Mình cùng xem vẻ đẹp ấy được vẽ ra sao nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Vẻ nghiêm nghị có thể đến từ dáng người và cách vẽ. Bạn thấy nó ở đâu?", [
   ("Gương mặt thẳng", "Bạn thấy gương mặt nhìn thẳng, không nghiêng, không cười.", b("BRANCH_2A")),
   ("Bụi cây sẫm màu", "Bạn thấy bụi cây như một khung trang nghiêm.", b("BRANCH_2C")),
   ("Áo kín đáo", "Bạn thấy áo nâu kín đáo, khăn choàng đen.", b("BRANCH_2E")),
   ("Dải băng trên tóc", "Bạn thấy mái tóc gọn gàng với dải băng mỏng.", b("BRANCH_2B")),
 ], fb="Mình cùng xem vẻ nghiêm nghị ấy được dựng lên thế nào nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự bí ẩn thường nằm ở điều chưa nói ra. Bạn thấy nó ở đâu?", [
   ("Ánh mắt khó đoán", "Bạn thấy ánh mắt cô khó đoán.", b("BRANCH_2A")),
   ("Bụi cây sẫm màu", "Bạn thắc mắc vì sao có bụi cây sau đầu.", b("BRANCH_2C")),
   ("Tháp nhọn xa", "Bạn thắc mắc về phong cảnh và tháp nhọn phía xa.", b("BRANCH_2D")),
   ("Đôi tay biến mất", "Bạn thắc mắc vì sao không thấy đôi tay.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo những bí ẩn ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự yên tĩnh hiện ra ở đâu rõ nhất với bạn?", [
   ("Mặt nước phẳng", "Bạn thấy mặt nước phẳng lặng bên phải.", b("BRANCH_2D")),
   ("Gương mặt bất động", "Bạn thấy gương mặt bất động như tượng.", b("BRANCH_2A")),
   ("Ánh sáng dịu", "Bạn thấy ánh sáng dịu phủ lên gương mặt.", b("BRANCH_2E"), CL),
   ("Những lọn tóc xoăn", "Bạn thấy những lọn tóc đứng yên, không một sợi bay.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm nơi sự yên tĩnh ấy bắt đầu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Gương mặt", "Bạn chọn gương mặt, mình cùng nhìn ánh mắt cô nhé.", b("BRANCH_2A")),
   ("Mái tóc", "Bạn chọn mái tóc, mình cùng nhìn những lọn xoăn nhé.", b("BRANCH_2B")),
   ("Bụi bách xù", "Bạn chọn bụi cây sau đầu, mình cùng nhìn lá của nó nhé.", b("BRANCH_2C")),
   ("Phong cảnh", "Bạn chọn bên phải, mình cùng nhìn mặt nước và tháp xa nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn ánh sáng và cách bức chân dung được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức chân dung.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gương mặt Ginevra nhé. Điều gì ở cô thu hút bạn đầu tiên?", [
   ("Đôi mắt sụp mi", "Bạn để ý đôi mắt nâu hơi sụp mi.", q("Q2A.2_A")),
   ("Đôi môi mím", "Bạn để ý đôi môi mím, không cười.", q("Q2A.2_B")),
   ("Gương mặt thanh tú", "Bạn để ý gương mặt cân đối, thanh tú.", q("Q2A.2_C")),
   ("Làn da nhợt", "Bạn để ý làn da nhợt sáng như sứ.", q("Q2A.2_C")),
 ], fb="Gương mặt là trung tâm của bức chân dung."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt Ginevra trên màn hình rồi đó: đôi mắt nâu hơi sụp mi, môi mím, không một nụ cười. Ánh mắt ấy cho bạn cảm giác gì?", [
   ("Xa cách", "Bạn thấy cô xa cách, như ở một thế giới khác.", None),
   ("Mệt mỏi", "Bạn thấy cô mệt mỏi, như thiếu ngủ.", None),
   ("Kiêu hãnh", "Bạn thấy sự kiêu hãnh của một người biết giá trị của mình.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn vào mắt cô lâu hơn nhé.", None),
 ], fb="Ánh mắt nhìn ra mà như không thấy ai là nét lạ của bức chân dung.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Cô nhìn ra phía trước nhưng dường như thờ ơ với người xem. Bạn có cảm thấy cô đang nhìn mình không?", [
   ("Không, cô nhìn xuyên qua", "Bạn thấy cô nhìn xuyên qua mình.", None),
   ("Có, nhưng không chào đón", "Bạn thấy cô nhìn mình nhưng không chào đón.", None),
   ("Cô nhìn vào bên trong", "Bạn thấy cô như đang nhìn vào suy nghĩ của chính mình.", None),
 ], fb="Bức tranh được ngưỡng mộ vì thể hiện được tính cách của Ginevra.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi vì sao cô lạnh lùng, không cười", "C7")),
 "Q2A.4_A": Q("Nếu phải đặt cho gương mặt ấy một từ, bạn chọn từ nào?", [
   ("Trầm tư", "Bạn chọn \"trầm tư\".", None),
   ("Kiêu hãnh", "Bạn chọn \"kiêu hãnh\".", None),
   ("Cô đơn", "Bạn chọn \"cô đơn\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, từ ấy có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt một từ cho gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3B")),
 "Q2A.2_B": Q("Bạn thử nhìn đôi môi mím chặt, khóe miệng hơi trễ xuống. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Buồn", "Bạn thấy một nỗi buồn kín đáo.", None),
   ("Cứng rắn", "Bạn thấy sự cứng rắn, quyết tâm.", None),
   ("Chán", "Bạn thấy cô hơi chán ngồi làm mẫu.", None),
 ], fb="Một đôi môi không cười nói nhiều về tâm trạng.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Ginevra khoảng 16 tuổi, sắp đính hôn hoặc kết hôn. Biết vậy, bạn đọc gương mặt không cười ấy thế nào?", [
   ("Cô lo lắng về tương lai", "Bạn nghĩ cô lo lắng trước một cuộc sống mới.", None),
   ("Cô nghiêm trang vì dịp quan trọng", "Bạn nghĩ cô giữ vẻ nghiêm trang cho một dịp trọng đại.", None),
   ("Không liên quan", "Bạn thấy gương mặt ấy chỉ là tính cách của cô.", None),
 ], fb="Bức tranh có lẽ kỷ niệm lễ đính hôn của Ginevra.", d=q("Q2A.4_B"),
    **trig("Người dùng hỏi bức tranh vẽ nhân dịp gì", "C3")),
 "Q2A.4_B": Q("Nếu Ginevra mỉm cười như Mona Lisa, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Ấm áp hơn", "Bạn thấy bức tranh sẽ ấm áp hơn.", None),
   ("Mất cá tính", "Bạn thấy sẽ mất cái riêng của cô.", None),
   ("Bí ẩn khác", "Bạn thấy sẽ có một kiểu bí ẩn khác.", None),
 ], fb="Thử đổi một nét mặt là cách thấy họa sĩ đã chọn kỹ thế nào.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Làn da nhợt sáng, mịn như sứ, gần như không có màu hồng. Bạn thấy màu da ấy gợi gì?", [
   ("Sự thanh khiết", "Bạn thấy sự thanh khiết.", None),
   ("Như tượng", "Bạn thấy gương mặt như tượng đá.", None),
   ("Hơi ốm yếu", "Bạn thấy cô hơi xanh xao.", None),
 ], fb="Làn da sáng nổi bật trên nền lá tối.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Gương mặt sáng nhất tranh, ngay giữa vầng lá tối. Bạn thấy sự tương phản ấy làm gì?", [
   ("Như ánh trăng", "Bạn thấy gương mặt như vầng trăng giữa đêm.", None),
   ("Kéo mắt vào giữa", "Bạn thấy mắt bị kéo ngay vào gương mặt.", None),
   ("Làm cô cô đơn", "Bạn thấy cô như một mình giữa bóng tối.", None),
 ], fb="Sáng trên nền tối là cách giữ mắt người xem.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn mái tóc của Ginevra nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Những lọn tóc xoăn", "Bạn để ý những lọn tóc xoăn nhỏ ôm gương mặt.", q("Q2B.2_A")),
   ("Dải băng trên tóc", "Bạn để ý dải băng mỏng vắt ngang đầu.", q("Q2B.2_B")),
   ("Màu tóc", "Bạn để ý màu tóc nâu vàng óng.", q("Q2B.2_C")),
   ("Đường ngôi giữa", "Bạn để ý đường ngôi chẻ giữa trán cao.", q("Q2B.2_B")),
 ], fb="Mái tóc là chỗ Leonardo vẽ tỉ mỉ nhất."),
 "Q2B.2_A": Q("Mình đã phóng to những lọn tóc xoăn trên màn hình rồi đó: từng lọn nhỏ được vẽ tỉ mỉ, sáng lên trên nền lá tối. Bạn thấy chúng thế nào?", [
   ("Sống động", "Bạn thấy chúng sống động, như có thể chạm vào.", None),
   ("Như những chiếc lò xo", "Bạn thấy chúng như những chiếc lò xo nhỏ.", None),
   ("Như trang sức", "Bạn thấy chúng như một chiếc khung trang sức quanh gương mặt.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử đếm vài lọn tóc nhé.", None),
 ], fb="Leonardo say mê vẽ những đường xoắn: tóc, nước, cây cỏ.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Những lọn tóc xoăn lặp lại hình xoắn của những chùm lá bách xù phía sau. Bạn thấy hai thứ ấy giống nhau không?", [
   ("Giống", "Bạn thấy tóc và lá cùng một nhịp xoắn.", None),
   ("Không giống", "Bạn thấy tóc mềm, lá nhọn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn tóc rồi nhìn lá nhé.", None),
 ], fb="Nhịp lặp giữa tóc và lá nối cô gái với cây bách xù mang tên cô.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu tóc cô được búi gọn, không còn những lọn xoăn, bạn nghĩ bức chân dung sẽ khác đi thế nào?", [
   ("Nghiêm hơn", "Bạn thấy cô sẽ nghiêm hơn nữa.", None),
   ("Mất sự sống động", "Bạn thấy bức tranh mất phần sống động nhất.", None),
   ("Gương mặt nổi bật hơn", "Bạn thấy gương mặt sẽ nổi bật hơn.", None),
 ], fb="Mái tóc xoăn là điểm mềm mại duy nhất của một gương mặt nghiêm.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Một dải băng mỏng vắt ngang đầu, đường ngôi chẻ giữa trán cao. Bạn thấy kiểu tóc ấy cho biết gì?", [
   ("Cô là người quý tộc", "Bạn thấy kiểu tóc của một cô gái nhà quyền quý.", None),
   ("Cô đứng đắn", "Bạn thấy sự đứng đắn, gọn gàng.", None),
   ("Theo thời trang thời ấy", "Bạn nghĩ đó là kiểu tóc thịnh hành thời ấy.", None),
 ], fb="Trang phục và kiểu tóc là dấu hiệu của một người, một thời.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi Ginevra là ai", "C2")),
 "Q2B.3_B": Q("Ginevra là người đẹp nổi tiếng ở Florence, được nhiều nhà thơ viết về, cả Lorenzo de' Medici. Biết vậy, bạn nhìn cô khác đi không?", [
   ("Có, thấy cô quan trọng hơn", "Bạn thấy cô là một nhân vật nổi tiếng thời ấy.", None),
   ("Có, thấy cô đẹp hơn", "Bạn thấy cô đẹp hơn khi biết người ta ca ngợi.", None),
   ("Không khác", "Bạn thấy cô vẫn như vậy.", None),
 ], fb="Ginevra là đề tài của mười bài thơ và hai bài sonnet.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi Ginevra có nổi tiếng không", "C9")),
 "Q2B.2_C": Q("Màu tóc nâu vàng óng gần với màu những chùm lá phía sau. Bạn thấy màu ấy làm gì cho bức tranh?", [
   ("Làm tóc hòa vào nền", "Bạn thấy tóc như hòa vào bụi cây.", None),
   ("Làm ấm gương mặt", "Bạn thấy tóc ấm làm gương mặt nhợt bớt lạnh.", None),
   ("Làm khung cho gương mặt", "Bạn thấy tóc như khung tranh cho gương mặt.", None),
 ], fb="Màu tóc là cầu nối giữa gương mặt sáng và nền tối.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Bạn nhớ một bức ảnh chân dung của mình hay người thân: mái tóc làm gương mặt khác đi thế nào?", [
   ("Rất khác", "Bạn nhận ra kiểu tóc đổi hẳn cảm giác của gương mặt.", None),
   ("Không nhiều", "Bạn thấy gương mặt vẫn là chính.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức chân dung hơn năm trăm năm trở nên gần gũi.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bụi cây sau đầu Ginevra nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Lá kim nhọn", "Bạn để ý những chùm lá kim nhọn như ngôi sao.", q("Q2C.2_A")),
   ("Vầng tối sau đầu", "Bạn để ý bụi cây tạo vầng tối quanh đầu cô.", q("Q2C.2_B")),
   ("Khoảng trời xanh", "Bạn để ý những khoảng trời xanh lấp ló giữa lá.", q("Q2C.2_C")),
 ], fb="Bụi cây chiếm gần nửa nền, và nó không ở đó một cách tình cờ."),
 "Q2C.2_A": Q("Mình đã phóng to bụi cây trên màn hình rồi đó: những chùm lá kim nhọn xòe ra như ngôi sao trên nền trời xanh nhạt. Bạn đoán đó là cây gì?", [
   ("Cây thông", "Bạn đoán đó là cây thông.", None),
   ("Một loại cây gai", "Bạn đoán đó là một loại cây có gai.", None),
   ("Cây bách xù", "Bạn đoán đó là cây bách xù.", None),
   ("Mình không đoán được", "Không sao, mình kể ở câu sau nhé.", None),
 ], fb="Lá nhọn như sao là đặc điểm của cây bách xù.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Đó là cây bách xù, tiếng Ý là 'ginepro', nghe gần với tên Ginevra. Bạn thấy cách 'ký tên' bằng cây cỏ ấy thế nào?", [
   ("Thông minh", "Bạn thấy đó là một cách chơi chữ thông minh.", None),
   ("Dễ thương", "Bạn thấy dễ thương, như một lời nhắn bí mật.", None),
   ("Khó đoán", "Bạn thấy khó đoán nếu không biết tiếng Ý.", None),
 ], fb="Người xem thời ấy nhìn là hiểu ngay trò chơi chữ.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi cây sau đầu là cây gì", "C4")),
 "Q2C.4_A": Q("Bách xù còn là biểu tượng đức hạnh của phụ nữ thời ấy. Biết vậy, bạn thấy bụi cây nói gì về Ginevra?", [
   ("Cô là người đức hạnh", "Bạn thấy bụi cây ca ngợi đức hạnh của cô.", None),
   ("Cô được bảo vệ", "Bạn thấy bụi cây gai như hàng rào bảo vệ cô.", None),
   ("Một lời chúc", "Bạn thấy bụi cây như một lời chúc cho cô dâu tương lai.", None),
 ], fb="Một cây có thể vừa là tên vừa là lời khen.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Bụi cây sẫm màu bao quanh đầu cô như một vầng hào quang tối. Bạn thấy nó tạo cảm giác gì?", [
   ("Trang nghiêm", "Bạn thấy nó như một khung trang nghiêm.", None),
   ("U buồn", "Bạn thấy nó làm cô u buồn hơn.", None),
   ("Che chở", "Bạn thấy nó như che chở cô.", None),
 ], fb="Nền tối làm gương mặt sáng nổi bật hẳn lên.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Nếu sau đầu cô chỉ là bầu trời xanh trống trải, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Nhẹ nhàng hơn", "Bạn thấy bức tranh sẽ nhẹ nhàng, tươi sáng hơn.", None),
   ("Mất ý nghĩa", "Bạn thấy sẽ mất trò chơi chữ với tên cô.", None),
   ("Gương mặt bớt nổi", "Bạn thấy gương mặt sẽ bớt nổi bật.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Giữa những chùm lá, vài khoảng trời xanh lấp ló. Bạn thấy chúng làm gì cho bức tranh?", [
   ("Cho bức tranh thở", "Bạn thấy chúng làm bụi cây bớt nặng.", None),
   ("Nối với phong cảnh", "Bạn thấy màu xanh nối với phong cảnh bên phải.", None),
   ("Như những ô cửa nhỏ", "Bạn thấy chúng như những ô cửa nhỏ nhìn ra trời.", None),
 ], fb="Những khoảng trời nhỏ giữ cho nền tối không bị bí.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Mặt sau bức tranh cũng vẽ một nhành bách xù, quanh là vòng nguyệt quế và cành cọ. Bạn nghĩ vì sao cây ấy được vẽ ở cả hai mặt?", [
   ("Để nhấn mạnh tên cô", "Bạn nghĩ để nhấn mạnh tên Ginevra.", None),
   ("Để nói về đức hạnh", "Bạn nghĩ để nói về đức hạnh của cô.", None),
   ("Như một huy hiệu", "Bạn thấy nhành cây như huy hiệu riêng của cô.", None),
 ], fb="Mặt sau là một 'chân dung bằng biểu tượng' của Ginevra.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi mặt sau bức tranh vẽ gì", "C5")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn phong cảnh bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Mặt nước phẳng", "Bạn để ý mặt nước phẳng phản chiếu hàng cây.", q("Q2D.2_A")),
   ("Tháp nhọn xa", "Bạn để ý tháp nhọn mờ trong sương.", q("Q2D.2_A")),
   ("Hàng cây mảnh", "Bạn để ý những hàng cây thân mảnh.", q("Q2D.2_B")),
   ("Sương xanh", "Bạn để ý làn sương xanh phủ đồi xa.", q("Q2D.2_C")),
 ], fb="Phong cảnh là khoảng thở duy nhất của bức chân dung."),
 "Q2D.2_A": Q("Mình đã phóng to phong cảnh trên màn hình rồi đó: mặt nước phẳng phản chiếu hàng cây, xa xa là tháp nhọn trong sương xanh. Bạn thấy phong cảnh ấy thế nào?", [
   ("Yên bình", "Bạn thấy một miền quê yên bình.", None),
   ("Như giấc mơ", "Bạn thấy phong cảnh như trong mơ.", None),
   ("Xa xôi", "Bạn thấy nó rất xa, như một nơi cô nhớ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, phong cảnh khá nhỏ ở mép tranh.", None),
 ], fb="Phong cảnh mờ xa là nét quen thuộc trong tranh Leonardo.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Phong cảnh xa mờ dần và xanh dần. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Rất xa", "Bạn thấy không gian sâu và xa.", None),
   ("Có hơi nước", "Bạn thấy không khí ẩm, như có sương.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so màu cây gần với đồi xa nhé.", None),
 ], fb="Xa thì nhạt và xanh dần: một cách vẽ không khí mà Leonardo rất giỏi.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Nếu phải đặt tên cho phong cảnh ấy, bạn chọn tên nào?", [
   ("Quê nhà", "Bạn chọn \"quê nhà\".", None),
   ("Buổi sớm", "Bạn chọn \"buổi sớm\".", None),
   ("Nơi xa", "Bạn chọn \"nơi xa\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho phong cảnh là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Những hàng cây thân mảnh đứng dọc bờ nước, lá vàng nâu. Bạn thấy chúng gợi mùa nào?", [
   ("Mùa thu", "Bạn thấy lá vàng nâu gợi mùa thu.", None),
   ("Mùa xuân", "Bạn thấy cây mảnh như mới đâm chồi.", None),
   ("Không rõ mùa", "Bạn thấy khó đoán mùa.", None),
 ], fb="Màu lá phía xa hòa với màu tóc và bụi cây.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Phong cảnh chỉ chiếm một dải hẹp bên phải. Bạn thấy nó làm gì cho bức chân dung?", [
   ("Mở ra không gian", "Bạn thấy nó mở bức tranh ra bên ngoài.", None),
   ("Cân bằng nền tối", "Bạn thấy nó cân với bụi cây tối bên trái.", None),
   ("Gợi nơi cô sống", "Bạn nghĩ nó gợi vùng quê nơi cô sống.", None),
 ], fb="Một dải phong cảnh nhỏ cũng đủ làm bức chân dung thoáng ra.", d=b("BRANCH_3B")),
 "Q2D.2_C": Q("Làn sương xanh phủ lên những ngọn đồi xa. Bạn thấy màu xanh ấy thế nào cạnh làn da nhợt của Ginevra?", [
   ("Cùng lạnh", "Bạn thấy cả hai cùng mang vẻ lạnh.", None),
   ("Làm da sáng hơn", "Bạn thấy màu xanh làm da cô sáng hơn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt gương mặt rồi đồi xa nhé.", None),
 ], fb="Màu lạnh của phong cảnh hợp với vẻ nghiêm của cô.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu bỏ phong cảnh đi, bụi cây phủ kín cả nền, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Ngột ngạt", "Bạn thấy bức tranh sẽ ngột ngạt.", None),
   ("Tối hơn", "Bạn thấy bức tranh tối và nặng hơn.", None),
   ("Không khác mấy", "Bạn thấy gương mặt vẫn đủ giữ mắt.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức chân dung được sắp xếp nhé. Bạn thấy gì nổi rõ nhất?", [
   ("Gương mặt ở giữa", "Bạn thấy gương mặt sáng ngay giữa tranh.", None),
   ("Vòng tối quanh đầu", "Bạn thấy bụi cây tạo vòng tối quanh đầu.", None),
   ("Hai nửa khác nhau", "Bạn thấy nửa trái tối, nửa phải mở ra phong cảnh.", None),
   ("Mình không chắc", "Không sao, bạn thử nheo mắt nhìn cả bức tranh nhé.", None),
 ], fb="Bố cục đơn giản: một gương mặt sáng giữa nền tối và một khoảng mở.", d=q("Q2E.2")),
 "Q2E.2": Q("Cô quay người sang phải, gương mặt gần như nhìn thẳng. Có ý kiến cho rằng chân dung cưới thường quay sang trái, nên bức này có lẽ là chân dung đính hôn. Bạn thấy hướng quay ấy có ý nghĩa không?", [
   ("Có", "Bạn thấy chi tiết nhỏ ấy có thể kể nhiều chuyện.", None),
   ("Không nhiều", "Bạn thấy hướng quay không quan trọng lắm.", None),
   ("Mình chưa để ý hướng quay", "Không sao, bạn thử nhìn vai cô hướng về phía nào nhé.", None),
 ], fb="Thời ấy, chân dung phụ nữ thường được vẽ nhân dịp đính hôn hoặc cưới.", d=q("Q2E.5"),
    **trig("Người dùng hỏi bức tranh vẽ nhân dịp gì", "C3")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: phần dưới tranh đã bị cắt, đôi tay đã mất. Hãy tưởng tượng đôi tay đặt nhẹ trước ngực. Bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Mềm mại hơn", "Bạn thấy đôi tay sẽ làm cô mềm mại hơn.", None),
   ("Kể thêm chuyện", "Bạn thấy đôi tay có thể cầm gì đó, kể thêm chuyện.", None),
   ("Giống Mona Lisa", "Bạn thấy nó sẽ gần với Mona Lisa hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn mép dưới bức tranh nhé.", None),
 ], fb="Có người đã thử vẽ lại đôi tay dựa trên tỷ lệ vàng và bản vẽ của Leonardo.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi đôi tay của cô đâu", "C8")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt", "Bạn thấy gương mặt sáng nhất, như phát sáng.", q("Q2E.3_A")),
   ("Cổ và ngực", "Bạn thấy cổ và ngực cũng sáng lên.", q("Q2E.3_A")),
   ("Bầu trời bên phải", "Bạn thấy bầu trời xanh nhạt sáng phía xa.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng sáng tối nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng dịu làm gương mặt như tỏa sáng.", _light_entry=True),
 "Q2E.3_A": Q("Gương mặt và cổ sáng mịn, gần như không có bóng đổ gắt. Bạn thấy ánh sáng ấy tạo cảm giác gì?", [
   ("Như sứ", "Bạn thấy da như sứ trắng.", None),
   ("Mềm mại", "Bạn thấy ánh sáng mềm, dịu.", None),
   ("Lạnh", "Bạn thấy ánh sáng lạnh, xa cách.", None),
 ], fb="Leonardo chuyển sáng tối rất mềm trên gương mặt.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Nâu của tóc và áo, xanh sẫm của lá, trắng nhợt của da. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Ấm và lạnh cân nhau", "Bạn thấy nâu ấm cân với da lạnh.", None),
   ("Trầm, ít màu", "Bạn thấy bức tranh trầm, ít màu rực.", None),
   ("Làm gương mặt nổi", "Bạn thấy mọi màu đều đẩy gương mặt lên.", None),
 ], fb="Một bảng màu trầm làm gương mặt thành điểm sáng duy nhất.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bầu trời bên phải sáng hơn nền lá bên trái. Bạn thấy hai bên tạo cảm giác gì?", [
   ("Tối và mở", "Bạn thấy một bên khép, một bên mở.", None),
   ("Trong và ngoài", "Bạn thấy bên trái như trong nhà, bên phải như ngoài trời.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt hai mép tranh nhé.", None),
 ], fb="Hai nền khác nhau làm bức chân dung có chiều sâu.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to cổ áo trên màn hình rồi đó: dây buộc màu xanh ở cổ áo nâu, và mép tranh phía dưới đã bị cắt. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Một điểm màu tươi", "Bạn thấy dây xanh là điểm màu tươi hiếm hoi.", None),
   ("Dấu vết bị cắt", "Bạn thấy mép tranh cụt như nhắc phần đã mất.", None),
   ("Sự tỉ mỉ", "Bạn thấy từng mắt dây được vẽ tỉ mỉ.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn mép dưới giữa tranh nhé.", None),
 ], fb="Phần dưới bức tranh từng bị cắt, có lẽ vì hư hỏng.", d=b("BRANCH_3B")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Gương mặt sáng nhất ở ngay giữa bụi cây tối mang tên cô. Bạn thấy hai thứ ấy nói gì với nhau?",
   "Nếu bụi cây là hoa hồng thay vì bách xù, bạn nghĩ cô sẽ trông khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Gương mặt nghiêm và phong cảnh xa mờ ở cạnh nhau. Bạn thấy cô có đang nghĩ về nơi xa ấy không?",
   "Nếu phong cảnh là một thành phố đông đúc, bạn nghĩ gương mặt cô còn trầm tư như vậy không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Lọn tóc xoăn và chùm lá bách xù cùng một nhịp xoắn. Bạn thấy họa sĩ muốn nối cô với cây thế nào?",
   "Nếu tóc thẳng, bạn nghĩ sự liên hệ ấy còn rõ không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Bên trái là bụi cây tối, bên phải là phong cảnh mở. Bạn thấy hai bên cân nhau thế nào?",
   "Nếu đổi chỗ hai bên, bạn nghĩ bức tranh sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Gương mặt không cười, đôi tay đã mất. Bạn thấy bức chân dung còn thiếu gì để hiểu cô hơn?",
   "Nếu còn đôi tay, bạn nghĩ cô sẽ đặt chúng thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Mái tóc ấm, làn da lạnh, nền lá tối. Bạn thấy màu tóc làm gì giữa hai thứ ấy?",
   "Nếu tóc đen sẫm, bạn nghĩ gương mặt còn nổi bật như vậy không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức chân dung là gì?", [
   ("Lạnh lùng", "Bạn thấy vẻ lạnh lùng, xa cách.", q("Q3A.2_A")),
   ("Trầm tư", "Bạn thấy cô đang chìm trong suy nghĩ.", q("Q3A.2_B")),
   ("Đẹp và nghiêm", "Bạn thấy vẻ đẹp đi cùng sự nghiêm nghị.", q("Q3A.2_C")),
   ("Buồn", "Bạn thấy một nỗi buồn kín đáo.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: đẹp mà lạnh, trẻ mà già dặn.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự lạnh lùng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ánh mắt", "Bạn thấy nó ở ánh mắt thờ ơ.", None),
   ("Ở làn da", "Bạn thấy nó ở làn da nhợt sáng.", None),
   ("Ở bụi cây tối", "Bạn thấy nó ở vầng lá tối sau đầu.", None),
 ], fb="Sự lạnh lùng được kể bằng cả gương mặt lẫn nền.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự trầm tư ấy làm bạn cảm thấy thế nào?", [
   ("Tò mò", "Bạn tò mò cô đang nghĩ gì.", None),
   ("Đồng cảm", "Bạn đồng cảm với một cô gái sắp bước sang đời mới.", None),
   ("Tôn trọng", "Bạn tôn trọng sự riêng tư của cô.", None),
 ], fb="Một gương mặt trầm tư mời người xem đoán suy nghĩ.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự trầm tư rõ hơn. Đó là chi tiết nào?", [
   ("Đôi mắt sụp mi", "Bạn chọn đôi mắt nặng mí.", q("Q3A.4")),
   ("Đôi môi mím", "Bạn chọn đôi môi mím.", q("Q3A.4")),
   ("Ánh mắt không chào đón", "Bạn chọn ánh mắt không nhìn ai; mình cùng nghĩ thêm về điều đó nhé.", q("Q3B.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Vẻ đẹp và sự nghiêm nghị hòa với nhau thế nào, theo bạn?", [
   ("Làm nhau sâu hơn", "Bạn thấy vẻ nghiêm làm vẻ đẹp sâu hơn.", None),
   ("Hơi đối lập", "Bạn thấy chúng hơi đối lập nhau.", None),
   ("Như một lời khen", "Bạn thấy đó là cách khen một người vừa đẹp vừa đứng đắn.", None),
 ], fb="Mặt sau bức tranh viết: 'Vẻ đẹp tô điểm đức hạnh'.", d=q("Q3A.4"),
    **trig("Người dùng hỏi khẩu hiệu mặt sau nghĩa là gì", "C5")),
 "Q3A.2_D": Q("Nỗi buồn ấy hướng về điều gì, theo bạn?", [
   ("Về tương lai", "Bạn nghĩ cô buồn về cuộc sống sắp tới.", None),
   ("Về một người", "Bạn nghĩ cô buồn vì một người nào đó.", None),
   ("Chỉ là tính cách", "Bạn thấy đó chỉ là nét mặt tự nhiên của cô.", None),
 ], fb="Những bài thơ thời ấy kể về tình bạn của Ginevra với một nhà ngoại giao Venice.", d=q("Q3A.4"),
    **trig("Người dùng hỏi Bembo là ai", "C6")),
 "Q3A.2_E": Q("Nếu đi từ bụi cây tối sang phong cảnh sáng, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ khép sang mở", "Bạn thấy từ khép kín sang mở rộng.", None),
   ("Từ nặng sang nhẹ", "Bạn thấy từ nặng nề sang nhẹ nhõm.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc từ trái sang phải là đọc bức tranh như một hành trình.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại gương mặt", "Bạn muốn nhìn lại gương mặt, mình cùng quay về giữa tranh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Ánh mắt không chào đón", "Bạn chọn nghĩ về ánh mắt cô và chỗ mình đứng.", b("BRANCH_3B")),
   ("Vẻ đẹp và đức hạnh", "Bạn chọn nghĩ về ý nghĩa của bụi cây và khẩu hiệu.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại gương mặt, cũng có thể giữ lại tính cách. Theo bạn, bức tranh này giữ lại điều gì?", [
   ("Gương mặt", "Bạn thấy bức tranh giữ lại gương mặt của Ginevra.", None),
   ("Tính cách", "Bạn thấy bức tranh giữ lại tính cách nghiêm nghị của cô.", None),
   ("Một dịp quan trọng", "Bạn thấy bức tranh giữ lại khoảnh khắc đính hôn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Bức tranh được ngưỡng mộ vì nắm bắt được tính cách của Ginevra.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức chân dung này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy vẻ lạnh lùng ấy.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác có thể thấy cô hiền hòa.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý mắt, người để ý tóc, người để ý bụi cây.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Ginevra nhìn ra phía trước, nhưng như không để ý tới bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một người lạ", "Bạn thấy mình như người lạ cô không quen.", q("Q3B.2_A")),
   ("Như họa sĩ đang vẽ", "Bạn thấy mình như Leonardo đang ngồi vẽ cô.", q("Q3B.2_B")),
   ("Như người cầu hôn", "Bạn thấy mình như người sắp đính hôn với cô.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức chân dung đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Là người lạ đứng trước cô, bạn muốn nói gì?", [
   ("Chào cô", "Bạn muốn chào cô một câu.", None),
   ("Hỏi cô đang nghĩ gì", "Bạn muốn hỏi cô đang nghĩ gì.", None),
   ("Không nói gì", "Bạn thấy nên im lặng.", None),
 ], fb="Đặt mình trước nhân vật là cách bước vào bức tranh.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Là Leonardo trẻ đang vẽ, bạn nghĩ mình sẽ khó nhất ở phần nào?", [
   ("Ánh mắt", "Bạn nghĩ khó nhất là bắt được ánh mắt.", None),
   ("Mái tóc", "Bạn nghĩ khó nhất là từng lọn tóc.", None),
   ("Tính cách", "Bạn nghĩ khó nhất là vẽ được tính cách.", None),
 ], fb="Leonardo vẽ bức này khi mới khoảng hơn hai mươi tuổi.", d=q("Q3B.5"),
    **trig("Người dùng hỏi Leonardo vẽ khi nào", "C1")),
 "Q3B.2_C": Q("Nếu bạn là người sắp đính hôn với cô, ánh mắt ấy làm bạn cảm thấy thế nào?", [
   ("Lo lắng", "Bạn thấy lo vì cô không cười.", None),
   ("Tôn trọng", "Bạn thấy tôn trọng một người nghiêm túc.", None),
   ("Tò mò", "Bạn muốn hiểu cô hơn.", None),
 ], fb="Bức tranh có lẽ được vẽ nhân dịp đính hôn.", d=q("Q3B.5"),
    **trig("Người dùng hỏi bức tranh vẽ nhân dịp gì", "C3")),
 "Q3B.2_D": Q("Mình thử tưởng tượng Ginevra có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Vẽ nhanh lên", "Bạn nghe cô nói \"vẽ nhanh lên\".", None),
   ("Tôi đang nghĩ", "Bạn nghe cô nói \"tôi đang nghĩ\".", None),
   ("Mình không đoán được", "Một đôi môi mím thì khó đoán lời, có lẽ cô để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng Ginevra quay hẳn sang nhìn ra phong cảnh, không nhìn về phía trước. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mơ màng hơn", "Bạn thấy cô sẽ mơ màng hơn.", None),
   ("Xa cách hơn", "Bạn thấy cô càng xa cách.", None),
   ("Mất sức hút", "Bạn thấy ánh mắt phía trước là sức hút chính.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bụi bách xù tượng trưng đức hạnh, mặt sau viết 'Vẻ đẹp tô điểm đức hạnh'. Bạn thấy bức tranh nói gì về Ginevra?", [
   ("Cô đẹp và đức hạnh", "Bạn đọc ra lời khen cả vẻ đẹp lẫn đức hạnh.", q("Q3C.2_A")),
   ("Đức hạnh quan trọng hơn", "Bạn đọc ra đức hạnh được đặt trước vẻ đẹp.", q("Q3C.2_B")),
   ("Một lời chúc cưới", "Bạn đọc ra một lời chúc cho cô dâu tương lai.", q("Q3C.2_C")),
 ], fb="Mặt trước và mặt sau cùng nói về một con người.",
    **trig("Người dùng hỏi mặt sau bức tranh", "C5")),
 "Q3C.2_A": Q("Nhớ lại một người bạn quý vì cả vẻ ngoài lẫn tính cách. Bạn sẽ vẽ biểu tượng gì cho người ấy?", [
   ("Một loài hoa", "Bạn chọn một loài hoa.", None),
   ("Một đồ vật", "Bạn chọn một đồ vật quen thuộc của họ.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức chân dung hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Khẩu hiệu nói vẻ đẹp chỉ 'tô điểm' cho đức hạnh. Bạn đồng ý với cách nghĩ ấy không?", [
   ("Đồng ý", "Bạn đồng ý: tính cách quan trọng hơn vẻ ngoài.", None),
   ("Không hẳn", "Bạn thấy cả hai đều quan trọng.", None),
   ("Mình chưa nghĩ tới", "Bạn chưa nghĩ tới điều này, và đó là một câu hỏi hay.", None),
 ], fb="Câu ấy nói về mối liên hệ giữa đức hạnh, trí tuệ và vẻ đẹp.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Nguyệt quế và cành cọ ở mặt sau là biểu tượng của Bernardo Bembo, một người bạn làm thơ với Ginevra. Bạn thấy chi tiết ấy làm câu chuyện thế nào?", [
   ("Thêm bí ẩn", "Bạn thấy câu chuyện thêm bí ẩn.", None),
   ("Lãng mạn", "Bạn thấy một tình bạn lãng mạn qua thơ.", None),
   ("Mình muốn biết thêm", "Bạn muốn biết thêm về Bembo.", None),
 ], fb="Chụp hồng ngoại còn thấy khẩu hiệu của Bembo dưới khẩu hiệu của Ginevra.", d=q("Q3C.6"),
    **trig("Người dùng hỏi Bembo là ai", "C6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức chân dung với ý 'vẻ đẹp và đức hạnh' trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức chân dung như lời ca ngợi vẻ đẹp và đức hạnh. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi hiểu các biểu tượng, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy cô gần hơn", "Bạn thấy Ginevra gần gũi hơn khi biết câu chuyện của cô.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại bụi cây", "Bạn muốn nhìn lại bụi cây, mình cùng quay về sau đầu cô nhé.", b("BRANCH_2C")),
 ], fb="Hiểu biểu tượng thường làm bức chân dung đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, ở đâu?", "", q("Q3D.2_A"), {"context": ["C1"]}),
   ("Ginevra là ai?", "", q("Q3D.2_B"), {"context": ["C2", "C9"]}),
   ("Vẽ nhân dịp gì?", "", q("Q3D.2_C"), {"context": ["C3"]}),
   ("Cây sau đầu là cây gì?", "", q("Q3D.2_D"), {"context": ["C4"]}),
   ("Mặt sau vẽ gì?", "", q("Q3D.2_E"), {"context": ["C5", "C6"]}),
   ("Vì sao cô không cười?", "", q("Q3D.2_F"), {"context": ["C7"]}),
   ("Đôi tay đâu rồi?", "", q("Q3D.2_G"), {"context": ["C8"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Đây là bức tranh duy nhất của Leonardo được trưng bày ở châu Mỹ, mua năm 1967 với giá kỷ lục. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó quý hơn", "Bạn thấy bức tranh quý hơn.", S4),
   ("Mình tò mò về hành trình của nó", "Bạn tò mò bức tranh đã đi qua những đâu.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn là chính nó.", S4),
 ], fb="Giá trị một bức tranh không chỉ nằm ở con số."),
 "Q3D.2_B": Q("Ginevra là người đẹp nổi tiếng ở Florence, được Lorenzo de' Medici viết sonnet. Bạn có muốn nhìn lại gương mặt cô không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về gương mặt nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm về người mẫu giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Bức tranh có lẽ kỷ niệm lễ đính hôn của Ginevra năm 16 tuổi. Bạn thấy biết điều ấy có đổi cách bạn hiểu gương mặt cô không?", [
   ("Có", "Bạn thấy gương mặt nghiêm giờ có thêm ý nghĩa.", S4),
   ("Không", "Bạn thấy gương mặt vẫn như vậy.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Dịp vẽ tranh là một chìa khóa để đọc chân dung."),
 "Q3D.2_D": Q("Bách xù là 'ginepro', gần tên Ginevra, và là biểu tượng đức hạnh. Bạn có muốn nhìn lại bụi cây không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về bụi bách xù nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một cái cây có thể là cả một lời giới thiệu."),
 "Q3D.2_E": Q("Mặt sau là nhành bách xù trong vòng nguyệt quế và cành cọ, cùng khẩu hiệu 'Vẻ đẹp tô điểm đức hạnh'. Bạn thấy mặt sau ấy thế nào?", [
   ("Như một chữ ký", "Bạn thấy mặt sau như chữ ký của Ginevra.", None),
   ("Như một bài thơ", "Bạn thấy mặt sau như một bài thơ bằng hình.", None),
   ("Mình muốn xem nó", "Bạn muốn được xem mặt sau tận mắt.", None),
 ], fb="Bức tranh có hai mặt, kể cùng một câu chuyện.", d=S4),
 "Q3D.2_F": Q("Cô đẹp nhưng nghiêm, không cười, ánh mắt thờ ơ. Bạn thấy vì sao Leonardo không vẽ cô mỉm cười?", [
   ("Vì đó là tính cách thật", "Bạn nghĩ Leonardo vẽ đúng tính cách của cô.", S4),
   ("Vì dịp trang trọng", "Bạn nghĩ một dịp trang trọng cần gương mặt nghiêm.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Bức tranh được ngưỡng mộ vì nắm bắt được tính cách của cô."),
 "Q3D.2_G": Q("Phần dưới tranh đã bị cắt, có lẽ vì hư hỏng, mang theo đôi tay. Bạn có tiếc không?", [
   ("Rất tiếc", "Bạn tiếc vì không biết đôi tay ban đầu ra sao.", S4),
   ("Không lắm", "Bạn thấy gương mặt đã đủ.", S4),
   ("Mình muốn xem bản vẽ lại", "Bạn muốn xem bản vẽ lại đôi tay.", S4),
 ], fb="Có người đã vẽ lại đôi tay dựa trên tỷ lệ vàng và bản vẽ của Leonardo."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt Ginevra", "Bạn nhìn từ chính cô: ngồi yên hàng giờ, nghĩ về tương lai.", None),
   ("Qua mắt Leonardo trẻ", "Bạn nhìn từ người họa sĩ trẻ: làm sao vẽ được một gương mặt không cười.", None),
   ("Qua mắt Bembo", "Bạn nhìn từ người bạn làm thơ: một chân dung để nhớ.", None),
   ("Qua mắt anh trai cô", "Bạn nhìn từ Giovanni, bạn của Leonardo: em gái mình trong tranh của bạn mình.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một Ginevra khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước ánh mắt ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn gương mặt nhợt sáng của Ginevra, đôi mắt sụp mi và đôi môi không cười.",
  "Bạn đã để ý những lọn tóc xoăn tỉ mỉ ôm lấy gương mặt.",
  "Bạn nhớ bụi bách xù sau đầu cô, cây 'ginepro' mang tên Ginevra.",
  "Bạn đã nhìn ra phong cảnh bên phải: mặt nước phẳng, hàng cây mảnh, tháp nhọn trong sương.",
  "Bạn nhớ mép tranh bị cắt, nơi đôi tay của cô đã mất.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
