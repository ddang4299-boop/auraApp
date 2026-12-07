"""Kịch bản Socratic: Tình yêu thiêng liêng và tình yêu trần tục (Titian). Chạy: python content/paintings/sacred-and-profane-love/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Sacred and Profane Love"
BRIEF = {
 "title_vi": "Tình yêu thiêng liêng và tình yêu trần tục", "artist_vi": "Titian", "painting_type": "figure",
 "figure_terms": "hai người phụ nữ và cậu bé có cánh",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Người phụ nữ mặc áo", "short": "Người mặc áo",
   "keywords": ["người mặc áo", "áo lụa", "găng tay", "cô dâu", "chiếc bát", "bên trái"]},
  {"id": "BRANCH_2B", "title": "Người phụ nữ khoác áo đỏ", "short": "Người khoác áo đỏ",
   "keywords": ["áo choàng đỏ", "khỏa thân", "bình bốc khói", "vệ nữ", "giơ cao", "bên phải"]},
  {"id": "BRANCH_2C", "title": "Cậu bé và bể nước", "short": "Cậu bé có cánh",
   "keywords": ["cậu bé có cánh", "thần tình yêu", "khuấy nước", "mặt nước", "cái đĩa", "vòi nước"]},
  {"id": "BRANCH_2D", "title": "Hai phong cảnh", "short": "Phong cảnh",
   "keywords": ["phong cảnh", "lâu đài", "con thỏ", "tháp chuông", "đàn cừu", "săn"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự tĩnh lặng, cân bằng và bí ẩn giữa hai người phụ nữ"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng trước bể nước, giữa hai người phụ nữ"},
                 "BRANCH_3C": {"title": "Hai người, một gương mặt", "focus": "hai người giống nhau có thể là hai mặt của tình yêu"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, cho ai, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "aurelio", "đám cưới", "borghese"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, cho ai, bức tranh ở đâu",
   "content": "Titian vẽ bức tranh sơn dầu này có lẽ vào năm 1514, khi còn trẻ. Người đặt vẽ có lẽ là Niccolò Aurelio, thư ký Hội đồng Mười của Venice, để mừng đám cưới với một góa phụ trẻ tên Laura Bagarotto. Huy hiệu của ông được chạm trên bể nước. Tranh nay ở Phòng trưng bày Borghese, Rome."},
  {"code": "C2", "topic": "Cái tên của bức tranh", "source": W, "keywords": ["tên tranh", "tên gọi", "kiểm kê", "1693", "thần thánh"],
   "trigger_condition": "Hỏi vì sao tranh có tên này, ai đặt tên",
   "content": "Cái tên chỉ được ghi lần đầu năm 1693, trong một bản kiểm kê, dưới dạng 'Tình yêu thần thánh và tình yêu trần tục'. Vì vậy nó có thể hoàn toàn không đúng ý ban đầu. Dù giới sử học nghệ thuật đã viết rất nhiều về bức tranh, những điều cơ bản như hai người phụ nữ là ai vẫn còn tranh cãi."},
  {"code": "C3", "topic": "Hai Vệ Nữ song sinh", "source": W, "certainty": "contested", "keywords": ["hai người là ai", "song sinh", "panofsky", "vệ nữ thiên giới", "vệ nữ trần gian", "cô dâu"],
   "trigger_condition": "Hỏi hai người phụ nữ là ai",
   "content": "Năm 1969, Erwin Panofsky cho rằng hai người là 'hai Vệ Nữ song sinh', một ý tưởng có từ thời cổ đại và triết học Tân Platon thời Phục Hưng: người mặc áo là Vệ Nữ trần gian, người khỏa thân là Vệ Nữ thiên giới. Đây là cách giải thích được chấp nhận rộng rãi nhất. Có người khác lại cho rằng người mặc áo là cô dâu, được lý tưởng hóa, và chỉ người khỏa thân là Vệ Nữ."},
  {"code": "C4", "topic": "Ai thiêng liêng, ai trần tục", "source": W, "certainty": "contested", "keywords": ["thiêng liêng", "trần tục", "ngược", "ấn tượng đầu"],
   "trigger_condition": "Hỏi người nào là tình yêu thiêng liêng",
   "content": "Tới thế kỷ 20, người ta thường nhận rằng, trái với ấn tượng đầu tiên, nếu bức tranh thật sự vẽ hai dạng tình yêu thì người mặc áo là 'tình yêu trần tục', còn người khỏa thân mới là 'tình yêu thiêng liêng'."},
  {"code": "C5", "topic": "Áo cưới và lá sim", "source": W, "keywords": ["áo cưới", "lá sim", "găng tay", "dáng ngồi", "cơ thể"],
   "trigger_condition": "Hỏi về trang phục, dáng ngồi của người mặc áo",
   "content": "Bộ áo lộng lẫy của người bên trái nay thường được nhận là áo cô dâu; trên tóc nàng cài lá sim, loài cây linh thiêng với Vệ Nữ và cũng là hoa cô dâu đội. Nhìn kỹ, nửa dưới cơ thể nàng lẫn trong lớp vải và không khớp với nửa trên: mép bể có vẻ quá cao để ngồi, đầu gối lại dang rộng. Đây có thể là một trong những chỗ vẽ cơ thể chưa chuẩn thời trẻ của Titian."},
  {"code": "C6", "topic": "Cậu bé và bể nước", "source": W, "keywords": ["cậu bé", "thần tình yêu", "bể nước", "quan tài", "vòi nước", "chiếc đĩa"],
   "trigger_condition": "Hỏi cậu bé là ai, bể nước là gì",
   "content": "Hai người phụ nữ ngồi trên một chiếc quan tài đá La Mã cổ đã được biến thành bể nước, hoặc một bể nước làm giả kiểu quan tài. Nước chảy ra qua một vòi bằng đồng giữa hai người. Cậu bé có cánh ở giữa có thể là thần tình yêu Cupid, con của Vệ Nữ, hoặc chỉ là một thiên thần nhỏ; cậu nhìn chăm chú xuống nước và khuấy tay trong đó."},
  {"code": "C7", "topic": "Những hình chạm trên bể", "source": W, "certainty": "contested", "keywords": ["hình chạm", "phù điêu", "con ngựa", "edgar wind", "adam", "cain"],
   "trigger_condition": "Hỏi những hình chạm trên bể đá kể gì",
   "content": "Các cảnh chạm trên mặt trước bể chưa có cách đọc thống nhất. Edgar Wind mô tả: một người đàn ông bị đánh roi, một người phụ nữ bị kéo tóc, và một con ngựa không cương bị dắt đi bằng bờm, có lẽ là hình ảnh chế ngự dục vọng. Cách đọc khác, từ phải sang trái, thấy Adam và Eva bên cây tri thức, Cain giết Abel, và Thánh Phaolô ngã ngựa."},
  {"code": "C8", "topic": "Hai phong cảnh và những con thỏ", "source": W, "keywords": ["phong cảnh", "con thỏ", "lâu đài", "tháp chuông", "đàn cừu", "thợ săn"],
   "trigger_condition": "Hỏi về phong cảnh, hai con thỏ",
   "content": "Phong cảnh bên trái, sau người mặc áo, đi lên dốc tới một lâu đài hay làng có tường bao và tháp canh cao; gần đó là hai con thỏ, thời Phục Hưng thường tượng trưng cho sự sinh sôi hay dục vọng. Phong cảnh bên phải đi xuống, có ngôi làng với tháp chuông nhà thờ bên kia mặt nước, hai người cưỡi ngựa cùng chó săn đuổi thỏ, một đàn cừu với người chăn, và một đôi tình nhân ngồi gần đó."},
  {"code": "C9", "topic": "Phong cách và Giorgione", "source": W, "keywords": ["phong cách", "giorgione", "trưởng thành", "venice", "noli me tangere"],
   "trigger_condition": "Hỏi về phong cách, ảnh hưởng của Giorgione",
   "content": "Bố cục có những yếu tố gặp trong tranh của Giorgione, thầy hay bạn đồng nghiệp cũ của Titian, mất rất trẻ năm 1510. Nhưng bức tranh cho thấy phong cách riêng của Titian đã chín, không thể nhầm với Giorgione nữa. Cụm nhà bên trái cũng xuất hiện, lật ngược và không có tháp, trong bức 'Noli me tangere' cùng thời của ông."},
  {"code": "C10", "topic": "Lịch sử và chất liệu màu", "source": W, "keywords": ["scipione", "mua tranh", "1608", "chất màu", "xanh azurite", "đỏ son"],
   "trigger_condition": "Hỏi ai mua tranh, tranh dùng màu gì",
   "content": "Năm 1608, Hồng y Scipione Borghese, cháu Giáo hoàng Phaolô V và là nhà sưu tập lớn, mua bức tranh; từ đó tranh ở lại bộ sưu tập Borghese. Năm 2000, phân tích bằng tia X huỳnh quang cho thấy Titian dùng trắng chì, xanh azurite, vàng chì-thiếc, đỏ son và vàng đất."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Hai người phụ nữ là ai?",
                     "Người nào là tình yêu thiêng liêng?", "Huy hiệu trên bể nước là của ai?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: hai người phụ nữ ngồi hai đầu bể nước đá, một người mặc áo, một người khoác áo choàng đỏ, giữa họ là cậu bé có cánh. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Thanh bình", "Bạn cảm được sự thanh bình: không ai vội vã, không ồn ào.", q("Q1.1_A")),
   ("Bí ẩn", "Bạn thấy bí ẩn, như có một câu đố chưa giải.", q("Q1.1_B")),
   ("Cân bằng", "Bạn thấy hai bên tranh cân nhau.", q("Q1.1_C")),
   ("Rực rỡ", "Bạn thấy màu sắc rực rỡ: đỏ, trắng bạc, xanh trời.", q("Q1.1_D")),
   ("Sang trọng", "Bạn thấy sự sang trọng của lụa, kim loại và đá chạm.", q("Q1.1_E")),
   ("Lãng mạn", "Bạn thấy không khí lãng mạn, như một câu chuyện tình.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự thanh bình ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Gương mặt nhìn thẳng", "Bạn thấy sự thanh bình ở gương mặt điềm tĩnh của người mặc áo.", b("BRANCH_2A")),
   ("Dáng ngồi thoải mái", "Bạn thấy người khoác áo đỏ ngồi thong thả.", b("BRANCH_2B")),
   ("Đàn cừu", "Bạn thấy đàn cừu gặm cỏ ở phong cảnh xa.", b("BRANCH_2D")),
   ("Ánh chiều trên bầu trời", "Bạn thấy bầu trời dịu như buổi chiều.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự thanh bình ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự bí ẩn thường nằm ở điều chưa được nói ra. Bạn thấy nó rõ nhất ở đâu?", [
   ("Chiếc bình bốc khói", "Bạn thấy bí ẩn ở chiếc bình nhỏ bốc khói.", b("BRANCH_2B")),
   ("Chiếc bát kim loại", "Bạn thấy bí ẩn ở chiếc bát không nhìn thấy bên trong.", b("BRANCH_2A")),
   ("Bàn tay khuấy nước", "Bạn thấy cậu bé như đang tìm gì dưới nước.", b("BRANCH_2C")),
   ("Lâu đài trên đồi", "Bạn thấy bí ẩn ở lâu đài khép kín trên đồi.", b("BRANCH_2D")),
 ], fb="Bức tranh này đến nay vẫn là một câu đố với các nhà nghiên cứu.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự cân bằng ấy đến từ đâu, theo bạn?", [
   ("Hai người hai đầu bể", "Bạn thấy hai người phụ nữ cân nhau hai bên.", b("BRANCH_2E")),
   ("Đôi cánh nhỏ", "Bạn thấy cậu bé ở giữa như trục cân bằng.", b("BRANCH_2C")),
   ("Lâu đài trên đồi", "Bạn thấy lâu đài bên trái cân với tháp chuông bên phải.", b("BRANCH_2D")),
   ("Áo trắng và áo đỏ", "Bạn thấy màu trắng bạc cân với màu đỏ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem bức tranh được cân đo thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Màu sắc rực rỡ ấy nằm ở đâu rõ nhất với bạn?", [
   ("Áo choàng đỏ", "Bạn thấy màu đỏ rực của tấm áo choàng.", b("BRANCH_2B")),
   ("Áo lụa trắng bạc", "Bạn thấy lớp lụa trắng bạc óng ánh.", b("BRANCH_2A")),
   ("Tháp chuông bên hồ", "Bạn thấy mặt hồ và bầu trời xanh bên phải.", b("BRANCH_2D")),
   ("Áo trắng và áo đỏ", "Bạn thấy hai màu áo đối nhau.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem những màu ấy được dùng ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự sang trọng hiện ra ở đâu, theo bạn?", [
   ("Áo lụa trắng bạc", "Bạn thấy sự sang trọng ở bộ áo lụa.", b("BRANCH_2A")),
   ("Bàn tay đeo găng", "Bạn thấy đôi găng tay quý phái.", b("BRANCH_2A")),
   ("Chiếc đĩa trên mép bể", "Bạn thấy chiếc đĩa kim loại chạm trổ.", b("BRANCH_2C")),
   ("Áo choàng đỏ", "Bạn thấy tấm áo choàng đỏ như nhung.", b("BRANCH_2B")),
 ], fb="Mình cùng nhìn gần những chất liệu ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Không khí lãng mạn hiện ra ở đâu, theo bạn?", [
   ("Đôi cánh nhỏ", "Bạn thấy cậu bé có cánh như thần tình yêu.", b("BRANCH_2C")),
   ("Hai con thỏ", "Bạn thấy đôi thỏ nhỏ trong phong cảnh.", b("BRANCH_2D")),
   ("Gương mặt nghiêng", "Bạn thấy ánh nhìn dịu dàng của người khoác áo đỏ.", b("BRANCH_2B")),
   ("Gương mặt nhìn thẳng", "Bạn thấy vẻ đẹp như cô dâu của người mặc áo.", b("BRANCH_2A")),
 ], fb="Mình cùng tìm nơi câu chuyện tình bắt đầu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Người mặc áo", "Bạn chọn người phụ nữ mặc áo bên trái, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Người khoác áo đỏ", "Bạn chọn người phụ nữ bên phải, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Cậu bé có cánh", "Bạn chọn cậu bé ở giữa, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Phong cảnh", "Bạn chọn phong cảnh phía sau, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cách hai bên tranh cân nhau nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn người phụ nữ mặc áo bên trái nhé. Điều gì ở nàng thu hút bạn đầu tiên?", [
   ("Gương mặt nhìn thẳng", "Bạn để ý nàng nhìn thẳng ra ngoài, điềm tĩnh.", q("Q2A.2_A")),
   ("Bàn tay đeo găng", "Bạn để ý bàn tay đeo găng đặt trên chiếc bát.", q("Q2A.2_A")),
   ("Áo lụa trắng bạc", "Bạn để ý lớp lụa trắng bạc óng ánh.", q("Q2A.2_B")),
   ("Chiếc bát kim loại", "Bạn để ý chiếc bát tối màu dưới tay nàng.", q("Q2A.2_C")),
 ], fb="Người mặc áo là người duy nhất trong tranh nhìn ra phía người xem."),
 "Q2A.2_A": Q("Mình đã phóng to người mặc áo trên màn hình rồi đó: gương mặt nhìn thẳng, tóc vàng, tay đeo găng đặt lên chiếc bát kim loại. Ánh nhìn ấy cho bạn cảm giác gì?", [
   ("Điềm tĩnh", "Bạn thấy nàng điềm tĩnh.", None),
   ("Xa cách", "Bạn thấy nàng hơi xa cách.", None),
   ("Như đang suy nghĩ", "Bạn thấy nàng như đang chìm trong suy nghĩ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so ánh mắt nàng với người bên phải nhé.", None),
 ], fb="Một ánh nhìn thẳng thường kéo người xem vào tranh.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Bộ áo của nàng nay thường được nhận là áo cô dâu, trên tóc cài lá sim. Biết vậy, bạn nhìn nàng khác đi không?", [
   ("Có, thấy nàng như cô dâu", "Bạn thấy nàng như một cô dâu đang chờ.", None),
   ("Có, thấy nàng trang trọng hơn", "Bạn thấy nàng trang trọng hơn.", None),
   ("Không khác lắm", "Bạn thấy nàng vẫn bí ẩn như trước.", None),
 ], fb="Lá sim vừa là cây của Vệ Nữ, vừa là hoa của cô dâu.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi về trang phục của người mặc áo", "C5")),
 "Q2A.4_A": Q("Nếu người mặc áo có thể nói một câu với bạn, bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn kỹ", "Bạn nghe nàng nói \"hãy nhìn kỹ\".", None),
   ("Ta đang chờ", "Bạn nghe nàng nói \"ta đang chờ\".", None),
   ("Đừng vội đoán", "Bạn nghe nàng nói \"đừng vội đoán ta là ai\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn lớp lụa trắng bạc, những nếp gấp bắt sáng và tay áo đỏ. Bạn thấy chất vải ấy thế nào?", [
   ("Mềm và nặng", "Bạn thấy lụa vừa mềm vừa nặng.", None),
   ("Óng ánh như kim loại", "Bạn thấy lụa óng như bạc.", None),
   ("Quá lộng lẫy", "Bạn thấy bộ áo lộng lẫy hơn mức thường ngày.", None),
 ], fb="Vẽ được ánh lụa là tài năng nổi tiếng của các họa sĩ Venice.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nhìn kỹ, nửa dưới cơ thể nàng chìm trong lớp vải, đầu gối dang rộng, như không thật sự ngồi trên mép bể. Bạn thấy điều đó thế nào?", [
   ("Mình không để ý", "Bạn không để ý, vì lớp vải che hết.", None),
   ("Hơi lạ", "Bạn thấy dáng ngồi hơi lạ khi nhìn kỹ.", None),
   ("Không quan trọng", "Bạn thấy vẻ đẹp chung quan trọng hơn.", None),
 ], fb="Đây có thể là một chỗ vẽ cơ thể chưa chuẩn thời trẻ của Titian.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về dáng ngồi của người mặc áo", "C5")),
 "Q2A.2_C": Q("Nàng tựa tay lên chiếc bát kim loại tối màu mà ta không nhìn thấy bên trong. Bạn đoán trong bát có gì?", [
   ("Châu báu", "Bạn đoán trong bát là châu báu.", None),
   ("Hoa", "Bạn đoán trong bát là hoa.", None),
   ("Không có gì", "Bạn đoán bát trống.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, chính các nhà nghiên cứu cũng mỗi người nói một kiểu.", None),
 ], fb="Thứ trong bát đã được mô tả theo nhiều cách, dù không ai nhìn thấy nó.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Một bên là chiếc bát kín, một bên là chiếc bình bốc khói giơ cao. Bạn thấy hai vật ấy nói gì về hai người?", [
   ("Một người giữ, một người trao", "Bạn thấy một người giữ lại, một người dâng lên.", None),
   ("Trần gian và bầu trời", "Bạn thấy bát ở dưới, bình hướng lên trời.", None),
   ("Mình chưa thấy liên hệ", "Chưa thấy cũng không sao, bạn thử nhìn hai bàn tay một lần nữa nhé.", None),
 ], fb="Đặt hai vật cạnh nhau giúp thấy hai người khác nhau ra sao.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn người phụ nữ khoác áo đỏ bên phải nhé. Điều gì ở nàng thu hút bạn đầu tiên?", [
   ("Chiếc bình bốc khói", "Bạn để ý chiếc bình nhỏ nàng giơ cao.", q("Q2B.2_A")),
   ("Gương mặt nghiêng", "Bạn để ý nàng nghiêng đầu nhìn sang người bên kia.", q("Q2B.2_A")),
   ("Áo choàng đỏ", "Bạn để ý tấm áo choàng đỏ rực.", q("Q2B.2_B")),
   ("Dáng ngồi thoải mái", "Bạn để ý nàng ngồi thong thả trên mép bể.", q("Q2B.2_C")),
 ], fb="Người khoác áo đỏ là người duy nhất trong tranh đang làm một cử chỉ rõ ràng."),
 "Q2B.2_A": Q("Mình đã phóng to phần trên của người khoác áo đỏ rồi đó: gương mặt nghiêng nhìn sang, tay giơ cao chiếc bình nhỏ bốc khói trên nền trời. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Như đang dâng lễ", "Bạn thấy nàng như đang dâng một lễ vật.", None),
   ("Như đang mời gọi", "Bạn thấy nàng như đang mời người bên kia.", None),
   ("Như ngọn đuốc", "Bạn thấy chiếc bình như một ngọn đuốc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn làn khói bay lên nhé.", None),
 ], fb="Chiếc bình bốc khói có lẽ là một lư hương.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Nàng nghiêng đầu nhìn người mặc áo, nhưng người kia không nhìn lại. Bạn thấy hai người có đang trò chuyện không?", [
   ("Có, nàng đang thuyết phục", "Bạn thấy người khoác áo đỏ đang thuyết phục.", None),
   ("Không, mỗi người một thế giới", "Bạn thấy mỗi người ở trong thế giới riêng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, ánh nhìn một chiều ấy chính là điều bí ẩn.", None),
 ], fb="Ánh nhìn một chiều để lại cho người xem nhiều câu hỏi.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt tên cho người khoác áo đỏ, bạn chọn tên nào?", [
   ("Vệ Nữ", "Bạn chọn \"Vệ Nữ\".", None),
   ("Tình yêu thiêng liêng", "Bạn chọn \"tình yêu thiêng liêng\".", None),
   ("Người khuyên nhủ", "Bạn chọn \"người khuyên nhủ\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Các nhà nghiên cứu cũng đã đặt cho nàng nhiều cái tên khác nhau.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người khoác áo đỏ là ai", "C3")),
 "Q2B.2_B": Q("Tấm áo choàng đỏ vắt qua một vai, bay ra sau lưng nàng. Bạn thấy màu đỏ ấy làm gì cho bức tranh?", [
   ("Làm nàng nổi bật", "Bạn thấy màu đỏ kéo mắt về phía nàng.", None),
   ("Cân với áo trắng bên kia", "Bạn thấy đỏ cân với trắng bạc bên trái.", None),
   ("Như ngọn lửa", "Bạn thấy tấm áo như ngọn lửa.", None),
 ], fb="Màu đỏ son là một trong những màu Titian dùng trong bức tranh.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Người bên trái mặc kín, người bên phải gần như không mặc gì. Bạn thấy sự đối lập ấy gợi điều gì?", [
   ("Trần gian và thiên giới", "Bạn thấy một người thuộc trần gian, một người thuộc bầu trời.", None),
   ("Che giấu và cởi mở", "Bạn thấy một người che giấu, một người cởi mở.", None),
   ("Chỉ là hai cách vẽ đẹp", "Bạn thấy đó là hai cách vẽ vẻ đẹp.", None),
 ], fb="Trái với ấn tượng đầu, nhiều người cho rằng người khỏa thân mới là tình yêu thiêng liêng.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người nào là tình yêu thiêng liêng", "C4")),
 "Q2B.2_C": Q("Nàng ngồi thong thả trên mép bể, một tay chống xuống, một tay giơ cao. Bạn thấy dáng ngồi ấy thế nào?", [
   ("Tự nhiên", "Bạn thấy dáng ngồi rất tự nhiên.", None),
   ("Tự tin", "Bạn thấy nàng rất tự tin.", None),
   ("Như tượng cổ", "Bạn thấy nàng như một bức tượng cổ.", None),
 ], fb="Dáng ngồi của nàng vững hơn hẳn người bên trái.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("So với người bên trái, bạn thấy ai ngồi thoải mái hơn?", [
   ("Người khoác áo đỏ", "Bạn thấy người bên phải thoải mái hơn.", None),
   ("Người mặc áo", "Bạn thấy người bên trái vững vàng hơn.", None),
   ("Như nhau", "Bạn thấy hai người ngồi như nhau.", None),
 ], fb="So hai người là cách nhanh nhất thấy họa sĩ vẽ họ khác nhau ra sao.", d=b("BRANCH_3B")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn cậu bé có cánh và bể nước ở giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Bàn tay khuấy nước", "Bạn để ý cậu bé khuấy tay xuống nước.", q("Q2C.2_A")),
   ("Đôi cánh nhỏ", "Bạn để ý đôi cánh nhỏ sau lưng cậu.", q("Q2C.2_A")),
   ("Chiếc đĩa trên mép bể", "Bạn để ý chiếc đĩa kim loại trên mép bể.", q("Q2C.2_B")),
   ("Vòi nước bằng đồng", "Bạn để ý vòi nước bằng đồng phía dưới.", q("Q2C.2_C")),
 ], fb="Cậu bé là nhân vật nhỏ nhất nhưng đứng đúng giữa tranh."),
 "Q2C.2_A": Q("Mình đã phóng to cậu bé trên màn hình rồi đó: cậu cúi người qua mép bể, một tay khuấy xuống nước, cạnh đó là chiếc đĩa kim loại. Bạn nghĩ cậu đang làm gì?", [
   ("Tìm thứ gì dưới nước", "Bạn thấy cậu như đang tìm gì đó.", None),
   ("Nghịch nước", "Bạn thấy cậu chỉ đang nghịch nước.", None),
   ("Khuấy cho hai thứ hòa vào nhau", "Bạn thấy cậu như đang trộn một thứ gì.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ánh mắt cậu hướng vào đâu nhé.", None),
 ], fb="Cậu bé nhìn chăm chú xuống nước, không để ý ai.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Cậu bé có thể là thần tình yêu Cupid, con của Vệ Nữ, hoặc chỉ là một thiên thần nhỏ. Bạn thấy cậu giống ai hơn?", [
   ("Thần tình yêu", "Bạn thấy cậu là thần tình yêu.", None),
   ("Một thiên thần nhỏ", "Bạn thấy cậu chỉ là thiên thần nhỏ trang trí.", None),
   ("Một đứa trẻ bình thường", "Bạn thấy cậu như đứa trẻ hiếu động.", None),
 ], fb="Nếu là thần tình yêu, cậu nối hai người phụ nữ với nhau.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi cậu bé là ai", "C6")),
 "Q2C.4_A": Q("Nếu cậu bé ngẩng lên nói với hai người phụ nữ một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Nhìn này", "Bạn nghe cậu gọi \"nhìn này\".", None),
   ("Hai người giống nhau quá", "Bạn nghe cậu nói hai người giống nhau.", None),
   ("Nước lạnh quá", "Bạn nghe cậu kêu nước lạnh.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cậu bé có lẽ thích im lặng.", None),
 ], fb="Tưởng tượng lời nói làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Trên mép bể, gần người khoác áo đỏ, là một chiếc đĩa kim loại nông có trang trí bên trong. Bạn nghĩ chiếc đĩa để làm gì?", [
   ("Đựng nước", "Bạn nghĩ đĩa để múc nước.", None),
   ("Một lễ vật", "Bạn nghĩ đĩa là một lễ vật.", None),
   ("Chỉ để trang trí", "Bạn nghĩ đĩa chỉ để làm đẹp.", None),
 ], fb="Có người từng tìm huy hiệu cô dâu trong đĩa, nhưng nhìn kỹ sau khi tranh được làm sạch thì không phải.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Hai người ngồi trên một chiếc quan tài đá La Mã cổ đã được biến thành bể nước. Bạn thấy điều đó thế nào?", [
   ("Lạ", "Bạn thấy ngồi trên quan tài thật lạ.", None),
   ("Như sự sống mới", "Bạn thấy nước chảy ra từ quan tài như sự sống mới.", None),
   ("Mình không nhận ra đó là quan tài", "Không sao, mép bể rộng thế này vốn không có ở quan tài thật.", None),
 ], fb="Có thể đó là một bể nước làm giả kiểu quan tài cổ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi bể nước là gì", "C6")),
 "Q2C.2_C": Q("Phía dưới, nước chảy ra từ một vòi bằng đồng, cạnh đó là một tấm huy hiệu chạm trên bể. Bạn nghĩ tấm huy hiệu ấy cho biết gì?", [
   ("Ai là chủ bức tranh", "Bạn đoán huy hiệu cho biết người đặt vẽ.", None),
   ("Một gia đình quyền thế", "Bạn đoán đó là dấu của một dòng họ.", None),
   ("Mình không nhìn thấy nó", "Không sao, huy hiệu khá nhỏ; bạn thử nhìn ngay trên vòi nước nhé.", None),
 ], fb="Huy hiệu là của Niccolò Aurelio, người có lẽ đã đặt vẽ bức tranh.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi huy hiệu là của ai", "C1")),
 "Q2C.3_C": Q("Một người đặt tên mình vào bức tranh mừng đám cưới, qua một tấm huy hiệu nhỏ. Bạn thấy cách làm ấy thế nào?", [
   ("Kín đáo", "Bạn thấy cách ký tên rất kín đáo.", None),
   ("Tự hào", "Bạn thấy ông muốn mọi người biết.", None),
   ("Như một món quà", "Bạn thấy bức tranh như một món quà cưới.", None),
 ], fb="Nhiều bức tranh thời Phục Hưng mang dấu của người đặt vẽ.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn phong cảnh phía sau nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tháp chuông bên hồ", "Bạn để ý ngôi làng có tháp chuông bên phải.", q("Q2D.2_A")),
   ("Người cưỡi ngựa săn thỏ", "Bạn để ý hai người cưỡi ngựa đuổi theo thỏ.", q("Q2D.2_A")),
   ("Lâu đài trên đồi", "Bạn để ý lâu đài có tháp canh bên trái.", q("Q2D.2_B")),
   ("Hai con thỏ", "Bạn để ý hai con thỏ nhỏ bên trái.", q("Q2D.2_B")),
 ], fb="Sau mỗi người phụ nữ là một phong cảnh khác hẳn nhau."),
 "Q2D.2_A": Q("Mình đã phóng to phong cảnh bên phải trên màn hình rồi đó: tháp chuông nhà thờ bên hồ, hai người cưỡi ngựa săn thỏ, đàn cừu trên đồng cỏ. Bạn thấy phong cảnh ấy thế nào?", [
   ("Yên bình", "Bạn thấy một làng quê yên bình.", None),
   ("Rộng mở", "Bạn thấy không gian rộng mở, xuống dốc ra mặt nước.", None),
   ("Có nhiều câu chuyện nhỏ", "Bạn thấy nhiều câu chuyện nhỏ: săn, chăn cừu.", None),
   ("Mình không nhìn thấy rõ", "Không sao, các chi tiết rất nhỏ; bạn thử nhìn bờ hồ phía dưới tháp chuông nhé.", None),
 ], fb="Gần đàn cừu còn có một đôi tình nhân ngồi bên nhau.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Phong cảnh sau người khoác áo đỏ đi xuống, có nhà thờ; phong cảnh sau người mặc áo đi lên, có lâu đài. Bạn thấy hai phong cảnh ấy hợp với hai người thế nào?", [
   ("Mỗi người một thế giới", "Bạn thấy mỗi người có một thế giới riêng phía sau.", None),
   ("Nhà thờ hợp với thiêng liêng", "Bạn thấy nhà thờ hợp với người khoác áo đỏ.", None),
   ("Mình chưa thấy liên hệ", "Chưa thấy cũng không sao, bạn thử nhìn hai bên một lần nữa nhé.", None),
 ], fb="Hai phong cảnh có thể là phần tiếp nối của hai người.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi về hai phong cảnh", "C8")),
 "Q2D.4_A": Q("Nếu được bước vào một trong hai phong cảnh, bạn chọn bên nào?", [
   ("Lâu đài trên đồi", "Bạn chọn đi lên lâu đài.", None),
   ("Làng bên hồ", "Bạn chọn đi xuống làng bên hồ.", None),
   ("Ở lại bên bể nước", "Bạn chọn ở lại giữa hai người.", None),
   ("Mình chưa chọn được", "Chưa chọn được cũng không sao, cả hai đều mời gọi theo cách riêng.", None),
 ], fb="Chọn một nơi để bước vào là cách thấy mình bị kéo về phía nào.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Bên trái, con đường đi lên một lâu đài có tháp canh cao; dưới chân đồi có hai con thỏ. Bạn thấy phong cảnh ấy thế nào?", [
   ("Kín đáo", "Bạn thấy phong cảnh kín đáo, có tường bao.", None),
   ("Vất vả", "Bạn thấy đường lên dốc vất vả.", None),
   ("Dễ thương", "Bạn thấy hai con thỏ làm phong cảnh dễ thương.", None),
   ("Mình không nhìn thấy thỏ", "Không sao, hai con thỏ rất nhỏ; bạn thử nhìn dưới chân đồi, gần mép trái nhé.", None),
 ], fb="Thời Phục Hưng, thỏ thường tượng trưng cho sự sinh sôi.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về hai con thỏ", "C8")),
 "Q2D.3_B": Q("Hai con thỏ có thể là lời chúc sinh sôi cho một đám cưới. Biết vậy, bạn thấy chúng thế nào?", [
   ("Như lời chúc", "Bạn thấy chúng như lời chúc cho đôi vợ chồng.", None),
   ("Hơi bất ngờ", "Bạn bất ngờ vì con vật nhỏ lại mang ý nghĩa lớn.", None),
   ("Vẫn chỉ là thỏ", "Bạn thấy chúng vẫn chỉ là hai con thỏ.", None),
 ], fb="Những chi tiết nhỏ trong phong cảnh thường mang thông điệp.", d=b("BRANCH_3C")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy hai bên tranh so với nhau thế nào?", [
   ("Gần như đối xứng", "Bạn thấy hai người như hai đĩa cân.", None),
   ("Giống mà khác", "Bạn thấy hai bên giống nhau về vị trí nhưng khác về mọi thứ khác.", None),
   ("Lệch về một bên", "Bạn thấy một bên nặng hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử kẻ một đường dọc qua cậu bé ở giữa nhé.", None),
 ], fb="Bức tranh dựng trên hai nửa đặt cạnh nhau.", d=q("Q2E.2")),
 "Q2E.2": Q("Bức tranh dài gấp rưỡi chiều cao, như một bức phù điêu. Bạn thấy khung dài ấy giúp gì?", [
   ("Đặt hai người xa nhau", "Bạn thấy khung dài đặt hai người ở hai đầu.", None),
   ("Mở rộng phong cảnh", "Bạn thấy có chỗ cho hai phong cảnh.", None),
   ("Như một bệ đá", "Bạn thấy bức tranh như một bệ đá chạm.", None),
 ], fb="Khung dài và bể đá làm bức tranh như một bức phù điêu cổ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về phong cách của bức tranh", "C9")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che nửa phải, chỉ nhìn người mặc áo và lâu đài. Bạn thấy bức tranh giống gì?", [
   ("Một bức chân dung", "Bạn thấy giống một bức chân dung cô dâu.", None),
   ("Một cảnh chờ đợi", "Bạn thấy nàng như đang chờ ai.", None),
   ("Thiếu một nửa câu chuyện", "Bạn thấy thiếu đi một nửa.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Tách một nửa tranh ra giúp thấy hai nửa cần nhau thế nào.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Thân hình người bên phải", "Bạn thấy làn da người khoác áo đỏ sáng nhất.", q("Q2E.3_A")),
   ("Áo lụa bên trái", "Bạn thấy lớp lụa trắng bạc bắt sáng.", q("Q2E.3_A")),
   ("Bầu trời bên phải", "Bạn thấy bầu trời bên phải sáng hơn bên trái.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng làm nổi hai người trên nền cây tối.", _light_entry=True),
 "Q2E.3_A": Q("Hai người phụ nữ sáng lên trên nền lùm cây tối phía sau. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Như trên sân khấu", "Bạn thấy hai người như đứng trên sân khấu.", None),
   ("Trang trọng", "Bạn thấy cảnh trang trọng.", None),
   ("Mềm mại", "Bạn thấy ánh sáng dịu, không gắt.", None),
 ], fb="Nền tối giúp hai thân hình sáng nổi bật.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Trắng bạc, đỏ son, xanh trời, xanh cây sẫm. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Hài hòa", "Bạn thấy màu sắc hài hòa.", None),
   ("Đỏ là điểm nhấn", "Bạn thấy màu đỏ là điểm nhấn.", None),
   ("Ấm và lạnh cân nhau", "Bạn thấy ấm và lạnh cân nhau.", None),
 ], fb="Phân tích màu cho thấy Titian dùng trắng chì, xanh azurite, vàng chì-thiếc, đỏ son và vàng đất.", d=q("Q2E.4"),
    **trig("Người dùng hỏi tranh dùng màu gì", "C10")),
 "Q2E.3_C": Q("Bầu trời bên phải sáng và rộng, bầu trời bên trái bị cây che nhiều hơn. Bạn thấy điều đó làm gì?", [
   ("Làm bên phải nhẹ hơn", "Bạn thấy bên phải nhẹ và thoáng hơn.", None),
   ("Làm bên trái kín đáo hơn", "Bạn thấy bên trái kín đáo hơn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so hai góc trên của tranh nhé.", None),
 ], fb="Ánh sáng hai bên cũng khác nhau như hai người.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to mặt trước bể đá trên màn hình rồi đó: hình chạm nổi một con ngựa, những người đang giằng co, vòi nước bằng đồng và tấm huy hiệu. Bạn nghĩ những hình chạm ấy kể gì?", [
   ("Một trận đánh", "Bạn thấy như một trận đánh.", None),
   ("Một câu chuyện cổ", "Bạn thấy như một chuyện thần thoại cổ.", None),
   ("Sự chế ngự", "Bạn thấy như cảnh chế ngự ngựa hoang.", None),
   ("Mình không nhìn thấy rõ", "Không sao, hình chạm khá mờ; bạn thử nhìn con ngựa trắng bên trái nhé.", None),
 ], fb="Đến nay các hình chạm vẫn chưa có cách đọc thống nhất.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi những hình chạm kể gì", "C7")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Hai người có gương mặt gần như giống nhau mà trang phục khác hẳn. Bạn thấy họ là hai người hay một người?",
   "Nếu hai người đổi chỗ cho nhau, bạn nghĩ bức tranh sẽ đổi ý nghĩa ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Sau người mặc áo là con đường lên lâu đài và hai con thỏ. Bạn thấy phong cảnh ấy nói gì về nàng?",
   "Nếu sau lưng nàng là ngôi làng có nhà thờ, bạn nghĩ cảm giác về nàng có đổi không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Cậu bé có cánh đứng gần người khoác áo đỏ hơn. Bạn thấy cậu thuộc về ai?",
   "Nếu cậu bé ngồi giữa hai người và nhìn lên, bạn nghĩ bức tranh sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Cậu bé ở đúng trục giữa của bố cục. Bạn thấy cậu giữ thăng bằng cho hai bên thế nào?",
   "Nếu bỏ cậu bé đi, bạn nghĩ hai người còn có gì nối với nhau?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Hai phong cảnh, một lên dốc, một xuống dốc, đặt hai bên một trục giữa. Bạn thấy chúng làm bố cục cân bằng thế nào?",
   "Nếu cả hai bên cùng là một phong cảnh, bạn nghĩ bức tranh còn gợi hai thế giới không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Tấm áo choàng đỏ là mảng màu ấm lớn nhất trong tranh. Bạn thấy nó giữ thăng bằng màu với bên trái thế nào?",
   "Nếu áo choàng màu xanh, bạn nghĩ người bên phải còn nổi bật như vậy không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Thanh bình", "Bạn thấy sự thanh bình của một buổi chiều.", q("Q3A.2_A")),
   ("Bí ẩn", "Bạn thấy một câu đố chưa có lời giải.", q("Q3A.2_B")),
   ("Trang trọng", "Bạn thấy sự trang trọng của một đám cưới.", q("Q3A.2_C")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng giữa hai người.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: yên, lạ, đẹp, khó hiểu.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự thanh bình hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở hai gương mặt", "Bạn thấy nó ở hai gương mặt điềm tĩnh.", None),
   ("Ở phong cảnh", "Bạn thấy nó ở phong cảnh xa.", None),
   ("Ở ánh chiều", "Bạn thấy nó ở ánh sáng dịu.", None),
 ], fb="Sự thanh bình được kể bằng cả người lẫn cảnh.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự bí ẩn ấy làm bạn cảm thấy thế nào?", [
   ("Tò mò", "Bạn thấy tò mò muốn giải câu đố.", None),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu vì không hiểu hết.", None),
   ("Thích thú", "Bạn thích vì mỗi lần nhìn lại thấy khác.", None),
 ], fb="Bức tranh này chưa từng có một lời giải được mọi người đồng ý.", d=q("Q3A.3_B"),
    **trig("Người dùng hỏi vì sao tranh có tên này", "C2")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bí ẩn rõ hơn. Đó là chi tiết nào?", [
   ("Chiếc bát kín", "Bạn chọn chiếc bát không thấy bên trong.", q("Q3A.4")),
   ("Hình chạm trên bể", "Bạn chọn những hình chạm khó đọc.", q("Q3A.4")),
   ("Hai gương mặt giống nhau", "Bạn chọn hai gương mặt giống nhau; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự trang trọng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở bộ áo cưới", "Bạn thấy nó ở bộ áo lụa của người bên trái.", None),
   ("Ở bể đá chạm", "Bạn thấy nó ở bể đá cổ.", None),
   ("Ở chiếc bình bốc khói", "Bạn thấy nó ở cử chỉ dâng lễ.", None),
 ], fb="Bức tranh có lẽ được vẽ để mừng một đám cưới.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự dịu dàng đến từ đâu, theo bạn?", [
   ("Từ ánh nhìn nghiêng", "Bạn thấy nó từ ánh nhìn của người khoác áo đỏ.", None),
   ("Từ cậu bé", "Bạn thấy nó từ cậu bé nghịch nước.", None),
   ("Từ màu sắc", "Bạn thấy nó từ ánh sáng và màu mềm.", None),
 ], fb="Sự dịu dàng nằm trong cả cử chỉ lẫn màu sắc.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ kín đáo sang cởi mở", "Bạn thấy từ người mặc kín sang người cởi mở.", None),
   ("Từ đi lên sang đi xuống", "Bạn thấy phong cảnh đổi chiều.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Đọc tranh từ trái sang phải là một cách đọc câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại cậu bé", "Bạn muốn nhìn lại cậu bé, mình cùng quay về giữa tranh nhé.", b("BRANCH_2C")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đang đứng trước bể nước.", b("BRANCH_3B")),
   ("Hai người, một gương mặt", "Bạn chọn nghĩ về hai người giống nhau.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể mừng một đám cưới, cũng có thể giảng một ý triết học. Theo bạn, bức tranh này làm gì?", [
   ("Mừng một đám cưới", "Bạn thấy bức tranh là quà mừng cưới.", None),
   ("Nói về hai dạng tình yêu", "Bạn thấy bức tranh nói về tình yêu.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở với cả các nhà nghiên cứu.", None),
 ], fb="Nhiều cách hiểu gần đây coi bức tranh là món quà mừng cưới.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh vẽ cho ai", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy hai người giống nhau.", None),
   ("Có lẽ khác", "Bạn nghĩ người biết triết học sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý áo, người để ý cậu bé, người để ý con thỏ.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trước bể nước, giữa hai người phụ nữ; một người nhìn bạn, một người nhìn đi chỗ khác. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như khách dự đám cưới", "Bạn thấy mình như khách mời của đám cưới.", q("Q3B.2_A")),
   ("Như người được hỏi ý kiến", "Bạn thấy mình như được mời chọn giữa hai người.", q("Q3B.2_B")),
   ("Như người xem phù điêu", "Bạn thấy mình như đang đứng trước một bức phù điêu cổ.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là khách dự đám cưới, bạn muốn chúc đôi vợ chồng điều gì?", [
   ("Hạnh phúc", "Bạn chúc hạnh phúc.", None),
   ("Đông con", "Bạn chúc đông con, như đôi thỏ nhỏ.", None),
   ("Hòa hợp", "Bạn chúc hòa hợp, như hai nửa bức tranh.", None),
 ], fb="Bức tranh có thể chính là một lời chúc cưới.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu phải chọn đứng gần một trong hai người, bạn chọn ai?", [
   ("Người mặc áo", "Bạn chọn đứng gần người mặc áo.", None),
   ("Người khoác áo đỏ", "Bạn chọn đứng gần người khoác áo đỏ.", None),
   ("Đứng giữa", "Bạn chọn đứng giữa, bên cậu bé.", None),
 ], fb="Lựa chọn của bạn cho thấy bức tranh kéo bạn về phía nào.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bức tranh dài, bể đá chạm chạy ngang như một bức phù điêu. Bạn thấy cách bày như vậy thế nào?", [
   ("Như sân khấu", "Bạn thấy như một sân khấu dài.", None),
   ("Như tượng cổ", "Bạn thấy hai người như tượng trên bệ.", None),
   ("Trang trọng", "Bạn thấy trang trọng như trong đền.", None),
 ], fb="Titian từng vẽ một phù điêu cổ tương tự trong một bức tranh khác.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về phong cách", "C9")),
 "Q3B.2_D": Q("Mình thử tưởng tượng cậu bé có cánh quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Chọn đi", "Bạn nghe cậu nói \"chọn đi\".", None),
   ("Giúp mình tìm cái này", "Bạn nghe cậu nhờ tìm gì đó dưới nước.", None),
   ("Mình không đoán được", "Một cậu bé mải chơi thì khó đoán lời, có lẽ cậu để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh treo trong phòng ngủ của đôi vợ chồng mới cưới. Bạn thấy nó sẽ nói gì với họ mỗi ngày?", [
   ("Hãy yêu nhau", "Bạn nghe bức tranh nhắc họ yêu nhau.", None),
   ("Tình yêu có hai mặt", "Bạn nghe bức tranh nói tình yêu có hai mặt.", None),
   ("Hãy nhìn kỹ", "Bạn nghe bức tranh mời nhìn kỹ hơn.", None),
 ], fb="Tưởng tượng nơi treo tranh giúp thấy bức tranh được làm cho ai.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Hai người phụ nữ có lẽ được vẽ theo cùng một người mẫu. Bạn nghĩ vì sao họa sĩ lại vẽ hai người giống nhau đến vậy?", [
   ("Vì họ là một người", "Bạn nghĩ đó là hai mặt của cùng một người.", q("Q3C.2_A")),
   ("Vì họ là hai chị em", "Bạn nghĩ họ là hai chị em song sinh.", q("Q3C.2_B")),
   ("Vì cùng một người mẫu", "Bạn nghĩ họa sĩ chỉ có một người mẫu.", q("Q3C.2_C")),
 ], fb="Hai gương mặt giống nhau là chìa khóa của nhiều cách giải thích.",
    **trig("Người dùng hỏi hai người phụ nữ là ai", "C3")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn thấy trong mình có hai mặt, như vừa muốn vui chơi vừa muốn nghiêm túc. Hai mặt ấy có giống hai người trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra ai cũng có hai mặt như vậy.", None),
   ("Không, mình chỉ có một mặt", "Bạn thấy mình nhất quán hơn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Có giả thuyết rằng đó là 'hai Vệ Nữ song sinh': một Vệ Nữ trần gian, một Vệ Nữ thiên giới. Bạn thấy ai là Vệ Nữ thiên giới?", [
   ("Người mặc áo", "Bạn chọn người mặc áo lộng lẫy.", None),
   ("Người khoác áo đỏ", "Bạn chọn người khỏa thân giơ bình lên trời.", None),
   ("Mình không chắc", "Không chắc cũng không sao, câu hỏi này đã khiến nhiều thế hệ tranh luận.", None),
 ], fb="Nhiều nhà nghiên cứu cho rằng người khỏa thân là Vệ Nữ thiên giới, trái với ấn tượng đầu.", d=q("Q3C.3"),
    **trig("Người dùng hỏi người nào là tình yêu thiêng liêng", "C4")),
 "Q3C.2_C": Q("Cái tên của bức tranh được đặt gần hai thế kỷ sau khi vẽ. Nếu được đặt lại tên, bạn chọn tên nào?", [
   ("Hai người bên bể nước", "Bạn chọn một cái tên mô tả đơn giản.", None),
   ("Cô dâu và Vệ Nữ", "Bạn chọn tên theo giả thuyết đám cưới.", None),
   ("Hai mặt của tình yêu", "Bạn chọn tên theo ý nghĩa.", None),
 ], fb="Cái tên ta biết hôm nay có thể không đúng ý ban đầu.", d=q("Q3C.6"),
    **trig("Người dùng hỏi ai đặt tên tranh", "C2")),
 "Q3C.3": Q("Bạn thử nhìn lại hai người như hai mặt của tình yêu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc hai người như hai mặt của một điều. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó bí ẩn hơn", "Bạn thấy bức tranh càng bí ẩn hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại chiếc bình bốc khói", "Bạn muốn nhìn lại, mình cùng quay về người bên phải và chiếc bình bốc khói nhé.", b("BRANCH_2B")),
 ], fb="Một câu hỏi mở thường làm bức tranh sống lâu hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C10"]}),
   ("Cái tên từ đâu ra?", "", q("Q3D.2_B"), {"context": ["C2"]}),
   ("Hai người là ai?", "", q("Q3D.2_C"), {"context": ["C3", "C4"]}),
   ("Áo cưới và lá sim?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Cậu bé và bể nước?", "", q("Q3D.2_E"), {"context": ["C6", "C7"]}),
   ("Phong cảnh và con thỏ?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Phong cách của Titian?", "", q("Q3D.2_G"), {"context": ["C9"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh có lẽ mừng đám cưới của Niccolò Aurelio, rồi gần một thế kỷ sau được Hồng y Borghese mua. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó như quà cưới", "Bạn thấy bức tranh như một món quà cưới.", S4),
   ("Có, tò mò về cô dâu", "Bạn tò mò về Laura Bagarotto.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bức tranh vẽ cho ai giúp mình đoán ý người vẽ."),
 "Q3D.2_B": Q("Cái tên chỉ xuất hiện lần đầu trong một bản kiểm kê năm 1693. Bạn có muốn nhìn lại hai người với con mắt mới không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng nghĩ về hai người giống nhau nhé.", b("BRANCH_3C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một cái tên có thể dẫn cả người xem đi theo một hướng."),
 "Q3D.2_C": Q("Cách hiểu phổ biến nhất: hai người là hai Vệ Nữ, trần gian và thiên giới; người khỏa thân mới là tình yêu thiêng liêng. Bạn có thấy bất ngờ không?", [
   ("Có", "Bạn bất ngờ vì nghĩ ngược lại.", S4),
   ("Không", "Bạn đã đoán như vậy từ trước.", S4),
   ("Mình muốn nhìn lại chiếc bình bốc khói", "Bạn muốn nhìn lại, mình cùng quay về người bên phải và chiếc bình bốc khói nhé.", b("BRANCH_2B")),
 ], fb="Ấn tượng đầu và cách hiểu sau khi tìm hiểu có thể ngược nhau."),
 "Q3D.2_D": Q("Bộ áo nay được nhận là áo cô dâu, lá sim là cây của Vệ Nữ và cũng là hoa cô dâu. Bạn có muốn nhìn lại người mặc áo không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về người bên trái nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một cành lá nhỏ có thể mang cả một ý nghĩa."),
 "Q3D.2_E": Q("Bể nước là quan tài cổ hoặc làm giả kiểu quan tài; hình chạm có thể là cảnh chế ngự dục vọng. Bạn thấy chi tiết nào thú vị hơn?", [
   ("Cậu bé thần tình yêu", "Bạn thấy cậu bé thú vị hơn.", None),
   ("Những hình chạm", "Bạn thấy hình chạm bí ẩn thú vị hơn.", None),
   ("Cả hai", "Bạn thấy cả hai làm bức tranh sâu hơn.", None),
 ], fb="Những chi tiết nhỏ cũng có câu chuyện riêng.", d=S4),
 "Q3D.2_F": Q("Hai con thỏ có thể tượng trưng cho sự sinh sôi; bên phải có đôi tình nhân bên đàn cừu. Bạn có muốn nhìn lại phong cảnh không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về phong cảnh nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Phong cảnh xa chứa những lời nhắn nhỏ."),
 "Q3D.2_G": Q("Bức tranh có dấu ấn Giorgione nhưng cho thấy phong cách riêng đã chín của Titian. Theo bạn, điều gì đáng nhớ nhất ở bức tranh?", [
   ("Màu sắc và ánh lụa", "Bạn thấy màu sắc và ánh lụa.", S4),
   ("Sự cân bằng", "Bạn thấy sự cân bằng hai bên.", S4),
   ("Sự bí ẩn", "Bạn thấy câu đố chưa có lời giải.", S4),
 ], fb="Bức tranh kết hợp vẻ đẹp, sự cân bằng và một câu hỏi mở."),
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
   ("Qua mắt cô dâu", "Bạn nhìn từ cô dâu: bức tranh mừng ngày cưới của mình.", None),
   ("Qua mắt cậu bé", "Bạn nhìn từ cậu bé: hai người lớn im lặng, còn mặt nước thì thú vị.", None),
   ("Qua mắt người đặt vẽ", "Bạn nhìn từ Niccolò Aurelio: huy hiệu của mình nằm giữa tranh.", None),
   ("Qua mắt một nhà nghiên cứu", "Bạn nhìn từ một nhà nghiên cứu: một câu đố chưa ai giải xong.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước hai người phụ nữ ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn người mặc áo lụa trắng bạc, tay đeo găng đặt trên chiếc bát kín.",
  "Bạn đã để ý người khoác áo đỏ giơ cao chiếc bình bốc khói, nghiêng đầu nhìn sang.",
  "Bạn nhớ cậu bé có cánh khuấy tay xuống bể nước, và tấm huy hiệu trên vòi nước.",
  "Bạn đã nhìn hai phong cảnh: lâu đài với đôi thỏ, làng quê có tháp chuông bên hồ.",
  "Bạn nhớ hai gương mặt giống nhau, câu đố mà đến nay vẫn chưa ai giải trọn.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
