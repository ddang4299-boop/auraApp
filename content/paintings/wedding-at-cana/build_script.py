"""Kịch bản Socratic: Tiệc cưới Cana (Paolo Veronese). Chạy: python content/paintings/wedding-at-cana/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Wedding at Cana (Veronese)"
BRIEF = {
 "title_vi": "Tiệc cưới Cana", "artist_vi": "Paolo Veronese", "painting_type": "figure",
 "figure_terms": "Chúa Giêsu, khách dự tiệc và người hầu",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Chúa Giêsu giữa bàn tiệc", "short": "Chúa Giêsu",
   "keywords": ["chúa giêsu", "đức mẹ", "hào quang", "giữa bàn", "chỗ danh dự", "nhìn thẳng"]},
  {"id": "BRANCH_2B", "title": "Ban nhạc", "short": "Ban nhạc",
   "keywords": ["nhạc công", "ban nhạc", "cây đàn", "áo trắng", "đồng hồ cát", "chơi nhạc"]},
  {"id": "BRANCH_2C", "title": "Phép lạ rượu", "short": "Rót rượu",
   "keywords": ["rót rượu", "bình đá", "người hầu", "ly rượu", "rượu đỏ", "phép lạ"]},
  {"id": "BRANCH_2D", "title": "Ban công và kiến trúc", "short": "Ban công",
   "keywords": ["ban công", "xẻ thịt", "con cừu", "ngọn tháp", "hàng cột", "lan can"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "niềm vui yến tiệc và một điểm lặng ở giữa"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "các tu sĩ ngồi ăn bên dưới, ngước nhìn bức tranh"},
                 "BRANCH_3C": {"title": "Thiêng liêng giữa đời thường", "focus": "phép lạ lặng lẽ giữa một bữa tiệc xa hoa"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, cho ai, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "san giorgio", "palladio", "lớn nhất"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, cho ai, bức tranh ở đâu",
   "content": "Ngày 6 tháng 6 năm 1562, các tu sĩ dòng Biển Đức ở tu viện San Giorgio Maggiore, Venice, đặt Paolo Veronese vẽ bức tranh cho bức tường cuối phòng ăn mới do kiến trúc sư Andrea Palladio thiết kế. Tranh cao 6,77 m, rộng 9,94 m, hoàn thành tháng 9 năm 1563. Rộng hơn 67 mét vuông, đây là bức tranh lớn nhất trong bộ sưu tập hội họa của Louvre."},
  {"code": "C2", "topic": "Hợp đồng với các tu sĩ", "source": W, "keywords": ["hợp đồng", "324 ducat", "thùng rượu", "ultramarine", "benedetto"],
   "trigger_condition": "Hỏi về hợp đồng, Veronese được trả gì",
   "content": "Theo hợp đồng, Veronese được trả 324 ducat, được lo ăn ở, được một thùng rượu và được ăn trong phòng ăn của tu viện. Các tu sĩ yêu cầu vẽ 'tiệc cưới có phép lạ của Chúa ở Cana', với càng nhiều người càng tốt, và dùng màu tốt nhất, nhất là xanh ultramarine làm từ đá lapis lazuli. Em trai ông, Benedetto Caliari, phụ giúp."},
  {"code": "C3", "topic": "Phép lạ ở Cana", "source": W, "keywords": ["phép lạ", "nước thành rượu", "phúc âm gioan", "câu chuyện"],
   "trigger_condition": "Hỏi phép lạ ở Cana là gì",
   "content": "Bức tranh kể câu chuyện trong Phúc Âm Gioan (2:1–11): tại một tiệc cưới ở Cana, Chúa Giêsu biến nước thành rượu đỏ. Veronese đặt phép lạ vào khung cảnh những bữa tiệc xa hoa đầy món ăn và âm nhạc của Venice thế kỷ 16, nơi cái thiêng nằm giữa đời thường."},
  {"code": "C4", "topic": "Ban nhạc của các họa sĩ", "source": W, "certainty": "contested", "keywords": ["nhạc công", "veronese tự vẽ", "titian", "tintoretto", "bassano", "aretino"],
   "trigger_condition": "Hỏi những người nhạc công là ai",
   "content": "Theo truyền thuyết từ thế kỷ 17, Veronese tự vẽ mình là người nhạc công áo trắng kéo đàn viola. Quanh ông là các họa sĩ lớn của Venice: Jacopo Bassano thổi kèn, Tintoretto cũng kéo viola, và Titian áo đỏ chơi đàn bass lớn. Bên cạnh, nhà thơ Pietro Aretino đứng ngắm ly rượu đỏ mới."},
  {"code": "C5", "topic": "Những vị khách nổi tiếng", "source": W, "certainty": "contested", "keywords": ["khách mời", "vua pháp", "hoàng đế", "sultan", "trang phục phương đông"],
   "trigger_condition": "Hỏi khách dự tiệc là ai",
   "content": "Theo truyền thống, trong số khách có những nhân vật lịch sử như vua Pháp François I, hoàng hậu Eleanor của Áo, nữ hoàng Mary I của Anh, sultan Suleiman Đại đế của Ottoman và hoàng đế Charles V, cùng nữ thi sĩ Vittoria Colonna. Họ mặc trang phục lộng lẫy kiểu phương Tây và kiểu phương Đông 'alla turca' thịnh hành thời Phục Hưng. Nửa dưới tranh có khoảng 130 người."},
  {"code": "C6", "topic": "Đổi chỗ khách và chủ", "source": W, "keywords": ["đổi chỗ", "cô dâu", "chú rể", "quản gia", "con vẹt", "chỗ danh dự"],
   "trigger_condition": "Hỏi cô dâu chú rể ngồi ở đâu",
   "content": "Trong tiệc cưới này, khách thánh và chủ nhà đổi chỗ cho nhau: Chúa Giêsu, Đức Mẹ và các tông đồ ngồi ở chỗ danh dự giữa bàn, còn cô dâu chú rể ngồi như khách ở đầu bàn. Ở góc trái, người quản gia áo xanh lá trông một cậu bé người hầu da đen đưa ly rượu đỏ mới cho chú rể; ở mép bàn, một người lùn ôm con vẹt xanh."},
  {"code": "C7", "topic": "Con cừu và đồng hồ cát", "source": W, "keywords": ["con cừu", "xẻ thịt", "đồng hồ cát", "hy sinh", "món tráng miệng"],
   "trigger_condition": "Hỏi người trên ban công làm gì, ý nghĩa biểu tượng",
   "content": "Ngay phía trên Chúa Giêsu, trên ban công, một người đang xẻ thịt cừu, báo trước sự hy sinh của Người như 'Chiên Thiên Chúa'. Ngay dưới Người, trước ban nhạc vui tươi, là một chiếc đồng hồ cát, nhắc sự phù du của niềm vui trần thế. Bếp vẫn đang nướng thịt nhưng khách đã ăn tráng miệng, cho thấy những con vật mang ý nghĩa biểu tượng, không phải để ăn."},
  {"code": "C8", "topic": "Nhìn từ dưới lên", "source": W, "keywords": ["nhìn từ dưới", "phòng ăn", "viện phụ", "phối cảnh", "kiến trúc"],
   "trigger_condition": "Hỏi tranh được treo thế nào, nhìn từ đâu",
   "content": "Mép dưới bức tranh cách sàn phòng ăn 2,5 m, ngay sau và trên chỗ ngồi của viện phụ, nên tranh được vẽ để nhìn từ dưới lên. Tranh chiếm trọn bức tường cuối, và tài vẽ phối cảnh, kiến trúc của Veronese khiến người xem thấy nó như phần kéo dài của chính phòng ăn Palladio."},
  {"code": "C9", "topic": "Bị lấy đi và không trở về", "source": W, "keywords": ["napoléon", "1797", "chiến lợi phẩm", "canova", "bản sao", "factum arte"],
   "trigger_condition": "Hỏi vì sao tranh ở Louvre",
   "content": "Sau 235 năm trong tu viện, ngày 11 tháng 9 năm 1797, binh lính của Napoléon lấy bức tranh làm chiến lợi phẩm, cắt ngang tấm vải, cuộn lại để chở về Paris. Năm 1815, giám đốc bảo tàng Vivant Denon viện cớ sai rằng tranh quá mong manh, nên nó không được trả lại; Venice nhận thay một bức của Charles Le Brun. Năm 2007, một bản sao kỹ thuật số đúng kích thước được treo lại trong phòng ăn ở Venice."},
  {"code": "C10", "topic": "Cuộc trùng tu gây tranh cãi", "source": W, "keywords": ["trùng tu", "1989", "áo xanh lá", "tranh cãi", "tai nạn", "rách"],
   "trigger_condition": "Hỏi về việc trùng tu bức tranh",
   "content": "Năm 1989, Louvre bắt đầu trùng tu bức tranh, gây tranh cãi lớn. Gây tranh cãi nhất là việc bỏ lớp sơn đỏ nâu phủ trên áo người quản gia, làm lộ màu xanh lá ban đầu; nhóm phản đối cho rằng chính Veronese đã đổi màu. Năm 1992, tranh bị nước mưa rỉ vào, rồi hai ngày sau khung đỡ sập khi đang nâng tranh, làm rách năm chỗ, may chỉ ở phần kiến trúc và nền."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Phép lạ ở Cana là gì?",
                     "Người nhạc công áo trắng là ai?", "Vì sao tranh lại ở Louvre?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: bàn tiệc dài chật kín khách, hàng cột đá, bầu trời xanh, ban nhạc phía trước, Chúa Giêsu ở chính giữa. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Náo nhiệt", "Bạn cảm được sự náo nhiệt của một bữa tiệc đông người.", q("Q1.1_A")),
   ("Xa hoa", "Bạn thấy sự xa hoa của lụa là, vàng bạc.", q("Q1.1_B")),
   ("Choáng ngợp", "Bạn thấy choáng ngợp vì quá nhiều người, nhiều thứ.", q("Q1.1_C")),
   ("Rực rỡ", "Bạn thấy màu sắc rực rỡ khắp nơi.", q("Q1.1_D")),
   ("Vui tươi", "Bạn thấy không khí vui tươi, có cả âm nhạc.", q("Q1.1_E")),
   ("Hùng vĩ", "Bạn thấy sự hùng vĩ của kiến trúc và bầu trời.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự náo nhiệt ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Những cây đàn", "Bạn thấy náo nhiệt ở ban nhạc đang chơi.", b("BRANCH_2B")),
   ("Người hầu áo vàng", "Bạn thấy náo nhiệt ở những người hầu bận rộn.", b("BRANCH_2C")),
   ("Người giơ dao", "Bạn thấy cả trên ban công cũng đang bận rộn.", b("BRANCH_2D")),
   ("Bàn tiệc chữ U", "Bạn thấy bàn tiệc kín người từ đầu đến cuối.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm xem bữa tiệc ấy được dựng nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự xa hoa hiện rõ nhất ở đâu, theo bạn?", [
   ("Chiếc bình đá chạm", "Bạn thấy xa hoa ở chiếc bình đá chạm khắc.", b("BRANCH_2C")),
   ("Hàng cột đá", "Bạn thấy xa hoa ở hàng cột cẩm thạch.", b("BRANCH_2D")),
   ("Áo lụa người áo trắng", "Bạn thấy xa hoa ở lớp lụa của ban nhạc.", b("BRANCH_2B")),
   ("Áo gấm và khăn xếp", "Bạn thấy trang phục lộng lẫy của khách.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần những thứ xa hoa ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Khi choáng ngợp, mắt thường tìm một điểm để bám vào. Mắt bạn dừng ở đâu?", [
   ("Vầng hào quang", "Mắt bạn dừng ở vầng hào quang giữa tranh.", b("BRANCH_2A")),
   ("Những cây đàn", "Mắt bạn dừng ở ban nhạc phía trước.", b("BRANCH_2B")),
   ("Ngọn tháp xa", "Mắt bạn dừng ở ngọn tháp trên nền trời.", b("BRANCH_2D")),
   ("Đường kẻ lan can", "Mắt bạn chạy theo dải lan can ngang tranh.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm trật tự giữa đám đông nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Màu sắc rực rỡ ấy nằm ở đâu rõ nhất với bạn?", [
   ("Áo đỏ choàng xanh", "Bạn thấy màu áo của Chúa Giêsu.", b("BRANCH_2A")),
   ("Người hầu áo vàng", "Bạn thấy màu vàng của người rót rượu.", b("BRANCH_2C")),
   ("Bầu trời xanh trên cao", "Bạn thấy bầu trời xanh với mây trắng.", b("BRANCH_2D")),
   ("Áo gấm và khăn xếp", "Bạn thấy đủ màu áo của khách.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem những màu ấy được dùng ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Không khí vui tươi đến từ đâu, theo bạn?", [
   ("Những cây đàn", "Bạn thấy niềm vui từ tiếng nhạc.", b("BRANCH_2B")),
   ("Ly rượu đỏ", "Bạn thấy niềm vui từ rượu đỏ được rót.", b("BRANCH_2C")),
   ("Hai chú chó", "Bạn thấy niềm vui từ hai chú chó dưới sàn.", b("BRANCH_2B")),
   ("Ánh sáng ban ngày", "Bạn thấy niềm vui từ ánh sáng trong trẻo.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo niềm vui ấy nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự hùng vĩ hiện ra ở đâu, theo bạn?", [
   ("Hàng cột đá", "Bạn thấy hùng vĩ ở hàng cột cao.", b("BRANCH_2D")),
   ("Ngọn tháp xa", "Bạn thấy hùng vĩ ở ngọn tháp giữa trời.", b("BRANCH_2D")),
   ("Vầng hào quang", "Bạn thấy hùng vĩ ở nhân vật trung tâm.", b("BRANCH_2A")),
   ("Kích thước bức tranh", "Bạn thấy hùng vĩ ở chính kích thước khổng lồ.", b("BRANCH_2E")),
 ], fb="Mình cùng xem sự hùng vĩ ấy được dựng nên từ đâu nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Chúa Giêsu", "Bạn chọn nhân vật ở chính giữa, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Ban nhạc", "Bạn chọn ban nhạc phía trước, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Rót rượu", "Bạn chọn góc người hầu rót rượu, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Ban công", "Bạn chọn nửa trên với ban công và trời, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn cách hơn trăm người được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn chính giữa bàn tiệc nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Vầng hào quang", "Bạn để ý vầng sáng quanh đầu một người.", q("Q2A.2_A")),
   ("Ánh nhìn thẳng ra", "Bạn để ý người ấy nhìn thẳng ra phía bạn.", q("Q2A.2_A")),
   ("Áo đỏ choàng xanh", "Bạn để ý màu áo đỏ và xanh.", q("Q2A.2_B")),
   ("Người phụ nữ bên cạnh", "Bạn để ý người phụ nữ áo xanh ngồi cạnh.", q("Q2A.2_C")),
 ], fb="Giữa hơn trăm người, chỉ một người nhìn thẳng ra ngoài."),
 "Q2A.2_A": Q("Mình đã phóng to chính giữa bàn tiệc rồi đó: Chúa Giêsu có vầng hào quang, áo đỏ choàng xanh, nhìn thẳng ra; Đức Mẹ áo xanh ngồi bên trái. Ánh nhìn ấy cho bạn cảm giác gì?", [
   ("Lặng lẽ", "Bạn thấy Người lặng lẽ giữa ồn ào.", None),
   ("Như đang nhìn mình", "Bạn thấy như Người đang nhìn chính bạn.", None),
   ("Xa cách", "Bạn thấy Người hơi tách khỏi bữa tiệc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử so ánh mắt Người với những khách khác nhé.", None),
 ], fb="Một ánh nhìn thẳng giữa đám đông nói chuyện là một điểm lặng.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Chúa Giêsu ngồi ở chỗ danh dự giữa bàn, còn cô dâu chú rể ngồi ở đầu bàn. Bạn thấy sự sắp xếp ấy thế nào?", [
   ("Lạ", "Bạn thấy lạ vì chủ nhà lại ngồi ở rìa.", None),
   ("Hợp lý", "Bạn thấy hợp lý vì Người là khách quan trọng nhất.", None),
   ("Có ý nghĩa", "Bạn thấy họa sĩ muốn nói điều gì đó.", None),
 ], fb="Khách thánh và chủ nhà đã đổi chỗ cho nhau.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi cô dâu chú rể ngồi ở đâu", "C6")),
 "Q2A.4_A": Q("Nếu Chúa Giêsu có thể nói một câu với bạn lúc này, bạn nghĩ đó sẽ là câu gì?", [
   ("Hãy nhìn kỹ", "Bạn nghe Người nói \"hãy nhìn kỹ\".", None),
   ("Rượu đã có rồi", "Bạn nghe Người nói \"rượu đã có rồi\".", None),
   ("Đừng quên điều quan trọng", "Bạn nghe Người nhắc đừng quên điều quan trọng.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Áo đỏ choàng xanh của Chúa Giêsu nằm đúng giữa tranh. Bạn thấy màu áo ấy làm gì?", [
   ("Làm Người nổi bật", "Bạn thấy màu áo kéo mắt về Người.", None),
   ("Hòa vào đám đông", "Bạn thấy Người vẫn hòa vào đám đông nhiều màu.", None),
   ("Như màu trời và rượu", "Bạn thấy xanh như trời, đỏ như rượu.", None),
 ], fb="Hợp đồng yêu cầu dùng màu tốt nhất, nhất là xanh ultramarine.", d=q("Q2A.3_B"),
    **trig("Người dùng hỏi về hợp đồng, màu sắc", "C2")),
 "Q2A.3_B": Q("Ngay dưới Chúa Giêsu là ban nhạc, ngay trên Người là ban công. Bạn thấy Người ở vị trí nào trong bức tranh?", [
   ("Trục giữa", "Bạn thấy Người nằm trên trục giữa của tranh.", None),
   ("Giữa trời và đất", "Bạn thấy Người nằm giữa ban công và mặt đất.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử kẻ một đường dọc qua giữa tranh nhé.", None),
 ], fb="Những gì ở ngay trên và dưới Người đều có ý nghĩa.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Đức Mẹ áo xanh ngồi cạnh Chúa Giêsu, hơi nghiêng người. Bạn đoán bà đang nghĩ gì?", [
   ("Lo rượu sắp hết", "Bạn đoán bà lo tiệc hết rượu.", None),
   ("Chờ đợi điều gì", "Bạn đoán bà đang chờ một điều sắp xảy ra.", None),
   ("Chỉ đang dự tiệc", "Bạn đoán bà chỉ đang dự tiệc.", None),
 ], fb="Trong truyện, chính Đức Mẹ báo cho Chúa Giêsu rằng tiệc đã hết rượu.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi phép lạ ở Cana là gì", "C3")),
 "Q2A.3_C": Q("Phép lạ đầu tiên của Chúa Giêsu diễn ra giữa một bữa tiệc cưới, không phải trong đền thờ. Bạn thấy điều đó nói gì?", [
   ("Cái thiêng ở giữa đời thường", "Bạn thấy cái thiêng có thể ở ngay trong đời thường.", None),
   ("Niềm vui cũng quan trọng", "Bạn thấy niềm vui con người cũng đáng được chăm lo.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại cả bàn tiệc nhé.", None),
 ], fb="Veronese đặt phép lạ vào giữa một bữa tiệc Venice xa hoa.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn ban nhạc phía trước nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người áo trắng", "Bạn để ý người áo trắng kéo đàn.", q("Q2B.2_A")),
   ("Những cây đàn", "Bạn để ý những cây đàn đủ cỡ.", q("Q2B.2_A")),
   ("Cây đàn bass lớn", "Bạn để ý người áo đỏ ôm cây đàn lớn.", q("Q2B.2_B")),
   ("Chiếc đồng hồ cát", "Bạn để ý vật nhỏ tối màu trên bàn trước ban nhạc.", q("Q2B.2_C")),
 ], fb="Ban nhạc ngồi đúng chính giữa, ngay dưới Chúa Giêsu."),
 "Q2B.2_A": Q("Mình đã phóng to ban nhạc rồi đó: người áo trắng kéo đàn viola, những người khác chơi đàn, người áo đỏ ôm cây đàn bass lớn, một chú chó nằm dưới chân. Bạn thấy họ đang chơi nhạc thế nào?", [
   ("Say sưa", "Bạn thấy họ chơi say sưa.", None),
   ("Tập trung", "Bạn thấy họ chú tâm vào nhau.", None),
   ("Như đang trò chuyện", "Bạn thấy họ như trò chuyện bằng nhạc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn tay họ trên dây đàn nhé.", None),
 ], fb="Ban nhạc mang tiếng nhạc vào giữa bữa tiệc.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Theo truyền thuyết, người áo trắng chính là Veronese, người áo đỏ là Titian, cạnh họ là các họa sĩ Venice khác. Biết vậy, bạn nhìn ban nhạc khác đi không?", [
   ("Có, thấy thú vị", "Bạn thấy thú vị khi họa sĩ tự vẽ mình vào tranh.", None),
   ("Có, như một ban nhạc họa sĩ", "Bạn thấy như một nhóm bạn nghệ sĩ cùng chơi.", None),
   ("Không khác lắm", "Bạn thấy họ vẫn chỉ là những nhạc công.", None),
 ], fb="Câu chuyện này là truyền thuyết từ thế kỷ 17.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi những người nhạc công là ai", "C4")),
 "Q2B.4_A": Q("Nếu bạn nghe được bản nhạc ấy, bạn nghĩ nó sẽ thế nào?", [
   ("Rộn ràng", "Bạn nghe một bản nhạc rộn ràng.", None),
   ("Du dương", "Bạn nghe một bản nhạc du dương.", None),
   ("Trang trọng", "Bạn nghe một bản nhạc trang trọng.", None),
   ("Mình chưa hình dung ra", "Chưa hình dung ra cũng không sao, thử tưởng tượng tiếng đàn dây vang trong sân đá nhé.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Người áo đỏ ôm cây đàn bass cao gần bằng người. Bạn thấy cây đàn ấy làm gì cho nhóm nhạc?", [
   ("Làm nền vững", "Bạn thấy nó như nền âm thanh vững chắc.", None),
   ("Tạo đường chéo", "Bạn thấy cần đàn tạo một đường chéo mạnh.", None),
   ("Làm nhóm cân đối", "Bạn thấy nó cân với người áo trắng bên kia.", None),
 ], fb="Theo truyền thuyết, người áo đỏ chơi đàn bass là Titian.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Dưới chân ban nhạc có hai chú chó. Bạn thấy chúng thêm gì cho cảnh tiệc?", [
   ("Sự đời thường", "Bạn thấy chúng làm cảnh gần đời thường.", None),
   ("Sự vui nhộn", "Bạn thấy chúng thêm vui nhộn.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn sàn nhà ngay dưới ban nhạc nhé.", None),
 ], fb="Những con vật nhỏ làm bữa tiệc thần thánh gần với đời thực.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Trên bàn trước ban nhạc là một chiếc đồng hồ cát. Bạn nghĩ nó làm gì giữa bữa tiệc?", [
   ("Đếm thời gian cho bản nhạc", "Bạn nghĩ nó giữ nhịp cho ban nhạc.", None),
   ("Nhắc thời gian trôi", "Bạn nghĩ nó nhắc rằng niềm vui rồi sẽ qua.", None),
   ("Mình không nhìn thấy", "Không sao, nó khá nhỏ; bạn thử nhìn trên bàn giữa người áo trắng và cây đàn lớn nhé.", None),
 ], fb="Đồng hồ cát nhắc sự phù du của niềm vui trần thế.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi về ý nghĩa biểu tượng", "C7")),
 "Q2B.3_C": Q("Một bên là tiếng nhạc vui, một bên là đồng hồ cát đang chảy. Bạn thấy hai thứ ấy đặt cạnh nhau thế nào?", [
   ("Vui nhưng nhắc nhở", "Bạn thấy niềm vui có kèm lời nhắc.", None),
   ("Như một lời khuyên", "Bạn thấy như lời khuyên hãy sống trọn hiện tại.", None),
   ("Mình chưa thấy liên hệ", "Chưa thấy cũng không sao, bạn thử nhìn lại cả ban nhạc nhé.", None),
 ], fb="Bữa tiệc vui có những lời nhắc kín đáo.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn góc phải phía trước, nơi rượu đang được rót nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người hầu áo vàng", "Bạn để ý người hầu áo vàng cúi rót.", q("Q2C.2_A")),
   ("Chiếc bình đá chạm", "Bạn để ý chiếc bình đá lớn chạm khắc.", q("Q2C.2_A")),
   ("Người ngắm ly rượu", "Bạn để ý một người đứng ngắm ly rượu.", q("Q2C.2_B")),
   ("Cậu bé đưa ly rượu", "Bạn để ý cậu bé đưa ly rượu cho chú rể bên trái.", q("Q2C.2_C")),
 ], fb="Phép lạ đang diễn ra lặng lẽ ở góc bữa tiệc."),
 "Q2C.2_A": Q("Mình đã phóng to góc rót rượu rồi đó: người hầu áo vàng cúi xuống, rót rượu đỏ từ chiếc bình đá chạm sang một chiếc bình vàng. Bạn thấy người hầu đang cảm thấy gì?", [
   ("Cẩn thận", "Bạn thấy anh rất cẩn thận.", None),
   ("Bận rộn", "Bạn thấy anh chỉ đang làm việc.", None),
   ("Ngạc nhiên", "Bạn thấy anh như vừa nhận ra nước đã thành rượu.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn màu chất lỏng đang chảy nhé.", None),
 ], fb="Chiếc bình đá trước đó được đổ đầy nước.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Phép lạ quan trọng nhất của bữa tiệc lại diễn ra ở góc tranh, qua tay một người hầu. Bạn thấy điều đó thế nào?", [
   ("Khiêm tốn", "Bạn thấy phép lạ diễn ra thật khiêm tốn.", None),
   ("Bất ngờ", "Bạn bất ngờ vì nó không ở giữa.", None),
   ("Như một bí mật", "Bạn thấy như chỉ người tinh ý mới thấy.", None),
 ], fb="Phép lạ hiện ra qua màu rượu đỏ, không ồn ào.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi phép lạ ở Cana là gì", "C3")),
 "Q2C.4_A": Q("Nếu bạn là người hầu ấy, bạn sẽ kể với ai đầu tiên?", [
   ("Người quản gia", "Bạn sẽ kể với người quản gia.", None),
   ("Không ai cả", "Bạn sẽ giữ bí mật.", None),
   ("Cả bàn tiệc", "Bạn sẽ hô lên cho cả bàn tiệc nghe.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, có lẽ anh cũng đang lúng túng như vậy.", None),
 ], fb="Đặt mình vào chỗ người hầu là cách bước vào câu chuyện.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Sau người hầu, một người đàn ông đứng ngắm ly rượu đỏ trên tay. Bạn đoán ông đang nghĩ gì?", [
   ("Rượu ngon quá", "Bạn đoán ông thấy rượu ngon lạ.", None),
   ("Rượu từ đâu ra", "Bạn đoán ông thắc mắc rượu từ đâu ra.", None),
   ("Mình không nhìn thấy ông", "Không sao, bạn thử nhìn ngay sau lưng người hầu áo vàng nhé.", None),
 ], fb="Theo truyền thuyết, đó là nhà thơ Pietro Aretino.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về những nhân vật nổi tiếng", "C4")),
 "Q2C.3_B": Q("Rượu mới ngon đến mức khách ngạc nhiên. Bạn thấy chi tiết ấy thêm gì cho câu chuyện?", [
   ("Sự hào phóng", "Bạn thấy sự hào phóng.", None),
   ("Sự bất ngờ", "Bạn thấy sự bất ngờ.", None),
   ("Niềm vui", "Bạn thấy niềm vui được nhân lên.", None),
 ], fb="Phép lạ không chỉ cứu bữa tiệc mà còn làm nó ngon hơn.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Ở góc trái, một cậu bé người hầu đưa ly rượu đỏ mới cho chú rể, người quản gia áo xanh lá đứng trông. Bạn thấy cảnh ấy thế nào?", [
   ("Trang trọng", "Bạn thấy trang trọng như một nghi lễ.", None),
   ("Vui", "Bạn thấy niềm vui khi rượu được mang tới.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn góc dưới bên trái, gần đầu bàn nhé.", None),
 ], fb="Rượu mới được mang đến cho chú rể, chủ nhân bữa tiệc.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về người quản gia", "C6")),
 "Q2C.3_C": Q("Rượu được rót ở góc phải, rồi được đưa đến góc trái. Bạn thấy hai góc ấy nối với nhau thế nào?", [
   ("Như một hành trình", "Bạn thấy rượu đi một vòng qua bức tranh.", None),
   ("Như hai đầu câu chuyện", "Bạn thấy một góc là phép lạ, một góc là niềm vui.", None),
   ("Mình chưa thấy liên hệ", "Chưa thấy cũng không sao, bạn thử nhìn hai góc dưới một lần nữa nhé.", None),
 ], fb="Hai góc dưới là hai đầu của cùng một câu chuyện.", d=b("BRANCH_3B")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên nửa trên của tranh nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người giơ dao", "Bạn để ý một người trên ban công đang giơ dao.", q("Q2D.2_A")),
   ("Những người trên lan can", "Bạn để ý những người đứng tựa lan can nhìn xuống.", q("Q2D.2_A")),
   ("Ngọn tháp xa", "Bạn để ý ngọn tháp cao trên nền trời.", q("Q2D.2_B")),
   ("Hàng cột đá", "Bạn để ý hàng cột đá hai bên.", q("Q2D.2_C")),
 ], fb="Nửa trên của tranh là kiến trúc, trời và những người bận rộn."),
 "Q2D.2_A": Q("Mình đã phóng to ban công phía trên rồi đó: một người giơ dao xẻ thịt, người hầu gái đứng chờ, sau họ là trời xanh và mái vòm. Bạn thấy cảnh ấy thế nào?", [
   ("Bận rộn", "Bạn thấy cảnh bếp núc bận rộn.", None),
   ("Hơi lạc lõng", "Bạn thấy lạ khi có người xẻ thịt giữa tiệc.", None),
   ("Có gì đó đáng chú ý", "Bạn cảm thấy người ấy được đặt ở đó có lý do.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn người ấy đứng ngay phía trên ai nhé.", None),
 ], fb="Người xẻ thịt đứng ngay phía trên Chúa Giêsu.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Người ấy đang xẻ thịt cừu, ngay phía trên Chúa Giêsu, như báo trước sự hy sinh của Người. Biết vậy, bạn thấy chi tiết ấy thế nào?", [
   ("Sâu sắc", "Bạn thấy một chi tiết nhỏ mà sâu sắc.", None),
   ("Buồn", "Bạn thấy hơi buồn giữa bữa tiệc vui.", None),
   ("Khó nhận ra", "Bạn thấy nếu không ai nói thì khó nhận ra.", None),
 ], fb="Bữa tiệc vui chứa một lời báo trước kín đáo.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi người trên ban công làm gì", "C7")),
 "Q2D.4_A": Q("Bếp vẫn đang xẻ thịt nhưng khách bên dưới đã ăn tráng miệng. Bạn nghĩ vì sao có sự vô lý ấy?", [
   ("Vì con vật là biểu tượng", "Bạn nghĩ con vật mang ý nghĩa, không phải để ăn.", None),
   ("Vì họa sĩ sơ ý", "Bạn nghĩ họa sĩ không để ý.", None),
   ("Vì tiệc còn kéo dài", "Bạn nghĩ tiệc còn nhiều món nữa.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, chính sự vô lý ấy là một gợi ý.", None),
 ], fb="Sự vô lý giữa bếp và bàn ăn cho thấy con vật mang ý nghĩa biểu tượng.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Xa xa giữa trời là một ngọn tháp có nhiều tầng vòm. Bạn thấy ngọn tháp làm gì cho bức tranh?", [
   ("Mở ra chiều sâu", "Bạn thấy nó mở ra khoảng xa.", None),
   ("Làm điểm giữa", "Bạn thấy nó đánh dấu trục giữa tranh.", None),
   ("Như một tòa nhà Venice", "Bạn thấy nó giống kiến trúc Venice.", None),
 ], fb="Ngọn tháp mang dáng kiến trúc của Palladio, người thiết kế phòng ăn.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Bức tranh treo cao, mép dưới cách sàn 2,5 m, phía trên chỗ ngồi của viện phụ. Bạn thấy kiến trúc vẽ trong tranh làm gì cho người ngồi ăn?", [
   ("Như phòng ăn kéo dài ra", "Bạn thấy tranh như mở rộng chính phòng ăn.", None),
   ("Như một sân khấu", "Bạn thấy như nhìn lên sân khấu.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử tưởng tượng ngồi ăn bên dưới nhé.", None),
 ], fb="Tranh được vẽ để nhìn từ dưới lên, như phần kéo dài của phòng ăn.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi tranh được treo thế nào", "C8")),
 "Q2D.2_C": Q("Hai bên là hàng cột đá cao kiểu cổ, phía trên có người đứng ngó xuống. Bạn thấy hàng cột ấy làm gì?", [
   ("Đóng khung bữa tiệc", "Bạn thấy chúng như khung sân khấu.", None),
   ("Làm cảnh trang trọng", "Bạn thấy chúng làm cảnh trang trọng.", None),
   ("Làm người nhỏ lại", "Bạn thấy cột cao làm người nhỏ lại.", None),
 ], fb="Kiến trúc cổ điển đóng khung bữa tiệc như một sân khấu.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nửa trên gần như chỉ có trời và đá, nửa dưới chật người. Bạn thấy hai nửa ấy cân nhau thế nào?", [
   ("Trên thoáng, dưới đông", "Bạn thấy nửa trên cho mắt nghỉ.", None),
   ("Như hai tầng", "Bạn thấy như hai tầng của một tòa nhà.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử che nửa dưới rồi nhìn nhé.", None),
 ], fb="Dải lan can chia bức tranh thành hai nửa.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách hơn trăm người được sắp xếp nhé. Bạn thấy bức tranh được chia thế nào?", [
   ("Hai nửa trên dưới", "Bạn thấy dải lan can chia tranh làm hai nửa.", None),
   ("Một trục giữa", "Bạn thấy mọi thứ xếp quanh trục giữa.", None),
   ("Bàn chữ U", "Bạn thấy bàn tiệc như chữ U ôm lấy ban nhạc.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn theo dải lan can ngang tranh nhé.", None),
 ], fb="Nửa dưới đầy người, nửa trên là trời và kiến trúc.", d=q("Q2E.2")),
 "Q2E.2": Q("Có người nói Veronese cho rằng một bức tranh lịch sử phải có ít nhất bốn mươi người. Bạn thấy đông người như vậy giúp gì cho bức tranh?", [
   ("Như đời thật", "Bạn thấy như một bữa tiệc thật.", None),
   ("Làm người xem tìm tòi", "Bạn thấy mình muốn tìm từng người.", None),
   ("Hơi quá", "Bạn thấy hơi quá nhiều.", None),
 ], fb="Các tu sĩ yêu cầu vẽ càng nhiều người càng tốt.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về hợp đồng", "C2")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che hết, chỉ để lại dải chính giữa từ ngọn tháp xuống ban nhạc. Bạn thấy gì?", [
   ("Một câu chuyện trọn vẹn", "Bạn thấy tháp, người xẻ thịt, Chúa Giêsu, ban nhạc xếp thành một cột.", None),
   ("Một bức tranh nhỏ hơn", "Bạn thấy như một bức tranh nhỏ trong bức lớn.", None),
   ("Mất không khí tiệc", "Bạn thấy mất đi không khí tiệc.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Trục giữa chứa những chi tiết mang ý nghĩa nhất.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời và mây", "Bạn thấy trời và mây sáng nhất.", q("Q2E.3_C")),
   ("Khăn trải bàn trắng", "Bạn thấy khăn bàn trắng bắt sáng.", q("Q2E.3_A")),
   ("Áo trắng người nhạc công", "Bạn thấy áo trắng của người nhạc công nổi bật.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng ban ngày trải đều khắp bữa tiệc.", _light_entry=True),
 "Q2E.3_A": Q("Những mảng trắng sáng rải khắp nửa dưới: khăn bàn, áo lụa. Bạn thấy chúng làm gì?", [
   ("Dẫn mắt đi", "Bạn thấy chúng dẫn mắt qua đám đông.", None),
   ("Làm sáng đám đông", "Bạn thấy chúng làm đám đông bớt nặng.", None),
   ("Tạo nhịp", "Bạn thấy chúng tạo nhịp như nốt nhạc.", None),
 ], fb="Những mảng sáng giúp đám đông không bị rối.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Áo đỏ, vàng, xanh lá, xanh dương, gấm hoa. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Rực rỡ", "Bạn thấy rực rỡ như lễ hội.", None),
   ("Hài hòa", "Bạn thấy nhiều màu mà vẫn hài hòa.", None),
   ("Hơi chói", "Bạn thấy hơi nhiều màu.", None),
 ], fb="Trùng tu từng làm lộ màu xanh lá ban đầu trên áo người quản gia.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về việc trùng tu", "C10")),
 "Q2E.3_C": Q("Bầu trời xanh với mây trắng chiếm gần nửa trên. Bạn thấy nó làm gì cho bữa tiệc?", [
   ("Làm cảnh thoáng", "Bạn thấy trời làm cảnh thoáng đãng.", None),
   ("Như mái nhà mở", "Bạn thấy trời như mái nhà mở ra.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn khoảng trời giữa hai hàng cột nhé.", None),
 ], fb="Bầu trời mở ra phía trên một phòng ăn vốn kín.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to đầu bàn bên trái rồi đó: chú rể áo đỏ, cô dâu áo hoa, một cậu bé người hầu đưa ly rượu đỏ. Bạn thấy vị trí của đôi vợ chồng mới cưới thế nào?", [
   ("Ở rìa", "Bạn thấy họ ngồi ở rìa bữa tiệc của chính mình.", None),
   ("Vẫn nổi bật", "Bạn thấy họ vẫn nổi bật nhờ áo đẹp.", None),
   ("Như khách", "Bạn thấy họ như khách hơn là chủ.", None),
   ("Mình không nhìn thấy họ", "Không sao, bạn thử nhìn góc trái, gần cây cột đá nhé.", None),
 ], fb="Cô dâu chú rể nhường chỗ danh dự cho Chúa Giêsu.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cô dâu chú rể ngồi ở đâu", "C6")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Chúa Giêsu lặng lẽ, ban nhạc ngay dưới Người thì rộn ràng. Bạn thấy hai thứ ấy đặt cạnh nhau thế nào?",
   "Nếu ban nhạc ngừng chơi, bạn nghĩ ánh nhìn của Chúa Giêsu có còn nổi bật vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Ngay phía trên Chúa Giêsu là người xẻ thịt cừu. Bạn thấy trục giữa ấy kể gì?",
   "Nếu người xẻ thịt đứng ở góc khác, bạn nghĩ ý nghĩa ấy còn rõ không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Chúa Giêsu ở giữa, phép lạ diễn ra ở góc phải. Bạn thấy họa sĩ tách người làm phép lạ với phép lạ để làm gì?",
   "Nếu Chúa Giêsu đứng cạnh chiếc bình đá, bạn nghĩ bức tranh sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Ban nhạc ngồi giữa khoảng trống mà bàn chữ U ôm lấy. Bạn thấy họ như trung tâm của bữa tiệc thế nào?",
   "Nếu ban nhạc ngồi ở góc, bạn nghĩ bố cục còn cân đối không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Rượu được rót ở góc phải, đưa tới chú rể ở góc trái. Bạn thấy hai góc ấy cân nhau thế nào?",
   "Nếu không có hai góc ấy, bạn có còn nhận ra đây là phép lạ ở Cana không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Nửa trên là trời và kiến trúc, nửa dưới là người. Bạn thấy kiến trúc làm khung cho đám đông thế nào?",
   "Nếu bỏ hết hàng cột, bạn nghĩ bữa tiệc sẽ trông ra sao?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Vui tươi", "Bạn thấy niềm vui của một bữa tiệc cưới.", q("Q3A.2_A")),
   ("Xa hoa", "Bạn thấy sự xa hoa của Venice.", q("Q3A.2_B")),
   ("Lặng lẽ giữa ồn ào", "Bạn thấy một điểm lặng giữa bữa tiệc ồn ào.", q("Q3A.2_C")),
   ("Trang trọng", "Bạn thấy sự trang trọng.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy vui, xa hoa, lặng lẽ, cả một chút buồn.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Niềm vui hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ban nhạc", "Bạn thấy nó ở ban nhạc.", None),
   ("Ở rượu mới", "Bạn thấy nó ở rượu đỏ được rót.", None),
   ("Ở khách trò chuyện", "Bạn thấy nó ở những người đang trò chuyện.", None),
 ], fb="Niềm vui lan khắp nửa dưới bức tranh.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự xa hoa ấy làm bạn cảm thấy thế nào?", [
   ("Choáng ngợp", "Bạn thấy choáng ngợp.", None),
   ("Thích thú", "Bạn thấy thích thú ngắm từng chi tiết.", None),
   ("Hơi xa lạ", "Bạn thấy xa lạ với một bữa tiệc thánh.", None),
 ], fb="Món ăn và đồ đạc xa hoa cho thấy giàu có, quyền lực, sành điệu.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự xa hoa rõ hơn. Đó là chi tiết nào?", [
   ("Chiếc bình đá", "Bạn chọn chiếc bình đá chạm khắc.", q("Q3A.4")),
   ("Áo gấm của khách", "Bạn chọn áo gấm và khăn xếp.", q("Q3A.4")),
   ("Phép lạ giữa xa hoa", "Bạn chọn phép lạ lặng lẽ giữa xa hoa; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Điểm lặng ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở ánh nhìn Chúa Giêsu", "Bạn thấy nó ở ánh nhìn thẳng ra.", None),
   ("Ở đồng hồ cát", "Bạn thấy nó ở chiếc đồng hồ cát.", None),
   ("Ở người ngắm ly rượu", "Bạn thấy nó ở người đứng ngắm ly rượu.", None),
 ], fb="Giữa đám đông ồn ào có vài điểm lặng.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự trang trọng đến từ đâu, theo bạn?", [
   ("Từ kiến trúc", "Bạn thấy nó từ hàng cột đá.", None),
   ("Từ bàn tiệc", "Bạn thấy nó từ bàn tiệc dài.", None),
   ("Từ nhân vật giữa", "Bạn thấy nó từ Chúa Giêsu ở giữa.", None),
 ], fb="Kiến trúc và bố cục làm bữa tiệc thành một nghi lễ.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ dưới lên trên, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ ồn ào đến thoáng đãng", "Bạn thấy từ đám đông lên bầu trời.", None),
   ("Từ vui đến suy tư", "Bạn thấy từ ban nhạc lên người xẻ thịt.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ dưới lên một lần nữa nhé.", None),
 ], fb="Đọc tranh theo chiều dọc là một cách đọc ý nghĩa.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại ban nhạc", "Bạn muốn nhìn lại ban nhạc, mình cùng quay về đó nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về các tu sĩ ngồi ăn bên dưới.", b("BRANCH_3B")),
   ("Thiêng liêng giữa đời thường", "Bạn chọn nghĩ về phép lạ giữa bữa tiệc.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh trong phòng ăn tu viện có thể làm bữa ăn vui hơn, cũng có thể nhắc các tu sĩ điều gì đó. Theo bạn, bức tranh này làm gì?", [
   ("Làm bữa ăn vui hơn", "Bạn thấy bức tranh làm bữa ăn vui hơn.", None),
   ("Nhắc một bài học", "Bạn thấy bức tranh nhắc các tu sĩ một bài học.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể làm nhiều điều cùng lúc.", None),
 ], fb="Bức tranh treo trên chỗ ngồi của viện phụ, nhìn xuống các tu sĩ khi ăn.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh vẽ cho ai", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy bữa tiệc vui.", None),
   ("Có lẽ khác", "Bạn nghĩ người biết Kinh Thánh sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý ban nhạc, người để ý rượu, người để ý con chó.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Hãy tưởng tượng bạn là một tu sĩ ngồi ăn trong phòng ăn, bức tranh khổng lồ treo cao trên tường cuối. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như khách dự tiệc", "Bạn thấy mình như đang ngồi cùng bữa tiệc.", q("Q3B.2_A")),
   ("Như người nhìn lên sân khấu", "Bạn thấy mình như khán giả nhìn lên sân khấu.", q("Q3B.2_B")),
   ("Như người được nhắc nhở", "Bạn thấy mình như đang được nhắc một bài học.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn được mời vào bữa tiệc, bạn muốn ngồi cạnh ai?", [
   ("Ban nhạc", "Bạn muốn ngồi gần ban nhạc.", None),
   ("Chúa Giêsu", "Bạn muốn ngồi cạnh Chúa Giêsu.", None),
   ("Cô dâu chú rể", "Bạn muốn ngồi cạnh đôi vợ chồng mới cưới.", None),
 ], fb="Đặt mình vào bữa tiệc là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Tranh được vẽ để nhìn từ dưới lên, như phần kéo dài của phòng ăn. Bạn thấy cảm giác ăn bên dưới một bữa tiệc vẽ thế nào?", [
   ("Như ăn cùng họ", "Bạn thấy như đang ăn cùng họ.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ khi bữa ăn đơn giản dưới một bữa tiệc xa hoa.", None),
   ("Rất vui", "Bạn thấy bữa ăn vui hơn.", None),
 ], fb="Phòng ăn thật và bữa tiệc vẽ hòa vào nhau.", d=q("Q3B.5"),
    **trig("Người dùng hỏi tranh được treo thế nào", "C8")),
 "Q3B.2_C": Q("Các tu sĩ sống giản dị, nhưng ngày nào cũng ăn dưới bức tranh một bữa tiệc xa hoa có đồng hồ cát. Bạn nghĩ họ học được gì?", [
   ("Niềm vui qua nhanh", "Bạn nghĩ họ được nhắc niềm vui trần thế qua nhanh.", None),
   ("Cái thiêng ở khắp nơi", "Bạn nghĩ họ thấy cái thiêng ở giữa đời thường.", None),
   ("Mình không chắc", "Không chắc cũng không sao, có lẽ mỗi tu sĩ học một điều khác nhau.", None),
 ], fb="Đồng hồ cát và con cừu là những lời nhắc kín đáo.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng chú chó dưới sàn quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Có xương không", "Bạn nghe chú hỏi có xương không.", None),
   ("Ồn quá", "Bạn nghe chú than ồn quá.", None),
   ("Mình không đoán được", "Một chú chó giữa tiệc thì khó đoán lời, có lẽ chú để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Ngày nay, bức tranh thật ở Louvre, còn trong phòng ăn ở Venice là một bản sao đúng kích thước. Bạn thấy điều đó thế nào?", [
   ("Tiếc", "Bạn tiếc vì tranh không ở nơi được vẽ cho nó.", None),
   ("Bản sao cũng tốt", "Bạn thấy bản sao giúp người ta hiểu bức tranh ở đúng chỗ.", None),
   ("Mình muốn xem cả hai", "Bạn muốn xem cả bản thật lẫn bản sao.", None),
 ], fb="Chỗ đứng của bức tranh cũng là một phần ý nghĩa của nó.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi vì sao tranh ở Louvre", "C9")),
}

B3C = {
 "Q3C.1": Q("Một phép lạ thiêng liêng diễn ra lặng lẽ giữa một bữa tiệc xa hoa, ồn ào. Bạn thấy hai thế giới ấy hòa vào nhau thế nào?", [
   ("Hài hòa", "Bạn thấy chúng hòa vào nhau tự nhiên.", q("Q3C.2_A")),
   ("Đối lập", "Bạn thấy chúng đối lập nhau.", q("Q3C.2_B")),
   ("Cái thiêng bị lấn át", "Bạn thấy cái thiêng gần như bị đám đông che mất.", q("Q3C.2_C")),
 ], fb="Veronese đặt cái thiêng ngay giữa đời thường.",
    **trig("Người dùng hỏi phép lạ ở Cana là gì", "C3")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn thấy một khoảnh khắc đặc biệt giữa một ngày rất bình thường, như một lời tử tế giữa chỗ đông người. Khoảnh khắc ấy có giống phép lạ trong tranh không?", [
   ("Có, cũng lặng lẽ như vậy", "Bạn nhận ra những điều đặc biệt thường đến lặng lẽ.", None),
   ("Không, nó rõ ràng hơn", "Bạn thấy khoảnh khắc của mình rõ ràng hơn.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Bữa tiệc có cả những vị khách mặc áo kiểu phương Đông và, theo truyền thống, cả vua chúa thời ấy. Bạn thấy đặt người thời Veronese vào chuyện Kinh Thánh để làm gì?", [
   ("Cho câu chuyện gần người xem", "Bạn thấy câu chuyện trở nên gần người xem thời ấy.", None),
   ("Cho thấy Venice giàu có", "Bạn thấy nó khoe sự giàu có của Venice.", None),
   ("Mình không chắc", "Không chắc cũng không sao, có thể là cả hai.", None),
 ], fb="Đặt câu chuyện cổ vào thời mình là cách làm nó sống lại.", d=q("Q3C.3"),
    **trig("Người dùng hỏi khách dự tiệc là ai", "C5")),
 "Q3C.2_C": Q("Nếu Veronese chỉ vẽ Chúa Giêsu và vài người hầu, không có đám đông, bạn nghĩ phép lạ có rõ hơn không?", [
   ("Rõ hơn", "Bạn thấy phép lạ sẽ rõ hơn.", None),
   ("Kém sống động", "Bạn thấy sẽ mất không khí tiệc thật.", None),
   ("Mất ý nghĩa", "Bạn thấy cái thiêng giữa đời thường mới là điều đáng nói.", None),
 ], fb="Đám đông vừa che vừa làm nổi phép lạ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như một phép lạ lặng lẽ giữa bữa tiệc. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như cái thiêng giữa đời thường. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nhìn như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sâu sắc hơn", "Bạn thấy bức tranh sâu sắc hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại người hầu áo vàng", "Bạn muốn nhìn lại góc rót rượu, mình cùng quay về đó nhé.", b("BRANCH_2C")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Phép lạ ở Cana?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Ban nhạc là ai?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Ai ngồi ở đâu?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Con cừu và đồng hồ cát?", "", q("Q3D.2_E"), {"context": ["C7", "C8"]}),
   ("Vì sao tranh ở Louvre?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Cuộc trùng tu?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Veronese được trả 324 ducat, được ăn ở và một thùng rượu, với yêu cầu vẽ càng nhiều người càng tốt. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy vui vì thùng rượu", "Bạn thấy chi tiết thùng rượu thật hợp với tranh.", S4),
   ("Có, hiểu vì sao đông người", "Bạn hiểu vì sao tranh đông người như vậy.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Hợp đồng cho thấy người đặt vẽ muốn gì."),
 "Q3D.2_B": Q("Tại tiệc cưới ở Cana, Chúa Giêsu biến nước thành rượu đỏ, phép lạ đầu tiên của Người. Bạn có muốn nhìn lại góc rót rượu không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về góc rót rượu nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Theo truyền thuyết, ban nhạc là Veronese, Titian, Tintoretto và Bassano. Bạn có muốn nhìn lại ban nhạc không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về ban nhạc nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một bức tranh có thể giấu cả chân dung bạn bè của họa sĩ."),
 "Q3D.2_D": Q("Chúa Giêsu ngồi chỗ danh dự, cô dâu chú rể ngồi ở đầu bàn như khách. Bạn có muốn nhìn lại chính giữa bàn tiệc không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về giữa bàn nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Chỗ ngồi trong tranh cũng là một lời nói."),
 "Q3D.2_E": Q("Người xẻ thịt cừu phía trên và đồng hồ cát phía dưới cùng nằm trên trục giữa. Bạn thấy chi tiết nào gợi nhiều hơn?", [
   ("Con cừu", "Bạn thấy con cừu gợi nhiều hơn.", None),
   ("Đồng hồ cát", "Bạn thấy đồng hồ cát gợi nhiều hơn.", None),
   ("Cả hai", "Bạn thấy cả hai cùng nói một điều.", None),
 ], fb="Những biểu tượng nhỏ làm bữa tiệc sâu hơn.", d=S4),
 "Q3D.2_F": Q("Quân Napoléon cắt ngang tấm vải để chở về Paris; năm 1815 tranh không được trả lại. Bạn nghĩ bức tranh nên ở đâu?", [
   ("Ở Venice", "Bạn nghĩ tranh nên về Venice.", S4),
   ("Ở Louvre", "Bạn nghĩ tranh ở Louvre được nhiều người xem hơn.", S4),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, đây là câu hỏi mà nhiều người vẫn đang tranh luận.", S4),
 ], fb="Câu chuyện của bức tranh còn tiếp diễn sau khi vẽ xong."),
 "Q3D.2_G": Q("Trùng tu năm 1989 làm lộ màu xanh lá ban đầu của áo người quản gia, rồi năm 1992 tranh bị rách vì khung sập. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Màu áo đổi", "Bạn nhớ chuyện màu áo đổi.", S4),
   ("Tai nạn", "Bạn nhớ chuyện tranh bị rách.", S4),
   ("Tranh cãi", "Bạn nhớ chuyện các họa sĩ phản đối.", S4),
 ], fb="Trùng tu một kiệt tác luôn là việc gây tranh cãi."),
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
   ("Qua mắt người hầu rót rượu", "Bạn nhìn từ người hầu: tay mình vừa rót ra rượu từ chiếc bình chứa nước.", None),
   ("Qua mắt chú rể", "Bạn nhìn từ chú rể: tiệc của mình suýt hết rượu.", None),
   ("Qua mắt người nhạc công áo trắng", "Bạn nhìn từ người nhạc công: chơi nhạc ngay dưới một vị khách đặc biệt.", None),
   ("Qua mắt một tu sĩ", "Bạn nhìn từ một tu sĩ: ăn bữa đạm bạc dưới một bữa tiệc vẽ.", None),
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
  "Bạn đã tìm thấy Chúa Giêsu ở giữa bàn tiệc, người duy nhất nhìn thẳng ra.",
  "Bạn đã để ý ban nhạc phía trước, người áo trắng kéo đàn, và chiếc đồng hồ cát.",
  "Bạn nhớ người hầu áo vàng rót rượu đỏ từ chiếc bình đá, phép lạ lặng lẽ ở góc tranh.",
  "Bạn đã ngẩng lên ban công, nơi người xẻ thịt cừu đứng ngay phía trên Chúa Giêsu.",
  "Bạn nhớ cô dâu chú rể ngồi ở đầu bàn, nhường chỗ danh dự cho vị khách đặc biệt.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
