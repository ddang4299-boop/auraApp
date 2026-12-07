"""Kịch bản Socratic: Ba Vua đến thờ lạy (Gentile da Fabriano). Chạy: python content/paintings/adoration-of-the-magi/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Adoration of the Magi (Gentile da Fabriano)"
BRIEF = {
 "title_vi": "Ba Vua đến thờ lạy", "artist_vi": "Gentile da Fabriano", "painting_type": "figure",
 "figure_terms": "Đức Mẹ, Hài Nhi, ba vị vua và đoàn tùy tùng",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đức Mẹ và Hài Nhi", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "hài nhi", "thánh giuse", "áo choàng xanh", "hào quang", "con bò"]},
  {"id": "BRANCH_2B", "title": "Ba vị vua", "short": "Ba vua",
   "keywords": ["ba vua", "nhà thông thái", "vương miện", "quỳ gối", "áo gấm", "vua trẻ"]},
  {"id": "BRANCH_2C", "title": "Đoàn tùy tùng và muông thú", "short": "Đoàn tùy tùng",
   "keywords": ["đoàn tùy tùng", "con ngựa", "chó săn", "con báo", "chim ưng", "con khỉ"]},
  {"id": "BRANCH_2D", "title": "Hành trình trên ba vòm", "short": "Hành trình",
   "keywords": ["hành trình", "vòm cung", "thành phố", "sườn đồi", "đoàn người nhỏ", "jerusalem"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự lộng lẫy, trang nghiêm và lòng thành kính"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng cuối đoàn rước, trước nhà nguyện của gia đình Strozzi"},
                 "BRANCH_3C": {"title": "Giàu sang và lòng thành", "focus": "của cải lộng lẫy được dâng lên một em bé"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, cho ai, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "strozzi", "santa trinita", "uffizi"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, cho ai, bức tranh ở đâu",
   "content": "Năm 1420, ngay khi Gentile da Fabriano đến Florence, chủ ngân hàng Palla Strozzi, một trong những người giàu nhất thành phố, đặt ông vẽ bức tranh cho nhà nguyện mới ở nhà thờ Santa Trinita. Tranh ghi năm hoàn thành là tháng 5 năm 1423. Đây được coi là tác phẩm hay nhất của Gentile và là đỉnh cao của phong cách Gothic Quốc tế. Tranh nay ở Phòng trưng bày Uffizi."},
  {"code": "C2", "topic": "Giá của bức tranh", "source": W, "keywords": ["300 florin", "giá", "bao nhiêu tiền", "giàu có", "lòng mộ đạo"],
   "trigger_condition": "Hỏi bức tranh giá bao nhiêu, vì sao lộng lẫy",
   "content": "Strozzi trả tổng cộng 300 florin, gấp sáu lần lương một năm của một thợ lành nghề. Đề tài Ba Vua rất hợp để phô bày sự xa hoa: giới thương nhân có thể noi gương các vị vua trong Kinh Thánh dâng của cải cho Hài Nhi. Bức tranh càng đắt, việc người giàu dâng của cải cho nhà thờ càng được mọi người nhìn thấy."},
  {"code": "C3", "topic": "Hành trình trong ba vòm", "source": W, "keywords": ["hành trình", "ba vòm", "jerusalem", "bêlem", "chiều kim đồng hồ"],
   "trigger_condition": "Hỏi những cảnh nhỏ phía trên là gì",
   "content": "Gentile tận dụng ba vòm của khung để kể hành trình dài của Ba Vua qua ba cảnh. Bên trái, họ quay lưng lại người xem, bắt đầu lên đường. Ở giữa, họ sắp vào thành Jerusalem. Ở dải hẹp bên phải, họ đang vào Bêlem. Đoàn rước đi theo chiều kim đồng hồ, rồi đổ xuống thành đám đông lộng lẫy ở phần dưới."},
  {"code": "C4", "topic": "Ba vị vua và vàng thật", "source": W, "keywords": ["tháo vương miện", "vàng lá", "đá quý", "pastiglia", "quả lựu"],
   "trigger_condition": "Hỏi về ba vị vua, vàng và đá quý trong tranh",
   "content": "Ba vị vua ở giữa bố cục, tháo vương miện vàng để tỏ lòng tôn kính. Các nhân vật chính được dát vàng lá, bạc và đá quý thật, dùng kỹ thuật pastiglia (đắp nổi) để vương miện, vải vóc và cựa ngựa có độ nổi thật. Áo choàng của Đức Mẹ vẽ bằng màu ultramarine đắt tiền. Áo vua Caspar có hoa văn quả lựu vàng, biểu tượng cái chết và sự phục sinh của Chúa."},
  {"code": "C5", "topic": "Gia đình Strozzi trong tranh", "source": W, "certainty": "contested", "keywords": ["palla strozzi", "người cầm chim ưng", "mũ đỏ", "onofrio", "strozzieri"],
   "trigger_condition": "Hỏi người đặt vẽ có trong tranh không",
   "content": "Theo nhà sử học Robert Baldwin, Palla Strozzi là người đội mũ đỏ ở phía trước, còn cha ông là Onofrio là người cầm chim ưng sau vị vua trẻ nhất. Ý kiến khác cho rằng người cầm chim ưng chính là Palla, bên cạnh là con trai cả Lorenzo. Chim ưng còn là một cách chơi chữ: 'người nuôi chim ưng' trong phương ngữ Tuscany là 'Strozzieri'."},
  {"code": "C6", "topic": "Cựa vàng", "source": W, "keywords": ["cựa vàng", "người hầu", "hiệp sĩ", "giáo hoàng", "dòng cựa vàng"],
   "trigger_condition": "Hỏi người hầu dưới chân vua trẻ làm gì",
   "content": "Một người hầu đang đeo cựa vàng cho vị vua trẻ, có lẽ ám chỉ việc Palla Strozzi là thành viên hàng đầu của Dòng Hiệp sĩ Cựa Vàng, một danh hiệu Giáo hoàng ban cho những người có công truyền bá đức tin Công giáo."},
  {"code": "C7", "topic": "Muông thú phương xa", "source": W, "keywords": ["con báo", "lạc đà", "khỉ", "sư tử", "chó alaunt", "chim ưng"],
   "trigger_condition": "Hỏi vì sao có báo, khỉ, con vật lạ",
   "content": "Gentile vẽ nhiều con vật phương xa như báo, lạc đà một bướu, khỉ và sư tử, để gợi đoàn khách đến từ những miền đất xa và tạo bối cảnh Trung Đông. Chúng còn là dấu hiệu giàu sang: lạc đà được làm quà, khỉ được sưu tầm, báo và sư tử được huấn luyện để săn. Ở góc dưới bên phải, một con chó săn alaunt trắng đeo rọ mõm nhìn con ngựa; giống chó dữ này nay đã tuyệt chủng."},
  {"code": "C8", "topic": "Chữ giả Ả Rập trên hào quang", "source": W, "keywords": ["hào quang", "chữ ả rập", "giả ả rập", "mamluk", "đất thánh"],
   "trigger_condition": "Hỏi chữ trên vầng hào quang là gì",
   "content": "Gentile đặt những dòng chữ vàng giống chữ Ả Rập, nhưng không đọc được, trên vầng hào quang của Đức Mẹ và Thánh Giuse, tạo liên hệ với Đất Thánh. Chữ được ngăn bởi những bông hoa hồng như trên đĩa gốm Mamluk. Thương mại với phương Đông mang gốm, đồ kim loại và vải vóc về Florence, và chữ Ả Rập được ưa chuộng vì vẻ sang trọng, lạ mắt."},
  {"code": "C9", "topic": "Cách vẽ như thật", "source": W, "keywords": ["như thật", "nét mặt", "chiều sâu", "phối cảnh rút ngắn", "nét cọ mềm"],
   "trigger_condition": "Hỏi về cách vẽ, điều gì mới mẻ",
   "content": "Gentile vẽ theo lối gần với tự nhiên, điều khá mới thời ấy: các gương mặt có nét biểu cảm khác nhau, nét cọ nhẹ làm lông thú, lá cây, vải và bóng đổ mềm hơn các họa sĩ cùng thời. Ông tạo chiều sâu bằng cách xếp người lớn đè lên người nhỏ, và dùng phối cảnh rút ngắn cho những con ngựa bên phải."},
  {"code": "C10", "topic": "Khung và bệ tranh", "source": W, "keywords": ["khung vàng", "bệ tranh", "ghiberti", "orsanmichele", "louvre"],
   "trigger_condition": "Hỏi về khung tranh và những cảnh nhỏ bên dưới",
   "content": "Khung tranh gần như chắc chắn do Gentile thiết kế, theo phong cách Gothic Quốc tế, mượn nhiều chi tiết từ mặt tiền nhà thờ Orsanmichele của Ghiberti. Trên đỉnh có ba hình tròn: Chúa ban phép lành ở giữa, thiên thần Gabriel và Đức Mẹ Truyền tin hai bên. Bệ tranh bên dưới có ba cảnh: Giáng sinh, Trốn sang Ai Cập và Dâng Chúa vào Đền thờ (cảnh cuối là bản sao, bản gốc ở Louvre). Đây là bức tranh bàn thờ đầu tiên được biết có khung và tấm tranh làm thành hai phần riêng."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Ba vị vua là ai?",
                     "Ai đặt vẽ bức tranh?", "Vì sao có báo và khỉ?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: khung vàng chạm trổ, Đức Mẹ bên trái, ba vị vua ở giữa, đoàn người và ngựa bên phải, những cảnh nhỏ trên ba vòm. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Lộng lẫy", "Bạn cảm được sự lộng lẫy, vàng lấp lánh khắp nơi.", q("Q1.1_A")),
   ("Đông đúc", "Bạn thấy bức tranh đông người, chật kín.", q("Q1.1_B")),
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm của một nghi lễ.", q("Q1.1_C")),
   ("Rực rỡ", "Bạn thấy màu sắc rực rỡ: vàng, đỏ, xanh.", q("Q1.1_D")),
   ("Như truyện cổ tích", "Bạn thấy như một câu chuyện cổ tích.", q("Q1.1_E")),
   ("Ấm áp", "Bạn thấy sự ấm áp quanh em bé.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự lộng lẫy ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Áo gấm vàng", "Bạn thấy nó ở áo gấm vàng của vị vua trẻ.", b("BRANCH_2B")),
   ("Yên cương vàng", "Bạn thấy nó ở yên cương vàng của những con ngựa.", b("BRANCH_2C")),
   ("Hào quang vàng", "Bạn thấy nó ở vầng hào quang của Đức Mẹ.", b("BRANCH_2A")),
   ("Khung vàng chạm trổ", "Bạn thấy nó ở cái khung vàng chạm trổ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sự lộng lẫy ấy được làm nên từ gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự đông đúc ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Đám đông đội khăn xếp", "Bạn thấy nó ở đám đông bên phải.", b("BRANCH_2C")),
   ("Đoàn người trên núi", "Bạn thấy nó cả ở những cảnh nhỏ phía trên.", b("BRANCH_2D")),
   ("Ba vua quỳ", "Bạn thấy nó ở chỗ ba vua chen sát Đức Mẹ.", b("BRANCH_2B")),
   ("Người lớn đè người nhỏ", "Bạn thấy người xếp chồng lên nhau tạo chiều sâu.", b("BRANCH_2E")),
 ], fb="Mình cùng gỡ từng lớp của đám đông ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự trang nghiêm ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ba vua quỳ", "Bạn thấy nó ở các vị vua quỳ xuống.", b("BRANCH_2B")),
   ("Tay đặt lên đầu", "Bạn thấy nó ở bàn tay Hài Nhi đặt lên đầu vị vua già.", b("BRANCH_2A")),
   ("Tháo vương miện", "Bạn thấy nó ở cử chỉ tháo vương miện.", b("BRANCH_2B")),
   ("Khung vàng chạm trổ", "Bạn thấy nó ở cái khung như cửa nhà thờ.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần nghi lễ ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Màu sắc rực rỡ ấy nằm ở đâu rõ nhất với bạn?", [
   ("Áo choàng xanh", "Bạn thấy màu xanh áo Đức Mẹ.", b("BRANCH_2A")),
   ("Tất đỏ", "Bạn thấy đôi tất đỏ của vị vua trẻ.", b("BRANCH_2B")),
   ("Ngựa trắng", "Bạn thấy con ngựa trắng sáng giữa đám đông.", b("BRANCH_2C")),
   ("Vàng phủ khắp", "Bạn thấy vàng phủ khắp tranh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem những màu ấy được dùng ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác cổ tích ấy đến từ đâu, theo bạn?", [
   ("Thành phố trên đồi", "Bạn thấy nó ở những thành phố nhỏ trên đồi.", b("BRANCH_2D")),
   ("Con báo", "Bạn thấy nó ở những con vật lạ.", b("BRANCH_2C")),
   ("Vương miện", "Bạn thấy nó ở những vương miện của các vua.", b("BRANCH_2B")),
   ("Đoàn người trên núi", "Bạn thấy nó ở đoàn người đi xa.", b("BRANCH_2D")),
 ], fb="Mình cùng lần theo câu chuyện cổ tích ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự ấm áp ấy hiện ra ở đâu, theo bạn?", [
   ("Tay đặt lên đầu", "Bạn thấy nó ở cử chỉ của Hài Nhi.", b("BRANCH_2A")),
   ("Con bò và con lừa", "Bạn thấy nó ở hai con vật hiền lành.", b("BRANCH_2A")),
   ("Ba vua quỳ", "Bạn thấy nó ở vị vua già cúi sát em bé.", b("BRANCH_2B")),
   ("Ánh vàng", "Bạn thấy nó ở ánh vàng ấm khắp tranh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nơi sự ấm áp ấy tỏa ra nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đức Mẹ", "Bạn chọn Đức Mẹ và Hài Nhi, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Ba vua", "Bạn chọn ba vị vua, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Đoàn tùy tùng", "Bạn chọn đoàn người và muông thú, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Hành trình", "Bạn chọn những cảnh nhỏ trên ba vòm, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cả khung vàng và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn Đức Mẹ và Hài Nhi bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tay đặt lên đầu", "Bạn để ý bàn tay Hài Nhi đặt lên đầu vị vua già.", q("Q2A.2_A")),
   ("Áo choàng xanh", "Bạn để ý áo choàng xanh đậm của Đức Mẹ.", q("Q2A.2_A")),
   ("Hào quang vàng", "Bạn để ý những vầng hào quang vàng.", q("Q2A.2_B")),
   ("Con bò và con lừa", "Bạn để ý con bò và con lừa phía sau.", q("Q2A.2_C")),
 ], fb="Đức Mẹ và Hài Nhi là điểm đến của cả đoàn rước."),
 "Q2A.2_A": Q("Mình đã phóng to Đức Mẹ rồi đó: Đức Mẹ áo choàng xanh bế Hài Nhi đang đặt tay lên đầu vị vua già; Thánh Giuse đứng sau, cạnh con bò. Cử chỉ của Hài Nhi cho bạn cảm giác gì?", [
   ("Ban phép lành", "Bạn thấy em như đang ban phép lành.", None),
   ("Hồn nhiên", "Bạn thấy em hồn nhiên chạm vào đầu ông.", None),
   ("Dịu dàng", "Bạn thấy cử chỉ dịu dàng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn bàn tay nhỏ ấy nhé.", None),
 ], fb="Một cử chỉ nhỏ ở giữa một đám rước lớn.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Cả đoàn người lộng lẫy đi một quãng đường dài chỉ để quỳ trước một em bé. Bạn thấy điều đó thế nào?", [
   ("Cảm động", "Bạn thấy cảm động.", None),
   ("Ngược đời", "Bạn thấy ngược đời: vua quỳ trước em bé.", None),
   ("Như một bài học", "Bạn thấy như bài học về sự khiêm nhường.", None),
 ], fb="Đề tài Ba Vua cho phép đặt sự giàu sang cạnh sự giản dị.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi vì sao chọn đề tài này", "C2")),
 "Q2A.4_A": Q("Nếu Đức Mẹ có thể nói một câu với các vị vua, bạn nghĩ đó sẽ là câu gì?", [
   ("Cảm ơn đã đến", "Bạn nghe bà cảm ơn họ.", None),
   ("Đứng dậy đi", "Bạn nghe bà mời họ đứng dậy.", None),
   ("Hãy nhìn con tôi", "Bạn nghe bà mời họ ngắm con.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Hào quang vàng của Đức Mẹ và Thánh Giuse có những đường nét như chữ viết. Bạn đoán đó là gì?", [
   ("Chữ viết", "Bạn đoán đó là chữ.", None),
   ("Hoa văn", "Bạn đoán đó chỉ là hoa văn.", None),
   ("Mình không nhìn thấy", "Không sao, nét chữ rất nhỏ; bạn thử nhìn kỹ mép vầng hào quang nhé.", None),
 ], fb="Đó là chữ giống chữ Ả Rập nhưng không đọc được.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi chữ trên vầng hào quang", "C8")),
 "Q2A.3_B": Q("Họa sĩ đặt chữ giả Ả Rập lên hào quang để gợi Đất Thánh xa xôi. Bạn thấy ý tưởng ấy thế nào?", [
   ("Thú vị", "Bạn thấy thú vị.", None),
   ("Lạ", "Bạn thấy lạ trong một bức tranh Florence.", None),
   ("Như dấu vết thương mại", "Bạn thấy như dấu vết của buôn bán với phương Đông.", None),
 ], fb="Thương mại với phương Đông mang vải, gốm có chữ Ả Rập về Florence.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Sau lưng Đức Mẹ là con bò và con lừa trong chuồng đơn sơ. Bạn thấy chúng làm gì giữa cảnh lộng lẫy?", [
   ("Nhắc nơi sinh giản dị", "Bạn thấy chúng nhắc em bé sinh ra trong chuồng.", None),
   ("Làm cảnh ấm áp", "Bạn thấy chúng làm cảnh ấm áp.", None),
   ("Tò mò nhìn", "Bạn thấy chúng cũng tò mò nhìn đoàn khách.", None),
 ], fb="Chuồng đơn sơ đặt cạnh đoàn vua chúa lộng lẫy.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Bên trái là chuồng đơn sơ, bên phải là đoàn người dát vàng. Bạn thấy hai bên đặt cạnh nhau thế nào?", [
   ("Đối lập", "Bạn thấy hai bên đối lập.", None),
   ("Gặp gỡ", "Bạn thấy hai thế giới gặp nhau.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn từ trái sang phải nhé.", None),
 ], fb="Sự giản dị và sự giàu sang gặp nhau ở giữa tranh.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ba vị vua ở giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Vua già cúi sát", "Bạn để ý vị vua già quỳ cúi sát Hài Nhi.", q("Q2B.2_A")),
   ("Tháo vương miện", "Bạn để ý vị vua thứ hai đang tháo vương miện.", q("Q2B.2_A")),
   ("Áo gấm vàng", "Bạn để ý áo gấm vàng của vị vua trẻ.", q("Q2B.2_B")),
   ("Tất đỏ", "Bạn để ý đôi tất đỏ và người hầu dưới chân vua trẻ.", q("Q2B.2_C")),
 ], fb="Ba vị vua đứng giữa bố cục, nối đoàn người với Đức Mẹ."),
 "Q2B.2_A": Q("Mình đã phóng to ba vị vua rồi đó: vị vua già quỳ cúi sát Hài Nhi, vị thứ hai quỳ tay tháo vương miện, vị trẻ đứng trong áo gấm vàng, tất đỏ. Bạn thấy ba người khác nhau thế nào?", [
   ("Ba tuổi đời", "Bạn thấy họ như già, trung niên và trẻ.", None),
   ("Ba mức cúi", "Bạn thấy người cúi sâu, người quỳ, người còn đứng.", None),
   ("Như ba bước", "Bạn thấy như ba bước của cùng một cử chỉ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so dáng ba người nhé.", None),
 ], fb="Ba vị vua tháo vương miện vàng để tỏ lòng tôn kính.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Các vị vua tháo vương miện trước một em bé. Bạn thấy cử chỉ ấy nói gì?", [
   ("Khiêm nhường", "Bạn thấy sự khiêm nhường.", None),
   ("Tôn kính", "Bạn thấy sự tôn kính.", None),
   ("Từ bỏ quyền lực", "Bạn thấy như họ đặt quyền lực xuống.", None),
 ], fb="Tháo vương miện là cử chỉ tỏ lòng tôn kính.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi ba vị vua là ai", "C4")),
 "Q2B.4_A": Q("Nếu vị vua trẻ nhất có thể nói một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Đến lượt tôi chưa", "Bạn nghe anh hỏi đến lượt mình chưa.", None),
   ("Thật xứng đáng", "Bạn nghe anh nói chuyến đi thật xứng đáng.", None),
   ("Tôi hơi run", "Bạn nghe anh thú nhận hồi hộp.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái nhìn của anh có lẽ đã nói đủ.", None),
 ], fb="Đặt lời cho nhân vật là cách đứng vào chỗ của họ.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Áo gấm của vị vua trẻ phủ đầy hoa văn vàng nổi lên khỏi mặt tranh. Bạn thấy chất liệu ấy thế nào?", [
   ("Như vàng thật", "Bạn thấy như vàng thật.", None),
   ("Nặng nề", "Bạn thấy áo nặng nề.", None),
   ("Lấp lánh", "Bạn thấy lấp lánh như trang sức.", None),
 ], fb="Đó đúng là vàng lá thật, đắp nổi bằng kỹ thuật pastiglia.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi về vàng và đá quý trong tranh", "C4")),
 "Q2B.3_B": Q("Vải vóc của các vua mô phỏng lụa, nhung, gấm nhập từ phương Đông. Bạn thấy chúng kể gì về thành phố Florence thời ấy?", [
   ("Florence giàu có", "Bạn thấy Florence rất giàu.", None),
   ("Buôn bán xa", "Bạn thấy Florence buôn bán với nơi rất xa.", None),
   ("Mình không chắc", "Không chắc cũng không sao, vải vóc trong tranh là manh mối hay.", None),
 ], fb="Các gia đình giàu Florence nhập vải quý từ phương Đông.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Dưới chân vị vua trẻ, một người hầu áo xanh cúi xuống làm gì đó với đôi tất đỏ. Bạn đoán anh đang làm gì?", [
   ("Đeo cựa", "Bạn đoán anh đang đeo cựa cho vua.", None),
   ("Cởi giày", "Bạn đoán anh đang cởi giày.", None),
   ("Nhặt đồ", "Bạn đoán anh đang nhặt gì đó.", None),
 ], fb="Người hầu đang đeo cựa vàng cho vị vua trẻ.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Cựa vàng có thể ám chỉ người đặt vẽ là hiệp sĩ Dòng Cựa Vàng. Bạn thấy cách gài danh hiệu ấy vào tranh thế nào?", [
   ("Khéo léo", "Bạn thấy rất khéo léo.", None),
   ("Hơi khoe", "Bạn thấy hơi khoe khoang.", None),
   ("Như mật mã", "Bạn thấy như một mật mã cho người biết.", None),
 ], fb="Người xem thời ấy dễ dàng giải được những biểu tượng như vậy.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về cựa vàng", "C6")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn đoàn tùy tùng bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ngựa trắng", "Bạn để ý con ngựa trắng đeo yên cương vàng.", q("Q2C.2_A")),
   ("Chó săn trắng", "Bạn để ý chú chó săn trắng nằm dưới đất.", q("Q2C.2_A")),
   ("Con báo", "Bạn để ý những con báo, con khỉ.", q("Q2C.2_B")),
   ("Chim ưng", "Bạn để ý người cầm chim ưng.", q("Q2C.2_C")),
 ], fb="Đoàn tùy tùng là một cuộc diễu hành của người và thú."),
 "Q2C.2_A": Q("Mình đã phóng to đoàn tùy tùng rồi đó: ngựa trắng đeo yên cương vàng, ngựa nâu, một chú chó săn trắng nằm dưới đất ngước nhìn ngựa; phía sau là đám đông đội mũ, khăn xếp. Bạn thấy cảnh ấy thế nào?", [
   ("Sống động", "Bạn thấy rất sống động.", None),
   ("Chật chội", "Bạn thấy chật chội.", None),
   ("Như đời thật", "Bạn thấy như một đám rước thật.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn con chó đang nhìn gì nhé.", None),
 ], fb="Con chó săn trắng đeo rọ mõm là giống alaunt, nay đã tuyệt chủng.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Những con ngựa bên phải được vẽ quay mông lại, thu ngắn theo chiều sâu. Bạn thấy cách vẽ ấy thế nào?", [
   ("Có chiều sâu", "Bạn thấy tạo cảm giác chiều sâu.", None),
   ("Lạ mắt", "Bạn thấy lạ mắt.", None),
   ("Như thật", "Bạn thấy ngựa như thật.", None),
 ], fb="Gentile dùng phối cảnh rút ngắn, điều mới mẻ thời ấy.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi về cách vẽ", "C9")),
 "Q2C.4_A": Q("Nếu bạn nghe được âm thanh của đoàn tùy tùng, bạn nghĩ sẽ nghe thấy gì?", [
   ("Tiếng vó ngựa", "Bạn nghe tiếng vó ngựa.", None),
   ("Tiếng người nói", "Bạn nghe tiếng người xì xào.", None),
   ("Tiếng chó gầm gừ", "Bạn nghe tiếng chó gầm gừ.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Trong đoàn có báo, khỉ, lạc đà, cả sư tử. Bạn nghĩ vì sao họa sĩ vẽ những con vật lạ như vậy?", [
   ("Để gợi phương xa", "Bạn nghĩ để gợi khách từ phương xa.", None),
   ("Để khoe giàu", "Bạn nghĩ để khoe sự giàu sang.", None),
   ("Cho vui mắt", "Bạn nghĩ cho vui mắt.", None),
 ], fb="Con vật lạ vừa gợi Trung Đông, vừa là dấu hiệu giàu sang.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi vì sao có con vật lạ", "C7")),
 "Q2C.3_B": Q("Thời ấy lạc đà làm quà, khỉ được sưu tầm, báo được huấn luyện đi săn. Biết vậy, bạn thấy đoàn tùy tùng thế nào?", [
   ("Như vườn thú di động", "Bạn thấy như một vườn thú di động.", None),
   ("Như đoàn của vua chúa", "Bạn thấy đúng là đoàn của vua chúa.", None),
   ("Hơi quá", "Bạn thấy hơi quá.", None),
 ], fb="Muông thú là một phần của sự xa hoa.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Sau vị vua trẻ có người cầm một con chim ưng. Bạn đoán người ấy là ai?", [
   ("Người đặt vẽ", "Bạn đoán đó là người đặt vẽ bức tranh.", None),
   ("Một thợ săn", "Bạn đoán đó là thợ săn.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn phía sau lưng vị vua trẻ nhé.", None),
 ], fb="Có ý kiến cho rằng đó là Palla Strozzi hoặc cha ông.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi người đặt vẽ có trong tranh không", "C5")),
 "Q2C.3_C": Q("'Người nuôi chim ưng' trong tiếng địa phương đọc gần giống họ Strozzi. Bạn thấy cách chơi chữ ấy thế nào?", [
   ("Dí dỏm", "Bạn thấy dí dỏm.", None),
   ("Thông minh", "Bạn thấy thông minh.", None),
   ("Khó đoán ra", "Bạn thấy nếu không ai nói thì khó đoán.", None),
 ], fb="Người đặt vẽ ký tên mình vào tranh bằng một con chim.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên ba vòm phía trên nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đoàn người trên núi", "Bạn để ý đoàn người nhỏ cưỡi ngựa trên sườn đồi.", q("Q2D.2_A")),
   ("Thành phố trên đồi", "Bạn để ý những thành phố có tường bao.", q("Q2D.2_A")),
   ("Ngôi sao vàng", "Bạn để ý ngôi sao vàng tỏa sáng ở vòm trái.", q("Q2D.2_B")),
   ("Ba vòm nhọn", "Bạn để ý ba vòm chia tranh thành ba cảnh.", q("Q2D.2_C")),
 ], fb="Ba vòm phía trên kể lại hành trình của Ba Vua."),
 "Q2D.2_A": Q("Mình đã phóng to vòm giữa rồi đó: đoàn người nhỏ cưỡi ngựa trắng uốn quanh sườn đồi, xa xa là một thành phố có tường bao. Bạn thấy đoàn người ấy thế nào?", [
   ("Như đi rất xa", "Bạn thấy họ đã đi rất xa.", None),
   ("Như dòng nước", "Bạn thấy đoàn người uốn lượn như dòng nước.", None),
   ("Như đồ chơi", "Bạn thấy họ nhỏ xíu như đồ chơi.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử lần theo đoàn người từ trái sang phải nhé.", None),
 ], fb="Đoàn người sắp vào thành Jerusalem.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Ở vòm trái, đoàn người lên đường; ở vòm giữa, sắp vào Jerusalem; ở vòm phải, vào Bêlem. Bạn thấy kể chuyện như vậy thế nào?", [
   ("Như truyện tranh", "Bạn thấy như truyện tranh.", None),
   ("Rõ ràng", "Bạn thấy dễ theo dõi.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn ba vòm theo thứ tự nhé.", None),
 ], fb="Đoàn rước đi theo chiều kim đồng hồ rồi đổ xuống phía dưới.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi những cảnh nhỏ phía trên là gì", "C3")),
 "Q2D.4_A": Q("Nếu bạn là một người trong đoàn ấy, bạn sẽ mang theo gì?", [
   ("Quà tặng", "Bạn sẽ mang quà tặng.", None),
   ("Lương thực", "Bạn sẽ mang lương thực.", None),
   ("Bản đồ", "Bạn sẽ mang bản đồ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng chuyến đi là đủ.", None),
 ], fb="Đặt mình vào đoàn người là cách bước vào câu chuyện.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Ở vòm trái, một ngôi sao vàng tỏa sáng trên trời. Bạn nghĩ ngôi sao ấy làm gì?", [
   ("Dẫn đường", "Bạn nghĩ nó dẫn đường cho Ba Vua.", None),
   ("Báo tin", "Bạn nghĩ nó báo tin một em bé ra đời.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bầu trời phía trên chuồng bò nhé.", None),
 ], fb="Trong truyện, Ba Vua theo một ngôi sao để tìm Hài Nhi.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Ngôi sao ở ngay phía trên Đức Mẹ, nối hành trình với điểm đến. Bạn thấy điều đó làm gì cho bức tranh?", [
   ("Nối trên với dưới", "Bạn thấy nó nối cảnh trên với cảnh dưới.", None),
   ("Chỉ đích đến", "Bạn thấy nó chỉ ra đích đến.", None),
   ("Làm trời sáng", "Bạn thấy nó làm vòm trời sáng lên.", None),
 ], fb="Các chi tiết nhỏ nối những cảnh trong bức tranh.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Khung có ba vòm nhọn, mỗi vòm chứa một cảnh. Bạn thấy khung làm gì cho câu chuyện?", [
   ("Chia cảnh", "Bạn thấy khung chia cảnh rõ ràng.", None),
   ("Như cửa sổ nhà thờ", "Bạn thấy như những cửa sổ nhà thờ.", None),
   ("Làm tranh lộng lẫy", "Bạn thấy khung làm tranh thêm lộng lẫy.", None),
 ], fb="Khung tranh gần như chắc chắn do chính Gentile thiết kế.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi về khung tranh", "C10")),
 "Q2D.3_C": Q("Nếu bỏ khung, chỉ còn tấm tranh vuông, bạn nghĩ câu chuyện hành trình còn rõ không?", [
   ("Kém rõ", "Bạn thấy các cảnh sẽ lẫn vào nhau.", None),
   ("Vẫn rõ", "Bạn thấy vẫn theo được.", None),
   ("Mất vẻ trang trọng", "Bạn thấy tranh sẽ mất vẻ trang trọng.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy đoàn rước đi theo hướng nào?", [
   ("Từ trên xuống dưới", "Bạn thấy đoàn người từ trên vòm đổ xuống.", None),
   ("Từ phải sang trái", "Bạn thấy đoàn người tiến từ phải sang trái.", None),
   ("Vòng tròn", "Bạn thấy đoàn người đi một vòng.", None),
   ("Mình không chắc", "Không sao, bạn thử bắt đầu từ vòm trái phía trên nhé.", None),
 ], fb="Đoàn rước đi theo chiều kim đồng hồ.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục", "C3")),
 "Q2E.2": Q("Người lớn ở trước đè lên người nhỏ phía sau, tạo nhiều lớp. Bạn thấy cách xếp ấy tạo cảm giác gì?", [
   ("Có chiều sâu", "Bạn thấy tranh có chiều sâu.", None),
   ("Đông đúc", "Bạn thấy đám đông rất đông.", None),
   ("Hơi phẳng", "Bạn thấy vẫn hơi phẳng.", None),
 ], fb="Gentile tạo chiều sâu bằng cách xếp người lớn lên người nhỏ.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về cách vẽ", "C9")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che hết vàng, tưởng tượng mọi chỗ vàng thành màu nâu. Bạn thấy bức tranh giống gì?", [
   ("Một bức tranh thường", "Bạn thấy nó thành một bức tranh bình thường.", None),
   ("Mất vẻ thiêng", "Bạn thấy mất đi vẻ thiêng liêng.", None),
   ("Dễ nhìn hơn", "Bạn thấy dễ nhìn chi tiết hơn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh với ánh vàng nhé.", None),
 ], fb="Vàng là một phần lớn của ý nghĩa bức tranh.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Vàng lấp lánh", "Bạn thấy vàng lá lấp lánh nhất.", q("Q2E.3_A")),
   ("Ngựa trắng", "Bạn thấy con ngựa trắng sáng nhất.", q("Q2E.3_C")),
   ("Ngôi sao trên vòm", "Bạn thấy ngôi sao tỏa sáng ở vòm trái.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Vàng thật phản chiếu ánh nến trong nhà nguyện.", _light_entry=True),
 "Q2E.3_A": Q("Vàng thật trên tranh sẽ lấp lánh dưới ánh nến trong nhà nguyện. Bạn thấy điều đó tạo cảm giác gì?", [
   ("Thiêng liêng", "Bạn thấy thiêng liêng.", None),
   ("Như châu báu", "Bạn thấy như một rương châu báu.", None),
   ("Sống động", "Bạn thấy tranh như chuyển động theo ánh nến.", None),
 ], fb="Vàng lá, bạc và đá quý thật làm tranh lấp lánh.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Vàng, đỏ, xanh đậm, trắng. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Rực rỡ", "Bạn thấy rực rỡ.", None),
   ("Sang trọng", "Bạn thấy sang trọng.", None),
   ("Hơi chói", "Bạn thấy hơi chói.", None),
 ], fb="Màu xanh áo Đức Mẹ là ultramarine đắt tiền.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Giữa vàng và màu tối, con ngựa trắng và ngôi sao nổi lên. Bạn thấy chúng dẫn mắt đi đâu?", [
   ("Về giữa tranh", "Bạn thấy chúng dẫn mắt về giữa.", None),
   ("Lên hành trình", "Bạn thấy chúng dẫn mắt lên các vòm.", None),
   ("Mình chưa để ý", "Không sao, bạn thử tìm những mảng trắng sáng nhé.", None),
 ], fb="Những điểm sáng giúp mắt không lạc giữa đám đông.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to dưới chân vị vua trẻ rồi đó: một người hầu áo xanh cúi xuống, tay cầm chiếc cựa vàng nhỏ, đeo vào chân vị vua trẻ mặc tất đỏ. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Một câu chuyện nhỏ", "Bạn thấy một câu chuyện nhỏ trong câu chuyện lớn.", None),
   ("Sự tỉ mỉ", "Bạn thấy sự tỉ mỉ của họa sĩ.", None),
   ("Một lời nhắn", "Bạn thấy như lời nhắn về người đặt vẽ.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn dưới chân vị vua đứng ở giữa nhé.", None),
 ], fb="Cựa vàng có thể ám chỉ danh hiệu hiệp sĩ của Palla Strozzi.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi người hầu dưới chân vua trẻ làm gì", "C6")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Hài Nhi đặt tay lên đầu vị vua già đang cúi sát. Bạn thấy khoảnh khắc ấy là điểm kết của cả hành trình thế nào?",
   "Nếu các vị vua đứng thẳng, không quỳ, bạn nghĩ cảnh sẽ đổi ý nghĩa ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Các vị vua tháo vương miện, còn đoàn tùy tùng sau lưng vẫn rực rỡ. Bạn thấy hai điều ấy đặt cạnh nhau thế nào?",
   "Nếu không có đoàn tùy tùng, bạn có còn thấy các vị là vua không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Đoàn người nhỏ trên vòm và đoàn người lớn bên dưới là cùng một đoàn. Bạn thấy họa sĩ kể chuyện qua hai cỡ người thế nào?",
   "Nếu chỉ có đoàn người lớn bên dưới, bạn có biết họ đã đi xa thế nào không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Ngôi sao trên vòm ở ngay trên chuồng của Đức Mẹ. Bạn thấy hành trình và đích đến nối nhau thế nào?",
   "Nếu Đức Mẹ ở bên phải tranh, bạn nghĩ đoàn rước sẽ phải đi hướng nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Vàng thật nổi nhất ở áo các vị vua. Bạn thấy vàng làm họ trở thành trung tâm thế nào?",
   "Nếu áo các vua giản dị như áo Thánh Giuse, bạn nghĩ mắt bạn sẽ dừng ở đâu?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Đoàn tùy tùng xếp chồng nhiều lớp, ngựa quay mông vào sâu. Bạn thấy chúng tạo chiều sâu thế nào?",
   "Nếu mọi người đứng thành một hàng ngang, bạn nghĩ bức tranh có còn đông đúc không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Lộng lẫy", "Bạn thấy sự lộng lẫy.", q("Q3A.2_A")),
   ("Thành kính", "Bạn thấy lòng thành kính.", q("Q3A.2_B")),
   ("Náo nức", "Bạn thấy sự náo nức của một chuyến đi.", q("Q3A.2_C")),
   ("Ấm áp", "Bạn thấy sự ấm áp quanh em bé.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy lộng lẫy, thành kính, náo nức cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự lộng lẫy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở vàng thật", "Bạn thấy nó ở vàng thật.", None),
   ("Ở áo gấm", "Bạn thấy nó ở áo gấm các vua.", None),
   ("Ở khung tranh", "Bạn thấy nó ở cái khung chạm trổ.", None),
 ], fb="Cả bức tranh được làm để phô bày sự giàu sang của người đặt vẽ.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Lòng thành kính ấy làm bạn cảm thấy thế nào?", [
   ("Lắng lại", "Bạn thấy lòng lắng lại.", None),
   ("Xúc động", "Bạn thấy xúc động.", None),
   ("Tò mò", "Bạn tò mò vì sao vua lại quỳ.", None),
 ], fb="Sự thành kính nằm giữa một đám rước lộng lẫy.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm lòng thành kính rõ hơn. Đó là chi tiết nào?", [
   ("Vua già cúi sát", "Bạn chọn vị vua già cúi sát em bé.", q("Q3A.4")),
   ("Vương miện đặt xuống", "Bạn chọn vương miện được tháo ra.", q("Q3A.4")),
   ("Của cải dâng lên", "Bạn chọn của cải dâng lên một em bé; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự náo nức hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở đoàn người trên núi", "Bạn thấy nó ở đoàn người đi xa.", None),
   ("Ở đám đông bên phải", "Bạn thấy nó ở đám đông chen nhau.", None),
   ("Ở những con ngựa", "Bạn thấy nó ở những con ngựa.", None),
 ], fb="Hành trình được kể qua cả ba vòm.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự ấm áp đến từ đâu, theo bạn?", [
   ("Từ Đức Mẹ và Hài Nhi", "Bạn thấy nó từ Đức Mẹ và Hài Nhi.", None),
   ("Từ ánh vàng", "Bạn thấy nó từ ánh vàng.", None),
   ("Từ con bò và con lừa", "Bạn thấy nó từ hai con vật hiền lành.", None),
 ], fb="Góc trái giản dị và ấm áp hơn hẳn phần còn lại.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ phải sang trái, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ náo nhiệt đến lắng đọng", "Bạn thấy từ đám đông đến sự lắng đọng.", None),
   ("Từ giàu sang đến giản dị", "Bạn thấy từ vàng bạc đến chuồng bò.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ phải sang trái một lần nữa nhé.", None),
 ], fb="Đi theo đoàn rước là đi theo câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại ba vua", "Bạn muốn nhìn lại ba vị vua, mình cùng quay về giữa tranh nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Giàu sang và lòng thành", "Bạn chọn nghĩ về của cải dâng lên em bé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh bàn thờ có thể giúp người ta cầu nguyện, cũng có thể cho thấy ai là người đặt vẽ. Theo bạn, bức tranh này làm gì?", [
   ("Giúp cầu nguyện", "Bạn thấy bức tranh giúp người ta cầu nguyện.", None),
   ("Phô bày gia đình Strozzi", "Bạn thấy bức tranh phô bày gia đình giàu có.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Bức tranh được đặt trong nhà nguyện riêng của gia đình Strozzi.", d=q("Q3A.6"),
    **trig("Người dùng hỏi ai đặt vẽ bức tranh", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy sự lộng lẫy.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý vàng, người để ý con báo, người để ý đoàn người trên núi.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng ở cuối đoàn rước, ngay trước nhà nguyện nhà Strozzi. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như khách trong đoàn", "Bạn thấy mình như khách đi cùng đoàn.", q("Q3B.2_A")),
   ("Như người cầu nguyện", "Bạn thấy mình như người đến cầu nguyện.", q("Q3B.2_B")),
   ("Như người ngắm châu báu", "Bạn thấy mình như người ngắm một rương châu báu.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn ở trong đoàn, bạn muốn đi cạnh ai?", [
   ("Vua trẻ", "Bạn muốn đi cạnh vị vua trẻ.", None),
   ("Người cầm chim ưng", "Bạn muốn đi cạnh người cầm chim ưng.", None),
   ("Con báo", "Bạn muốn đi gần con báo.", None),
 ], fb="Đặt mình vào đoàn rước là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Trong nhà nguyện, ánh nến làm vàng trên tranh lấp lánh. Bạn nghĩ người đến cầu nguyện sẽ cảm thấy gì?", [
   ("Choáng ngợp", "Bạn nghĩ họ sẽ choáng ngợp.", None),
   ("Bình an", "Bạn nghĩ họ sẽ thấy bình an.", None),
   ("Biết ơn gia đình Strozzi", "Bạn nghĩ họ sẽ nhớ đến gia đình Strozzi.", None),
 ], fb="Tranh được làm cho nhà nguyện mới ở nhà thờ Santa Trinita.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Tranh có vàng, bạc, đá quý thật, giá bằng sáu năm lương một người thợ. Bạn thấy ngắm một bức tranh như vậy thế nào?", [
   ("Choáng váng", "Bạn thấy choáng váng.", None),
   ("Hơi xa xỉ", "Bạn thấy hơi xa xỉ.", None),
   ("Đáng giá", "Bạn thấy đáng giá.", None),
 ], fb="Strozzi trả 300 florin cho bức tranh.", d=q("Q3B.5"),
    **trig("Người dùng hỏi bức tranh giá bao nhiêu", "C2")),
 "Q3B.2_D": Q("Mình thử tưởng tượng chú chó săn trắng quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đi lâu quá", "Bạn nghe chú than đi lâu quá.", None),
   ("Con ngựa này cao quá", "Bạn nghe chú nói về con ngựa.", None),
   ("Mình không đoán được", "Một chú chó đeo rọ mõm thì khó nói, có lẽ chú để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Ngày nay bức tranh ở bảo tàng, không còn trong nhà nguyện. Bạn thấy nó thay đổi thế nào khi rời khỏi nhà thờ?", [
   ("Mất ánh nến", "Bạn thấy mất ánh nến làm vàng lấp lánh.", None),
   ("Được nhiều người xem", "Bạn thấy nhiều người được ngắm hơn.", None),
   ("Thành tác phẩm nghệ thuật", "Bạn thấy nó thành một tác phẩm nghệ thuật hơn là tranh thờ.", None),
 ], fb="Chỗ đứng của bức tranh cũng là một phần ý nghĩa của nó.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Một đoàn người dát vàng bạc đi rất xa để quỳ trước một em bé trong chuồng bò. Bạn thấy giàu sang và lòng thành gặp nhau ở đây thế nào?", [
   ("Hòa hợp", "Bạn thấy giàu sang phục vụ lòng thành.", q("Q3C.2_A")),
   ("Mâu thuẫn", "Bạn thấy hai thứ mâu thuẫn nhau.", q("Q3C.2_B")),
   ("Khéo léo", "Bạn thấy người đặt vẽ khéo léo khoe mà vẫn đạo đức.", q("Q3C.2_C")),
 ], fb="Đề tài Ba Vua cho giới thương nhân một tấm gương để noi theo.",
    **trig("Người dùng hỏi vì sao chọn đề tài này", "C2")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn tặng ai đó một món quà quý. Bạn thấy cảm giác lúc trao quà có giống các vị vua không?", [
   ("Có, rất giống", "Bạn nhận ra trao quà cũng là trao lòng mình.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Vàng thật trên tranh vừa để tôn vinh Hài Nhi, vừa khoe sự giàu của người đặt vẽ. Bạn thấy điều nào nặng hơn?", [
   ("Tôn vinh", "Bạn thấy tôn vinh nặng hơn.", None),
   ("Khoe giàu", "Bạn thấy khoe giàu nặng hơn.", None),
   ("Ngang nhau", "Bạn thấy hai điều ngang nhau.", None),
 ], fb="Câu hỏi này đáng nghĩ với nhiều bức tranh thời ấy.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Người đặt vẽ có thể có mặt trong tranh, như người cầm chim ưng hay người đội mũ đỏ. Bạn thấy việc đó thế nào?", [
   ("Tự nhiên", "Bạn thấy tự nhiên, ông cũng là người dâng lễ.", None),
   ("Hơi khoe", "Bạn thấy hơi khoe.", None),
   ("Thú vị", "Bạn thấy thú vị như trò tìm người.", None),
 ], fb="Đặt mình vào cảnh thánh là cách thường gặp của người đặt vẽ thời ấy.", d=q("Q3C.6"),
    **trig("Người dùng hỏi người đặt vẽ có trong tranh không", "C5")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như cuộc gặp giữa giàu sang và lòng thành. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như cuộc gặp giữa giàu sang và lòng thành. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sâu hơn", "Bạn thấy bức tranh sâu hơn vẻ lộng lẫy bên ngoài.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại chuồng bò", "Bạn muốn nhìn lại góc trái, mình cùng quay về Đức Mẹ nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Hành trình trên ba vòm?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Ba vua và vàng thật?", "", q("Q3D.2_C"), {"context": ["C4", "C6"]}),
   ("Gia đình Strozzi trong tranh?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Muông thú phương xa?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Chữ trên hào quang?", "", q("Q3D.2_F"), {"context": ["C8"]}),
   ("Khung và cách vẽ?", "", q("Q3D.2_G"), {"context": ["C9", "C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Chủ ngân hàng Palla Strozzi trả 300 florin cho nhà nguyện của gia đình. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy nó như món quà dâng", "Bạn thấy bức tranh như món quà dâng lên nhà thờ.", S4),
   ("Có, thấy nó như lời khoe", "Bạn thấy bức tranh như lời khoe giàu.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết người đặt vẽ giúp mình đoán ý bức tranh."),
 "Q3D.2_B": Q("Ba vòm kể ba chặng: lên đường, tới Jerusalem, vào Bêlem. Bạn có muốn nhìn lại các vòm không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ngẩng lên ba vòm nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Vàng lá, bạc, đá quý thật được đắp nổi; người hầu đeo cựa vàng cho vua trẻ. Bạn có muốn nhìn lại ba vua không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về ba vị vua nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Chất liệu thật làm câu chuyện thêm lộng lẫy."),
 "Q3D.2_D": Q("Người đội mũ đỏ và người cầm chim ưng có thể là cha con nhà Strozzi; chim ưng còn là một cách chơi chữ. Bạn có muốn nhìn lại đoàn tùy tùng không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đoàn tùy tùng nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Người đặt vẽ có thể đã tự vẽ mình vào đoàn rước."),
 "Q3D.2_E": Q("Báo, khỉ, lạc đà, sư tử, chó săn alaunt: muông thú vừa gợi phương xa vừa khoe giàu. Bạn thấy con vật nào thú vị nhất?", [
   ("Con báo", "Bạn thấy con báo thú vị nhất.", None),
   ("Chó săn alaunt", "Bạn thấy chú chó săn đã tuyệt chủng thú vị nhất.", None),
   ("Chim ưng", "Bạn thấy chim ưng thú vị nhất.", None),
 ], fb="Mỗi con vật trong tranh đều có lý do để ở đó.", d=S4),
 "Q3D.2_F": Q("Hào quang có chữ giả Ả Rập, gợi Đất Thánh và hàng hóa phương Đông. Bạn thấy điều đó nói gì về Florence thời ấy?", [
   ("Mở cửa với thế giới", "Bạn thấy Florence mở cửa với thế giới.", S4),
   ("Thích đồ lạ", "Bạn thấy người Florence thích đồ lạ.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là một chi tiết đáng tìm hiểu thêm.", S4),
 ], fb="Một bức tranh có thể chứa dấu vết của thương mại toàn cầu."),
 "Q3D.2_G": Q("Khung do Gentile thiết kế, có bệ tranh với ba cảnh nhỏ; cách vẽ gương mặt, lông thú rất tự nhiên. Theo bạn, điều gì đáng nhớ nhất?", [
   ("Khung vàng", "Bạn thấy khung vàng đáng nhớ nhất.", S4),
   ("Cách vẽ tỉ mỉ", "Bạn thấy cách vẽ tỉ mỉ đáng nhớ nhất.", S4),
   ("Câu chuyện hành trình", "Bạn thấy câu chuyện hành trình đáng nhớ nhất.", S4),
 ], fb="Bức tranh kết hợp khung, câu chuyện và chi tiết tỉ mỉ."),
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
   ("Qua mắt Thánh Giuse", "Bạn nhìn từ Thánh Giuse: một đoàn vua chúa bỗng đến chuồng bò.", None),
   ("Qua mắt người hầu đeo cựa", "Bạn nhìn từ người hầu: cúi dưới chân vua giữa đám đông.", None),
   ("Qua mắt Palla Strozzi", "Bạn nhìn từ người đặt vẽ: gia đình mình hiện diện trong cảnh thánh.", None),
   ("Qua mắt chú chó săn", "Bạn nhìn từ chú chó: chỉ thấy chân ngựa và chân người.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước đoàn rước ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Đức Mẹ áo choàng xanh, Hài Nhi đặt tay lên đầu vị vua già.",
  "Bạn đã để ý ba vị vua tháo vương miện, vị trẻ nhất trong áo gấm vàng thật.",
  "Bạn nhớ đoàn tùy tùng với ngựa trắng, chó săn, báo, khỉ và người cầm chim ưng.",
  "Bạn đã lần theo hành trình trên ba vòm, qua núi đồi tới những thành phố có tường bao.",
  "Bạn nhớ người hầu nhỏ đeo cựa vàng, một lời nhắn kín đáo về người đặt vẽ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
