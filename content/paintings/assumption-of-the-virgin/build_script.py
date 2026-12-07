"""Kịch bản Socratic: Đức Mẹ Lên Trời (Titian). Chạy: python content/paintings/assumption-of-the-virgin/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Assumption of the Virgin (Titian)"
BRIEF = {
 "title_vi": "Đức Mẹ Lên Trời", "artist_vi": "Titian", "painting_type": "figure",
 "figure_terms": "Đức Mẹ, các tông đồ và thiên thần",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đức Mẹ bay lên", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "maria", "áo choàng xanh", "giang tay", "đứng trên mây", "bay lên"]},
  {"id": "BRANCH_2B", "title": "Các tông đồ dưới mặt đất", "short": "Các tông đồ",
   "keywords": ["tông đồ", "phêrô", "gioan", "vươn tay", "mặt đất", "đám đông"]},
  {"id": "BRANCH_2C", "title": "Đàn thiên thần nhỏ", "short": "Thiên thần",
   "keywords": ["thiên thần nhỏ", "trống lục lạc", "đám mây", "em bé", "bay lượn"]},
  {"id": "BRANCH_2D", "title": "Chúa Cha và vương miện", "short": "Chúa Cha",
   "keywords": ["chúa cha", "vương miện", "ông lão", "ánh vàng", "trên cùng", "râu bạc"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự kinh ngạc, phấn khích và ánh sáng siêu thoát"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng rất xa, cuối gian giữa nhà thờ"},
                 "BRANCH_3C": {"title": "Từ mặt đất lên trời", "focus": "ba tầng nối trần gian với thiên đàng"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "frari", "venice", "lớn nhất"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Titian vẽ bức tranh sơn dầu trên gỗ này trong những năm 1515–1518. Nó vẫn đứng đúng nơi được làm ra: bàn thờ chính của nhà thờ Santa Maria Gloriosa dei Frari ở Venice. Đây là bức tranh bàn thờ lớn nhất thành phố; nhân vật lớn hơn người thật nhiều, vì nhà thờ rộng và bàn thờ ở rất xa chỗ giáo dân đứng."},
  {"code": "C2", "topic": "Một phong cách mới cho Venice", "source": W, "keywords": ["phong cách mới", "raphael", "michelangelo", "bellini", "chuyển động"],
   "trigger_condition": "Hỏi bức tranh có gì mới, ảnh hưởng từ đâu",
   "content": "Bức tranh mở ra hướng mới trong phong cách Titian, cho thấy ông biết đến những gì Raphael và Michelangelo đang làm ở Florence và Rome. Các tông đồ cử động dữ dội, phá vỡ sự tĩnh lặng trầm tư quen thuộc của tranh thánh Venice theo truyền thống Giovanni Bellini. Ban đầu có lẽ gây sốc, nhưng nó sớm được coi là kiệt tác, khẳng định Titian là họa sĩ hàng đầu Venice và là đối thủ của Michelangelo và Raphael."},
  {"code": "C3", "topic": "Đức Mẹ Lên Trời là gì", "source": W, "keywords": ["lên trời", "giáo lý", "dòng phanxicô", "1950", "quan tài"],
   "trigger_condition": "Hỏi cảnh Đức Mẹ Lên Trời là gì",
   "content": "Theo giáo lý này, thân xác Đức Mẹ được đưa lên trời khi kết thúc cuộc đời trần thế. Đầu thế kỷ 16 đây chưa là tín điều bắt buộc; mãi đến năm 1950 mới được công bố. Dòng Phanxicô, chủ nhà thờ Frari, luôn nhiệt thành cổ vũ giáo lý này. Ở chân tranh, chiếc quan tài đá của Đức Mẹ chỉ lộ ra rất kín đáo, để người tin rằng Đức Mẹ lên trời khi còn sống có thể bỏ qua nó."},
  {"code": "C4", "topic": "Ba tầng và ánh sáng vàng", "source": W, "keywords": ["ba tầng", "ánh sáng vàng", "khảm", "san marco", "không có phong cảnh"],
   "trigger_condition": "Hỏi về bố cục, ánh sáng vàng",
   "content": "Nhân vật xếp thành ba tầng, ngăn cách bởi những khoảng chỉ có ánh sáng: các tông đồ dưới đất, Đức Mẹ trên mây giữa đàn thiên thần, và Chúa Cha trên cùng, bên cạnh một thiên thần sắp trao vương miện cho Đức Mẹ. Titian bỏ hẳn phong cảnh, chỉ để một dải trời xám xanh phía trên các tông đồ. Ánh vàng ở các tầng trên gợi nền vàng của tranh khảm nhà thờ San Marco và tranh nền vàng thời Gothic."},
  {"code": "C5", "topic": "Các tông đồ và chữ ký", "source": W, "keywords": ["mười hai", "phêrô", "gioan", "chữ ký", "titianus"],
   "trigger_condition": "Hỏi các tông đồ là ai, chữ ký ở đâu",
   "content": "Có đủ mười hai tông đồ, có người chỉ lộ một phần gương mặt. Thánh Phêrô ngồi giữa, hai tay chắp cầu nguyện; thánh Gioan là người trẻ áo đỏ bên trái ông; những người khác có lẽ không cần nhận ra là ai. Bức tranh ký TITIANUS trên chiếc quan tài đá, ngay dưới thánh Phêrô."},
  {"code": "C6", "topic": "Đỉnh tròn và vòm cửa đá", "source": W, "keywords": ["đỉnh tròn", "vòm", "bình phong", "nhìn từ xa", "khung đá"],
   "trigger_condition": "Hỏi vì sao tranh có đỉnh tròn, nhìn từ đâu",
   "content": "Bàn thờ chính ở rất xa gian giữa, tầm nhìn bị chắn bởi bức bình phong đá năm 1475 có vòm cung tròn ở giữa. Đỉnh tròn của bức tranh giúp nó lọt khít trong vòm ấy khi nhìn từ trục giữa nhà thờ, kể cả từ cuối gian, dù khi đó tranh trông rất nhỏ. Khung đá cẩm thạch và mạ vàng quanh tranh có lẽ do chính Titian định hình."},
  {"code": "C7", "topic": "Vẽ ngay trong nhà thờ, trên gỗ", "source": W, "certainty": "contested", "keywords": ["tấm gỗ", "ván gỗ", "tại chỗ", "các tu sĩ", "kích thước"],
   "trigger_condition": "Hỏi tranh vẽ trên gì, vẽ thế nào",
   "content": "Titian vẽ bức tranh ngay trong nhà thờ. Theo Carlo Ridolfi, các tu sĩ thường xuyên thắc mắc về kích thước nhân vật, và ông giải thích rằng phải lớn như vậy mới nhìn rõ từ xa. Tranh vẽ trên những tấm ván gỗ rộng xếp nằm ngang, nhìn mặt tranh vẫn thấy dễ dàng các đường nối. Wikipedia ghi 21 tấm gỗ tuyết tùng dày 3 cm; tổ chức trùng tu Save Venice ghi 22 tấm gỗ dương."},
  {"code": "C8", "topic": "Ngày ra mắt", "source": W, "certainty": "contested", "keywords": ["ra mắt", "1518", "sanuto", "dolce", "đại sứ"],
   "trigger_condition": "Hỏi người ta phản ứng thế nào khi tranh ra mắt",
   "content": "Bức tranh được khánh thành ngày 19 tháng 5 năm 1518, một ngày lễ để nhiều người có thể đến xem. Theo Lodovico Dolce, ban đầu nhiều người chê bai, rồi dần dần mới kinh ngạc trước phong cách mới. Câu chuyện đại sứ của hoàng đế Charles V đòi mua tranh, khiến các tu sĩ quyết giữ lại, có lẽ không có thật vì ông không ở Venice khi ấy."},
  {"code": "C9", "topic": "Số phận về sau", "source": W, "keywords": ["sáp nến", "tối", "accademia", "canova", "oscar wilde", "trùng tu"],
   "trigger_condition": "Hỏi số phận bức tranh về sau",
   "content": "Đặt trên bàn thờ, tranh bị khói và sáp nến làm tối; năm 1752 Joshua Reynolds tả nó 'tối khủng khiếp nhưng vẽ thật cao quý'. Năm 1817 tranh được chuyển tới Viện Hàn lâm (Accademia), nơi Canova gọi nó là bức tranh vĩ đại nhất thế giới; năm 1919 tranh trở về nhà thờ Frari. Từ năm 2018 tranh được trùng tu với tài trợ của tổ chức Save Venice."},
  {"code": "C10", "topic": "So với Raphael", "source": W, "keywords": ["raphael", "biến hình", "ánh sáng tạo hình", "so sánh", "màu sắc"],
   "trigger_condition": "Hỏi so sánh với Raphael",
   "content": "Bức tranh thường được so với bức 'Chúa Hiển Dung' của Raphael, vẽ cùng thời: một nhân vật chính lơ lửng, bên dưới là đám đông xao động. Nhưng với Raphael, hình khối là chính, màu và ánh sáng chỉ thêm vào; với Titian, sáng tối làm lộ ra hình khối và màu sắc chính là chất liệu tạo nên nó. Nhóm tông đồ được dựng từ những mảng sáng tối mạnh đến mức phải cố nhìn mới gắn được tay chân với từng người."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao nhân vật lại lớn như vậy?",
                     "Ông lão phía trên là ai?", "Chữ ký của Titian ở đâu?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt, từ dưới lên: các tông đồ trên mặt đất, Đức Mẹ áo đỏ trên mây, ánh vàng và Chúa Cha trên cùng. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Hùng vĩ", "Bạn cảm được sự hùng vĩ, như một cảnh lớn đang xảy ra.", q("Q1.1_A")),
   ("Kinh ngạc", "Bạn thấy sự kinh ngạc lan khắp bức tranh.", q("Q1.1_B")),
   ("Bay bổng", "Bạn thấy cảm giác bay bổng, nhẹ nhõm.", q("Q1.1_C")),
   ("Rực rỡ", "Bạn thấy màu đỏ và ánh vàng rực rỡ.", q("Q1.1_D")),
   ("Náo động", "Bạn thấy sự náo động, mọi người đều chuyển động.", q("Q1.1_E")),
   ("Thiêng liêng", "Bạn thấy không khí thiêng liêng.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự hùng vĩ ấy đến từ đâu rõ nhất, theo bạn?", [
   ("Hai tay giang rộng", "Bạn thấy sự hùng vĩ ở Đức Mẹ giang tay giữa trời.", b("BRANCH_2A")),
   ("Những cánh tay vươn lên", "Bạn thấy nó ở đám đông tông đồ vươn tay.", b("BRANCH_2B")),
   ("Ông lão bay đến", "Bạn thấy nó ở Chúa Cha bay đến từ trên cao.", b("BRANCH_2D")),
   ("Ba tầng chồng lên nhau", "Bạn thấy nó ở cách bức tranh chồng ba tầng lên cao.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm xem sự hùng vĩ ấy được dựng nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự kinh ngạc hiện rõ nhất ở đâu, theo bạn?", [
   ("Những cánh tay vươn lên", "Bạn thấy kinh ngạc ở các tông đồ vươn tay lên.", b("BRANCH_2B")),
   ("Ánh mắt ngước lên", "Bạn thấy kinh ngạc ở ánh mắt Đức Mẹ ngước lên.", b("BRANCH_2A")),
   ("Người tông đồ áo đỏ", "Bạn thấy người áo đỏ quay lưng, vươn tay cao nhất.", b("BRANCH_2B")),
   ("Em cầm trống lục lạc", "Bạn thấy cả các thiên thần nhỏ cũng háo hức.", b("BRANCH_2C")),
 ], fb="Mình cùng lần theo sự kinh ngạc ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Cảm giác bay bổng ấy hiện rõ nhất ở đâu?", [
   ("Áo choàng xanh bay", "Bạn thấy áo choàng xanh của Đức Mẹ như gió nâng.", b("BRANCH_2A")),
   ("Những em bé bay lượn", "Bạn thấy các thiên thần nhỏ bay lượn.", b("BRANCH_2C")),
   ("Ông lão bay đến", "Bạn thấy Chúa Cha bay ngang trên cao.", b("BRANCH_2D")),
   ("Ánh sáng nâng Đức Mẹ", "Bạn thấy ánh sáng như nâng mọi thứ lên.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem bức tranh làm người ta bay lên thế nào nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Màu sắc rực rỡ ấy nằm ở đâu rõ nhất với bạn?", [
   ("Áo đỏ của Đức Mẹ", "Bạn thấy màu đỏ áo Đức Mẹ.", b("BRANCH_2A")),
   ("Người tông đồ áo đỏ", "Bạn thấy màu đỏ của các tông đồ phía dưới.", b("BRANCH_2B")),
   ("Ánh vàng trên đỉnh", "Bạn thấy ánh vàng rực ở vòm trên.", b("BRANCH_2D")),
   ("Ba vệt đỏ thành tam giác", "Bạn thấy ba mảng đỏ nối nhau thành hình tam giác.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem những màu ấy được đặt ở đâu nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự náo động hiện ra ở đâu, theo bạn?", [
   ("Những cánh tay vươn lên", "Bạn thấy náo động ở đám đông tông đồ.", b("BRANCH_2B")),
   ("Những em bé bay lượn", "Bạn thấy náo động ở đàn thiên thần chen nhau.", b("BRANCH_2C")),
   ("Áo choàng xanh bay", "Bạn thấy tấm áo choàng như bị gió cuốn.", b("BRANCH_2A")),
   ("Sáng tối đan xen", "Bạn thấy sáng tối đan xen làm mọi thứ rung lên.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem những chuyển động ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Không khí thiêng liêng hiện ra ở đâu, theo bạn?", [
   ("Ánh vàng trên đỉnh", "Bạn thấy sự thiêng liêng ở vùng ánh vàng.", b("BRANCH_2D")),
   ("Ánh mắt ngước lên", "Bạn thấy nó ở ánh mắt Đức Mẹ.", b("BRANCH_2A")),
   ("Người chắp tay ở giữa", "Bạn thấy nó ở một tông đồ chắp tay cầu nguyện.", b("BRANCH_2B")),
   ("Những em bé bay lượn", "Bạn thấy nó ở đàn thiên thần quanh Đức Mẹ.", b("BRANCH_2C")),
 ], fb="Mình cùng tìm nơi sự thiêng liêng ấy tỏa ra nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đức Mẹ", "Bạn chọn Đức Mẹ ở giữa, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Các tông đồ", "Bạn chọn đám đông phía dưới, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Thiên thần", "Bạn chọn các thiên thần nhỏ, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Chúa Cha", "Bạn chọn tầng trên cùng, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn ba tầng và ánh sáng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn Đức Mẹ ở giữa tranh nhé. Điều gì ở Người thu hút bạn đầu tiên?", [
   ("Hai tay giang rộng", "Bạn để ý hai bàn tay giang rộng, mở ra.", q("Q2A.2_A")),
   ("Ánh mắt ngước lên", "Bạn để ý ánh mắt ngước nhìn lên vùng sáng.", q("Q2A.2_A")),
   ("Áo choàng xanh bay", "Bạn để ý tấm áo choàng xanh cuộn quanh người.", q("Q2A.2_B")),
   ("Đôi chân trên mây", "Bạn để ý Đức Mẹ đứng trên đám mây.", q("Q2A.2_C")),
 ], fb="Đức Mẹ là trục giữa nối mặt đất với bầu trời."),
 "Q2A.2_A": Q("Mình đã phóng to Đức Mẹ trên màn hình rồi đó: áo đỏ, áo choàng xanh bay lượn, hai tay giang rộng, mắt ngước lên vùng ánh vàng. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Kinh ngạc", "Bạn thấy Đức Mẹ cũng đang kinh ngạc.", None),
   ("Đón nhận", "Bạn thấy Người mở lòng đón nhận.", None),
   ("Phấn khởi", "Bạn thấy niềm vui dâng lên.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn hai bàn tay mở ra nhé.", None),
 ], fb="Đức Mẹ cũng làm một cử chỉ kinh ngạc, như các tông đồ bên dưới.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Đức Mẹ được vẽ còn sống, đang bay lên, không phải nằm yên. Bạn thấy cách vẽ ấy thế nào?", [
   ("Sống động", "Bạn thấy rất sống động.", None),
   ("Như một phép màu", "Bạn thấy như đang chứng kiến phép màu.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ so với những cảnh thánh bình thường.", None),
 ], fb="Bức tranh bắt đúng khoảnh khắc đang bay lên.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi cảnh Đức Mẹ Lên Trời là gì", "C3")),
 "Q2A.4_A": Q("Nếu Đức Mẹ có thể nói một câu lúc này, bạn nghĩ đó sẽ là câu gì?", [
   ("Con đến đây", "Bạn nghe Người nói \"con đến đây\".", None),
   ("Thật kỳ diệu", "Bạn nghe Người thốt lên \"thật kỳ diệu\".", None),
   ("Tạm biệt", "Bạn nghe Người tạm biệt các tông đồ.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn tấm áo choàng xanh đậm cuộn quanh áo đỏ. Bạn thấy nó làm gì cho dáng bay?", [
   ("Như gió nâng lên", "Bạn thấy áo choàng như gió đang nâng Người lên.", None),
   ("Như dòng chảy xoắn", "Bạn thấy nó xoắn quanh người như dòng chảy.", None),
   ("Làm nổi màu đỏ", "Bạn thấy xanh làm đỏ thêm rực.", None),
 ], fb="Vải cuộn là cách quen thuộc để vẽ chuyển động.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Màu đỏ của Đức Mẹ lặp lại ở áo Chúa Cha phía trên và áo các tông đồ phía dưới. Bạn thấy điều đó tạo ra gì?", [
   ("Một đường nối", "Bạn thấy màu đỏ nối ba tầng lại với nhau.", None),
   ("Một tam giác", "Bạn thấy các mảng đỏ thành hình tam giác.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử đi tìm các mảng đỏ một lần nữa nhé.", None),
 ], fb="Một màu lặp lại có thể dẫn mắt qua cả bức tranh.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Đức Mẹ đứng trên đám mây đầy thiên thần nhỏ. Bạn thấy đám mây ấy làm gì?", [
   ("Nâng Người lên", "Bạn thấy mây như nâng Người lên.", None),
   ("Ngăn trời và đất", "Bạn thấy mây ngăn tầng trời với tầng đất.", None),
   ("Như một bệ đỡ", "Bạn thấy mây như bệ đỡ của một bức tượng.", None),
 ], fb="Đám mây là ranh giới giữa trần gian và thiên đàng.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu không có mây và thiên thần, chỉ có Đức Mẹ giữa khoảng trời trống, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Cô đơn hơn", "Bạn thấy Người sẽ cô đơn hơn.", None),
   ("Khó tin hơn", "Bạn thấy việc bay lên sẽ khó tin hơn.", None),
   ("Mạnh mẽ hơn", "Bạn thấy Người sẽ nổi bật hơn.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn các tông đồ dưới mặt đất nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Những cánh tay vươn lên", "Bạn để ý những cánh tay vươn cao.", q("Q2B.2_A")),
   ("Người tông đồ áo đỏ", "Bạn để ý người áo đỏ quay lưng, vươn tay cao nhất.", q("Q2B.2_A")),
   ("Người chắp tay ở giữa", "Bạn để ý ông lão ngồi chắp tay cầu nguyện.", q("Q2B.2_B")),
   ("Những gương mặt trong bóng tối", "Bạn để ý những gương mặt chỉ lộ một phần.", q("Q2B.2_C")),
 ], fb="Các tông đồ là những người chứng kiến, cũng như chúng ta."),
 "Q2B.2_A": Q("Mình đã phóng to các tông đồ trên màn hình rồi đó: họ chen nhau dưới bầu trời xám xanh, người ngước nhìn, người vươn cánh tay lên cao. Bạn thấy họ đang cảm thấy gì?", [
   ("Kinh ngạc", "Bạn thấy họ kinh ngạc.", None),
   ("Muốn níu giữ", "Bạn thấy họ như muốn níu Đức Mẹ lại.", None),
   ("Vui mừng", "Bạn thấy họ vui mừng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn từng cánh tay nhé.", None),
 ], fb="Họ là những người đầu tiên thấy một điều chưa từng có.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Trước đây, các thánh trong tranh Venice thường đứng yên, trầm tư. Ở đây họ cử động dữ dội. Bạn thấy sự khác biệt ấy thế nào?", [
   ("Sống động hơn", "Bạn thấy sống động hơn hẳn.", None),
   ("Gây sốc", "Bạn hiểu vì sao người xem thời ấy có thể bị sốc.", None),
   ("Gần gũi hơn", "Bạn thấy họ giống người thật hơn.", None),
 ], fb="Sự náo động của các tông đồ là nét mới của Titian ở Venice.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi bức tranh có gì mới", "C2")),
 "Q2B.4_A": Q("Nếu bạn đứng giữa các tông đồ lúc ấy, bạn nghĩ mình sẽ làm gì?", [
   ("Vươn tay lên", "Bạn cũng sẽ vươn tay lên.", None),
   ("Quỳ xuống", "Bạn sẽ quỳ xuống.", None),
   ("Đứng lặng nhìn", "Bạn sẽ đứng lặng nhìn.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có lẽ cứ nhìn đã là đủ.", None),
 ], fb="Đặt mình vào đám đông là cách bước vào bức tranh.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Ở giữa, một ông lão ngồi chắp tay cầu nguyện. Bạn thấy ông khác những người xung quanh thế nào?", [
   ("Bình tĩnh hơn", "Bạn thấy ông bình tĩnh hơn.", None),
   ("Tin tưởng hơn", "Bạn thấy ông như đã tin, không cần vươn tay.", None),
   ("Mình không nhìn thấy ông", "Không sao, ông ở trong bóng tối; bạn thử nhìn giữa đám đông, ngay dưới Đức Mẹ nhé.", None),
 ], fb="Ông là thánh Phêrô; người trẻ áo đỏ bên trái ông là thánh Gioan.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi các tông đồ là ai", "C5")),
 "Q2B.3_B": Q("Có đủ mười hai tông đồ, nhưng có người chỉ lộ một mảng mặt. Bạn thấy cách vẽ ấy thế nào?", [
   ("Như một đám đông thật", "Bạn thấy giống đám đông thật.", None),
   ("Hơi rối", "Bạn thấy hơi rối mắt.", None),
   ("Làm nổi vài người", "Bạn thấy nó làm vài người nổi lên.", None),
 ], fb="Đám đông được dựng bằng những mảng sáng tối mạnh.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Nhiều gương mặt tông đồ chìm trong bóng tối, chỉ lóe sáng một phần. Bạn thấy điều đó tạo cảm giác gì?", [
   ("Bí ẩn", "Bạn thấy bí ẩn.", None),
   ("Kịch tính", "Bạn thấy kịch tính như trên sân khấu.", None),
   ("Khó nhìn", "Bạn thấy hơi khó nhìn.", None),
 ], fb="Phải cố nhìn mới gắn được tay chân với từng người.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi so sánh với Raphael", "C10")),
 "Q2B.3_C": Q("Tầng dưới tối, tầng trên rực sáng. Bạn thấy sự chênh lệch ấy nói gì?", [
   ("Đất tối, trời sáng", "Bạn thấy mặt đất tối, thiên đàng sáng.", None),
   ("Kéo mắt lên trên", "Bạn thấy nó kéo mắt lên trên.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn từ dưới lên một lần nữa nhé.", None),
 ], fb="Ánh sáng cũng đi từ dưới lên như câu chuyện.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn đàn thiên thần nhỏ quanh Đức Mẹ nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Em cầm trống lục lạc", "Bạn để ý em bé cầm trống lục lạc bên trái.", q("Q2C.2_A")),
   ("Những em bé bay lượn", "Bạn để ý các em bé chen nhau bay trong mây.", q("Q2C.2_A")),
   ("Những gương mặt lẫn trong mây", "Bạn để ý những gương mặt nhỏ mờ trong mây.", q("Q2C.2_B")),
   ("Hai em bay dưới mây", "Bạn để ý hai thiên thần bay dưới đám mây.", q("Q2C.2_C")),
 ], fb="Thiên thần lấp đầy tầng giữa, quanh Đức Mẹ."),
 "Q2C.2_A": Q("Mình đã phóng to nhóm thiên thần bên trái trên màn hình rồi đó: những em bé chen nhau trong mây, một em cầm trống lục lạc. Bạn thấy các em đang làm gì?", [
   ("Mừng vui", "Bạn thấy các em đang mừng vui.", None),
   ("Đưa Đức Mẹ lên", "Bạn thấy các em như đang nâng Đức Mẹ.", None),
   ("Chơi nhạc", "Bạn thấy các em đang chơi nhạc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn tay các em đang làm gì nhé.", None),
 ], fb="Đàn thiên thần làm cảnh bay lên thành một ngày hội.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Nếu bạn nghe được âm thanh trên đám mây ấy, bạn nghĩ sẽ nghe thấy gì?", [
   ("Tiếng trống lục lạc", "Bạn nghe tiếng trống lục lạc.", None),
   ("Tiếng hát", "Bạn nghe tiếng hát.", None),
   ("Tiếng cười trẻ con", "Bạn nghe tiếng cười trẻ con.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Các thiên thần là trẻ con, còn các tông đồ là người lớn. Bạn thấy sự khác biệt ấy làm gì?", [
   ("Thêm niềm vui", "Bạn thấy trẻ con mang lại niềm vui.", None),
   ("Phân biệt trời và đất", "Bạn thấy trẻ con thuộc về trời, người lớn thuộc về đất.", None),
   ("Mình chưa thấy khác", "Chưa thấy cũng không sao, bạn thử so dáng các em với các tông đồ nhé.", None),
 ], fb="Hai tầng có hai kiểu nhân vật rất khác nhau.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Quanh Đức Mẹ, nhiều gương mặt thiên thần mờ dần trong mây sáng. Bạn thấy chúng thế nào?", [
   ("Như tan vào ánh sáng", "Bạn thấy thiên thần như tan vào ánh sáng.", None),
   ("Vô số", "Bạn thấy thiên thần nhiều vô số.", None),
   ("Mình không nhìn thấy", "Không sao, các gương mặt rất mờ; bạn thử nhìn vùng mây sáng sau lưng Đức Mẹ nhé.", None),
 ], fb="Đàn thiên thần hòa vào những đám mây rực ánh sáng trời.", d=q("Q2C.3_B")),
 "Q2C.3_B": Q("Ánh vàng phía trên gợi nền vàng của những bức tranh khảm cũ trong nhà thờ. Bạn thấy ánh sáng ấy thế nào?", [
   ("Ấm áp", "Bạn thấy ánh sáng ấm áp.", None),
   ("Thiêng liêng", "Bạn thấy ánh sáng thiêng liêng.", None),
   ("Chói lóa", "Bạn thấy ánh sáng chói lóa.", None),
 ], fb="Ánh vàng gợi nền vàng của tranh khảm nhà thờ San Marco.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về ánh sáng vàng", "C4")),
 "Q2C.2_C": Q("Dưới đám mây, hai thiên thần bay chúc đầu xuống, như vừa rời đám mây. Bạn nghĩ các em đang đi đâu?", [
   ("Xuống báo tin", "Bạn nghĩ các em bay xuống báo tin cho các tông đồ.", None),
   ("Chơi đùa", "Bạn nghĩ các em đang chơi đùa.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn ngay dưới đám mây, phía trên đầu các tông đồ nhé.", None),
 ], fb="Hai thiên thần nối tầng giữa với tầng dưới.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Giữa tầng thiên thần và tầng tông đồ là một dải trời trống. Bạn thấy khoảng trống ấy làm gì?", [
   ("Tách trời với đất", "Bạn thấy nó tách trời với đất.", None),
   ("Tạo khoảng thở", "Bạn thấy nó cho mắt nghỉ.", None),
   ("Làm Đức Mẹ cao hơn", "Bạn thấy nó làm Đức Mẹ như đã lên rất cao.", None),
 ], fb="Các tầng ngăn cách bởi những khoảng chỉ có ánh sáng.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên tầng trên cùng nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Ông lão bay đến", "Bạn để ý ông lão râu bạc bay ngang.", q("Q2D.2_A")),
   ("Thiên thần cánh sẫm", "Bạn để ý thiên thần áo xanh lá, cánh sẫm bên phải.", q("Q2D.2_A")),
   ("Ánh vàng trên đỉnh", "Bạn để ý vùng ánh sáng vàng rực.", q("Q2D.2_B")),
   ("Đỉnh tròn của tranh", "Bạn để ý bức tranh có đỉnh tròn như vòm cửa.", q("Q2D.2_C")),
 ], fb="Tầng trên cùng là đích đến của Đức Mẹ."),
 "Q2D.2_A": Q("Mình đã phóng to tầng trên cùng rồi đó: ông lão râu bạc bay đến trong áo đỏ; bên phải là thiên thần cánh sẫm, áo xanh lá. Bạn đoán ông lão là ai?", [
   ("Chúa Cha", "Bạn đoán đó là Chúa Cha.", None),
   ("Một vị thánh", "Bạn đoán đó là một vị thánh.", None),
   ("Một nhà tiên tri", "Bạn đoán đó là một nhà tiên tri.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ông bay về phía ai nhé.", None),
 ], fb="Đó là Chúa Cha, đang chờ đón Đức Mẹ.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Thiên thần bên phải cầm một chiếc vương miện, sắp trao để đội lên đầu Đức Mẹ. Biết vậy, bạn thấy cảnh trên cao nói gì?", [
   ("Một lời chào đón", "Bạn thấy trên trời đang chuẩn bị chào đón.", None),
   ("Một phần thưởng", "Bạn thấy vương miện như phần thưởng.", None),
   ("Câu chuyện chưa kết thúc", "Bạn thấy câu chuyện còn tiếp ở trên cao.", None),
 ], fb="Cảnh lên trời và cảnh đội vương miện thường được ghép với nhau.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi ông lão phía trên là ai", "C4")),
 "Q2D.4_A": Q("Nếu phải đặt tên cho tầng trên cùng, bạn chọn tên nào?", [
   ("Đích đến", "Bạn chọn \"đích đến\".", None),
   ("Vòng tay đón", "Bạn chọn \"vòng tay đón\".", None),
   ("Vương miện", "Bạn chọn \"vương miện\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Vùng ánh vàng rực ở đỉnh tranh như bao trọn Đức Mẹ. Bạn thấy nó khác bầu trời xám xanh phía dưới thế nào?", [
   ("Như hai thế giới", "Bạn thấy như hai thế giới khác nhau.", None),
   ("Ấm hơn hẳn", "Bạn thấy trên ấm, dưới lạnh.", None),
   ("Như mặt trời", "Bạn thấy vùng vàng như mặt trời.", None),
 ], fb="Bầu trời xám xanh cho biết cảnh dưới đất diễn ra ngoài trời.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Titian bỏ hẳn phong cảnh: không cây, không núi, không nhà. Bạn thấy điều đó làm gì cho bức tranh?", [
   ("Tập trung vào con người", "Bạn thấy mắt chỉ còn nhìn con người.", None),
   ("Làm cảnh như ngoài thời gian", "Bạn thấy cảnh như không thuộc nơi nào.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử tìm một cái cây trong tranh nhé.", None),
 ], fb="Bỏ phong cảnh là một điều phá lệ của Titian.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi về bố cục ba tầng", "C4")),
 "Q2D.2_C": Q("Bức tranh có đỉnh tròn, nằm trong một khung đá lớn. Bạn đoán vì sao lại có đỉnh tròn?", [
   ("Cho khớp với kiến trúc", "Bạn đoán để khớp với nhà thờ.", None),
   ("Cho ánh sáng tròn trịa", "Bạn đoán để vùng sáng thành vòng tròn.", None),
   ("Chỉ để trang trí", "Bạn đoán chỉ cho đẹp.", None),
 ], fb="Đỉnh tròn khớp với vòm cửa của bức bình phong đá trong nhà thờ.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi vì sao tranh có đỉnh tròn", "C6")),
 "Q2D.3_C": Q("Nhìn từ cuối nhà thờ, bức tranh lọt khít trong vòm cửa đá phía trước. Bạn thấy đó là cách xem tranh thế nào?", [
   ("Như qua một khung cửa", "Bạn thấy như nhìn qua một khung cửa vào thiên đàng.", None),
   ("Xa xôi", "Bạn thấy hơi xa xôi.", None),
   ("Rất được tính toán", "Bạn thấy mọi thứ đã được tính trước.", None),
 ], fb="Bức tranh được làm cho đúng chỗ đứng của nó.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy bức tranh chia làm mấy tầng?", [
   ("Ba tầng", "Bạn thấy ba tầng: đất, mây, trời.", None),
   ("Hai tầng", "Bạn thấy hai tầng: dưới tối, trên sáng.", None),
   ("Một khối liền", "Bạn thấy tất cả liền một khối.", None),
   ("Mình không chắc", "Không sao, bạn thử tìm những khoảng chỉ có ánh sáng nhé.", None),
 ], fb="Nhân vật xếp thành ba tầng, ngăn bởi những khoảng sáng.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục", "C4")),
 "Q2E.2": Q("Ba mảng đỏ, ở áo tông đồ, áo Đức Mẹ và áo Chúa Cha, nối với nhau. Bạn thấy chúng dẫn mắt đi thế nào?", [
   ("Từ dưới lên trên", "Bạn thấy mắt đi từ dưới lên trên.", None),
   ("Theo đường zíc zắc", "Bạn thấy mắt đi zíc zắc.", None),
   ("Về giữa", "Bạn thấy mắt bị kéo về Đức Mẹ.", None),
 ], fb="Màu đỏ là sợi chỉ xuyên qua ba tầng.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che nửa trên, chỉ nhìn các tông đồ. Bạn thấy bức tranh giống gì?", [
   ("Một đám đông hoảng hốt", "Bạn thấy một đám đông hoảng hốt không rõ vì sao.", None),
   ("Một cảnh cầu nguyện", "Bạn thấy một cảnh cầu nguyện.", None),
   ("Thiếu câu trả lời", "Bạn thấy thiếu điều họ đang nhìn.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Tách một phần ra giúp thấy các tầng cần nhau thế nào.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Vùng vàng sau Đức Mẹ", "Bạn thấy vùng vàng sau lưng Đức Mẹ sáng nhất.", q("Q2E.3_A")),
   ("Dải trời xám xanh", "Bạn thấy dải trời trên đầu các tông đồ.", q("Q2E.3_C")),
   ("Áo đỏ của Đức Mẹ", "Bạn thấy màu đỏ rực nhất.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng đi từ dưới tối lên trên sáng.", _light_entry=True),
 "Q2E.3_A": Q("Vùng sáng vàng tròn như vầng hào quang sau lưng Đức Mẹ. Bạn thấy nó tạo cảm giác gì?", [
   ("Siêu thoát", "Bạn thấy cảm giác siêu thoát.", None),
   ("Ấm áp", "Bạn thấy ấm áp như được đón về nhà.", None),
   ("Chói lọi", "Bạn thấy chói lọi như mặt trời.", None),
 ], fb="Đỉnh tròn của tranh giúp vùng sáng khép thành vòng tròn.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Đỏ rực, xanh đậm, vàng óng, nâu tối. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Mạnh mẽ", "Bạn thấy màu sắc mạnh mẽ.", None),
   ("Ấm áp", "Bạn thấy tổng thể ấm áp.", None),
   ("Đỏ là chính", "Bạn thấy màu đỏ dẫn dắt.", None),
 ], fb="Với Titian, màu sắc chính là chất liệu tạo nên hình.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu sắc, so sánh với Raphael", "C10")),
 "Q2E.3_C": Q("Dải trời xám xanh trên đầu các tông đồ cho biết họ ở ngoài trời. Bạn thấy dải trời ấy khác ánh vàng thế nào?", [
   ("Lạnh hơn", "Bạn thấy trời dưới lạnh hơn.", None),
   ("Thật hơn", "Bạn thấy trời dưới giống trời thật hơn.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so dải trời với vùng vàng phía trên nhé.", None),
 ], fb="Trời thật ở dưới, ánh sáng thiên đàng ở trên.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to chân tranh trên màn hình rồi đó: dưới vạt áo của một tông đồ, trên phiến đá tối là dòng chữ TITIANUS. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Chữ ký của họa sĩ", "Bạn thấy đó là cách Titian ký tên.", None),
   ("Một chiếc quan tài", "Bạn thấy phiến đá như một chiếc quan tài.", None),
   ("Rất kín đáo", "Bạn thấy chữ ký giấu kín trong bóng tối.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn ngay chân tranh, giữa hai bàn chân tông đồ nhé.", None),
 ], fb="Chữ ký nằm trên chiếc quan tài đá, ngay dưới thánh Phêrô.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi chữ ký của Titian", "C5")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đức Mẹ giang tay lên trên, các tông đồ vươn tay theo. Bạn thấy hai cử chỉ ấy giống nhau thế nào?",
   "Nếu các tông đồ đứng yên cầu nguyện, bạn nghĩ Đức Mẹ còn như đang bay lên không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Đức Mẹ ngước lên, Chúa Cha nhìn xuống. Bạn thấy hai ánh nhìn ấy gặp nhau thế nào?",
   "Nếu không có tầng trên cùng, bạn có biết Đức Mẹ đang bay về đâu không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Tông đồ là người lớn nặng nề, thiên thần là trẻ con nhẹ bẫng. Bạn thấy sự khác biệt ấy nói gì về đất và trời?",
   "Nếu các thiên thần bay xuống đứng cạnh tông đồ, bạn nghĩ ranh giới ấy còn không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Tầng tông đồ tối, đông, nặng; tầng trên sáng, thoáng. Bạn thấy bố cục ấy kéo mắt đi đâu?",
   "Nếu tầng dưới sáng bằng tầng trên, bạn nghĩ cảm giác bay lên còn mạnh không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Thiên thần quanh Đức Mẹ, thiên thần cạnh Chúa Cha. Bạn thấy họ dẫn đường cho Người thế nào?",
   "Nếu không có thiên thần nào, bạn nghĩ thiên đàng còn ấm áp như vậy không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Đỉnh tròn của tranh khép vùng sáng vàng thành vòng tròn. Bạn thấy hình tròn ấy gợi gì?",
   "Nếu bức tranh vuông góc, bạn nghĩ các góc trên sẽ phải lấp bằng gì?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Kinh ngạc", "Bạn thấy sự kinh ngạc trước một phép màu.", q("Q3A.2_A")),
   ("Hân hoan", "Bạn thấy niềm hân hoan.", q("Q3A.2_B")),
   ("Hồi hộp", "Bạn thấy sự hồi hộp, náo động.", q("Q3A.2_C")),
   ("Bình an", "Bạn thấy sự bình an ở trên cao.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy dưới náo động, trên bình an, giữa kinh ngạc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sau cả hành trình, bạn thấy sự kinh ngạc ấy thuộc về ai nhiều nhất?", [
   ("Ở các tông đồ", "Bạn thấy nó ở các tông đồ.", None),
   ("Ở Đức Mẹ", "Bạn thấy nó ở chính Đức Mẹ.", None),
   ("Ở chính mình", "Bạn thấy chính mình cũng kinh ngạc.", None),
 ], fb="Sự kinh ngạc lan từ nhân vật sang người xem.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Niềm hân hoan ấy làm bạn cảm thấy thế nào?", [
   ("Nhẹ nhõm", "Bạn thấy nhẹ nhõm.", None),
   ("Phấn chấn", "Bạn thấy phấn chấn.", None),
   ("Xúc động", "Bạn thấy xúc động.", None),
 ], fb="Bức tranh cho thấy một kết thúc rực rỡ.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm niềm hân hoan rõ hơn. Đó là chi tiết nào?", [
   ("Trống lục lạc", "Bạn chọn em thiên thần cầm trống.", q("Q3A.4")),
   ("Vương miện", "Bạn chọn chiếc vương miện chờ sẵn.", q("Q3A.4")),
   ("Đường bay từ đất lên trời", "Bạn chọn cả đường bay lên; mình cùng nghĩ thêm về hành trình ấy nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự hồi hộp hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở những cánh tay", "Bạn thấy nó ở những cánh tay vươn lên.", None),
   ("Ở sáng tối", "Bạn thấy nó ở những mảng sáng tối mạnh.", None),
   ("Ở áo choàng bay", "Bạn thấy nó ở tấm áo choàng cuộn.", None),
 ], fb="Sự náo động là nét mới của Titian ở Venice.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự bình an đến từ đâu, theo bạn?", [
   ("Từ ánh vàng", "Bạn thấy nó từ ánh vàng trên cao.", None),
   ("Từ ánh mắt Đức Mẹ", "Bạn thấy nó từ ánh mắt Đức Mẹ.", None),
   ("Từ ông lão chắp tay", "Bạn thấy nó từ thánh Phêrô cầu nguyện.", None),
 ], fb="Giữa náo động vẫn có những điểm lặng.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ dưới lên trên, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ náo động đến bình an", "Bạn thấy từ náo động đến bình an.", None),
   ("Từ tối đến sáng", "Bạn thấy từ tối đến sáng.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ dưới lên một lần nữa nhé.", None),
 ], fb="Đọc tranh từ dưới lên là đi theo Đức Mẹ.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay về giữa tranh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đứng trong nhà thờ.", b("BRANCH_3B")),
   ("Từ mặt đất lên trời", "Bạn chọn nghĩ về hành trình qua ba tầng.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh bàn thờ có thể giúp người ta cầu nguyện, cũng có thể làm họ kinh ngạc. Theo bạn, bức tranh này làm gì?", [
   ("Giúp cầu nguyện", "Bạn thấy bức tranh giúp người ta cầu nguyện.", None),
   ("Làm người ta kinh ngạc", "Bạn thấy bức tranh làm người ta sững sờ.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể làm nhiều điều cùng lúc.", None),
 ], fb="Ban đầu có người chê, rồi dần dần người ta kinh ngạc trước phong cách mới.", d=q("Q3A.6"),
    **trig("Người dùng hỏi người ta phản ứng thế nào", "C8")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy cảnh bay lên.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đức tin sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý Đức Mẹ, người để ý tông đồ, người để ý thiên thần.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Trong nhà thờ, bạn đứng rất xa, cuối gian giữa, nhìn bức tranh qua một vòm cửa đá. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một tông đồ", "Bạn thấy mình như đứng cùng các tông đồ, ngước lên.", q("Q3B.2_A")),
   ("Như người hành hương", "Bạn thấy mình như người hành hương đi từ xa tới.", q("Q3B.2_B")),
   ("Như người đứng ngoài", "Bạn thấy mình đứng ngoài, xem một cảnh lớn.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn đứng cùng các tông đồ, bạn muốn làm gì?", [
   ("Vươn tay lên", "Bạn muốn vươn tay lên.", None),
   ("Gọi theo", "Bạn muốn gọi theo Đức Mẹ.", None),
   ("Im lặng", "Bạn muốn im lặng nhìn.", None),
 ], fb="Các tông đồ đứng ở tầng gần người xem nhất.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Các tu sĩ từng thắc mắc vì sao nhân vật lớn thế; Titian nói phải lớn để nhìn rõ từ xa. Bạn thấy ông đúng không?", [
   ("Đúng", "Bạn thấy ông tính đúng.", None),
   ("Hơi to quá", "Bạn thấy nhìn gần thì hơi to.", None),
   ("Mình không chắc", "Không chắc cũng không sao, có lẽ phải đứng trong nhà thờ mới biết.", None),
 ], fb="Bức tranh được vẽ ngay tại nhà thờ, để nhìn đúng từ chỗ giáo dân đứng.", d=q("Q3B.5"),
    **trig("Người dùng hỏi vì sao nhân vật lớn", "C7")),
 "Q3B.2_C": Q("Nhìn từ cuối nhà thờ, bức tranh lọt khít trong vòm cửa đá, dù trông rất nhỏ. Bạn thấy cách nhìn ấy thế nào?", [
   ("Như nhìn vào thiên đàng", "Bạn thấy như nhìn qua cửa vào thiên đàng.", None),
   ("Hơi tiếc vì xa", "Bạn tiếc vì không đến gần được.", None),
   ("Đẹp vì được tính toán", "Bạn thấy đẹp vì mọi thứ khớp nhau.", None),
 ], fb="Đỉnh tròn của tranh khớp với vòm bình phong đá.", d=q("Q3B.5"),
    **trig("Người dùng hỏi nhìn tranh từ đâu", "C6")),
 "Q3B.2_D": Q("Mình thử tưởng tượng một em thiên thần nhỏ ngoái xuống nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Nhìn lên đây", "Bạn nghe em gọi \"nhìn lên đây\".", None),
   ("Lên cùng không", "Bạn nghe em rủ \"lên cùng không\".", None),
   ("Mình không đoán được", "Một em thiên thần mải vui thì khó đoán lời, có lẽ em để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh treo trong một phòng nhỏ, bạn đứng sát trước nó. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Quá to", "Bạn thấy nhân vật sẽ quá to.", None),
   ("Mất cảm giác xa vời", "Bạn thấy thiên đàng sẽ không còn xa vời.", None),
   ("Thấy rõ chi tiết hơn", "Bạn thấy sẽ nhìn rõ hơn.", None),
 ], fb="Tưởng tượng một chỗ đứng khác giúp thấy chỗ đứng thật được tính kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Đi từ dưới lên, mắt bạn qua ba tầng: đất, mây, trời. Bạn thấy hành trình ấy giống gì?", [
   ("Một chiếc thang", "Bạn thấy giống một chiếc thang lên trời.", q("Q3C.2_A")),
   ("Một cuộc chia tay", "Bạn thấy giống một cuộc chia tay.", q("Q3C.2_B")),
   ("Một ngọn lửa bốc lên", "Bạn thấy giống ngọn lửa bốc lên.", q("Q3C.2_C")),
 ], fb="Bố cục ba tầng dẫn mắt người xem đi theo Đức Mẹ.",
    **trig("Người dùng hỏi về bố cục", "C4")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn chuyển từ một chặng đời sang chặng khác, như tốt nghiệp hay chuyển nhà. Khoảnh khắc ấy có giống một tầng chuyển sang tầng khác không?", [
   ("Có, cũng như vậy", "Bạn nhận ra những bước chuyển lớn đều có lúc lơ lửng ở giữa.", None),
   ("Không, nó nhẹ nhàng hơn", "Bạn thấy bước chuyển của mình nhẹ nhàng hơn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Các tông đồ ở lại mặt đất, Đức Mẹ đi lên. Bạn thấy họ buồn hay vui?", [
   ("Buồn vì chia xa", "Bạn thấy họ buồn vì chia xa.", None),
   ("Vui vì phép màu", "Bạn thấy họ vui trước phép màu.", None),
   ("Cả hai", "Bạn thấy họ vừa buồn vừa vui.", None),
 ], fb="Một khoảnh khắc có thể chứa cả chia xa lẫn niềm vui.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Bức tranh được so với bức 'Chúa Hiển Dung' của Raphael: một nhân vật lơ lửng, đám đông bên dưới. Bạn nghĩ hai họa sĩ có đang thi với nhau không?", [
   ("Có", "Bạn nghĩ họ đang thi tài.", None),
   ("Không, chỉ tình cờ", "Bạn nghĩ đó là tình cờ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, hai bức vẽ cùng thời và thường được đặt cạnh nhau.", None),
 ], fb="Với Raphael hình khối là chính; với Titian, sáng tối và màu sắc tạo nên hình.", d=q("Q3C.6"),
    **trig("Người dùng hỏi so sánh với Raphael", "C10")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như một hành trình từ mặt đất lên trời. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một hành trình qua ba tầng. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nhìn theo ba tầng, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó cảm động hơn", "Bạn thấy bức tranh cảm động hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại ông lão bay đến", "Bạn muốn nhìn lại tầng trên cùng, mình cùng ngẩng lên nhé.", b("BRANCH_2D")),
 ], fb="Đi qua cả hành trình thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, ở đâu?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Cảnh này là gì?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Ba tầng và ánh vàng?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Các tông đồ và chữ ký?", "", q("Q3D.2_D"), {"context": ["C5"]}),
   ("Vẽ thế nào, trên gì?", "", q("Q3D.2_E"), {"context": ["C6", "C7"]}),
   ("Ngày ra mắt và về sau?", "", q("Q3D.2_F"), {"context": ["C8", "C9"]}),
   ("So với Raphael?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh vẫn đứng đúng nơi được làm ra, trên bàn thờ chính nhà thờ Frari, hơn năm trăm năm. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, muốn đến tận nơi xem", "Bạn muốn đến tận Venice xem.", S4),
   ("Có, thấy nó gắn với nơi chốn", "Bạn thấy bức tranh gắn liền với ngôi nhà thờ.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Một bức tranh ở đúng chỗ của nó kể được nhiều hơn."),
 "Q3D.2_B": Q("Đức Mẹ được đưa lên trời cả hồn lẫn xác; mãi đến năm 1950 điều này mới thành tín điều. Bạn có muốn nhìn lại Đức Mẹ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Đức Mẹ nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Ba tầng ngăn bởi ánh sáng; ánh vàng gợi tranh khảm nhà thờ San Marco. Bạn có muốn nhìn lại tầng trên cùng không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ngẩng lên tầng trên nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Ánh sáng cũng là một phần của câu chuyện."),
 "Q3D.2_D": Q("Thánh Phêrô ngồi chắp tay ở giữa, thánh Gioan áo đỏ bên trái; chữ ký TITIANUS ở ngay dưới. Bạn có muốn nhìn lại các tông đồ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về các tông đồ nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Trong đám đông vẫn có những người được chọn để nhận ra."),
 "Q3D.2_E": Q("Tranh vẽ ngay trong nhà thờ, trên hơn hai chục tấm ván gỗ, nhân vật lớn để nhìn rõ từ xa. Bạn thấy điều gì đáng phục nhất?", [
   ("Kích thước", "Bạn phục kích thước khổng lồ.", S4),
   ("Tính toán chỗ đứng", "Bạn phục cách tính chỗ đứng của người xem.", S4),
   ("Chất liệu gỗ", "Bạn phục việc ghép hơn hai chục tấm ván gỗ.", S4),
 ], fb="Bức tranh là cả một công trình."),
 "Q3D.2_F": Q("Ban đầu có người chê, sau Canova gọi nó là bức tranh vĩ đại nhất thế giới. Bạn thấy vì sao cách nhìn lại đổi nhiều như vậy?", [
   ("Vì cái mới cần thời gian", "Bạn thấy cái mới luôn cần thời gian.", None),
   ("Vì người xem thay đổi", "Bạn thấy người xem thay đổi theo thời gian.", None),
   ("Mình không chắc", "Không chắc cũng không sao, câu chuyện của bức tranh chính là câu trả lời mở.", None),
 ], fb="Một kiệt tác đôi khi bắt đầu bằng sự bối rối.", d=S4),
 "Q3D.2_G": Q("Với Raphael, hình khối là chính; với Titian, sáng tối và màu tạo nên hình. Theo bạn, điều gì làm bức tranh này đáng nhớ nhất?", [
   ("Ánh sáng", "Bạn thấy ánh sáng.", S4),
   ("Chuyển động", "Bạn thấy chuyển động.", S4),
   ("Màu đỏ", "Bạn thấy màu đỏ.", S4),
 ], fb="Bức tranh kết hợp ánh sáng, chuyển động và màu sắc."),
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
   ("Qua mắt thánh Phêrô", "Bạn nhìn từ thánh Phêrô: chắp tay cầu nguyện giữa đám đông náo động.", None),
   ("Qua mắt một thiên thần", "Bạn nhìn từ một thiên thần: nâng Đức Mẹ lên giữa tiếng nhạc.", None),
   ("Qua mắt một tu sĩ", "Bạn nhìn từ một tu sĩ: lo lắng vì nhân vật quá to.", None),
   ("Qua mắt Titian", "Bạn nhìn từ Titian: bức tranh nhà thờ lớn đầu tiên của mình ở Venice.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước cảnh bay lên ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Đức Mẹ áo đỏ, áo choàng xanh, giang tay bay lên trên mây.",
  "Bạn đã để ý các tông đồ chen nhau dưới đất, người vươn tay, người chắp tay cầu nguyện.",
  "Bạn nhớ đàn thiên thần nhỏ quanh Đức Mẹ, có em cầm trống lục lạc.",
  "Bạn đã ngẩng lên Chúa Cha bay đến trong ánh vàng, bên thiên thần cầm vương miện.",
  "Bạn nhớ ba tầng nối đất với trời, và chữ ký TITIANUS kín đáo ở chân tranh.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
