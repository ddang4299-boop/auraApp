"""Kịch bản Socratic: Truyền tin (Leonardo da Vinci). Chạy: python content/paintings/annunciation-leonardo/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Annunciation (Leonardo)"
BRIEF = {
 "title_vi": "Truyền tin", "artist_vi": "Leonardo da Vinci", "painting_type": "figure",
 "figure_terms": "thiên thần Gabriel và Đức Mẹ Maria",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Thiên thần Gabriel", "short": "Thiên thần",
   "keywords": ["thiên thần", "gabriel", "đôi cánh", "cành huệ", "giơ tay chào", "quỳ"]},
  {"id": "BRANCH_2B", "title": "Đức Mẹ Maria", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "maria", "gương mặt", "cánh tay", "tay giơ lên", "ngỡ ngàng"]},
  {"id": "BRANCH_2C", "title": "Cuốn sách và bàn đá", "short": "Cuốn sách và bàn đá",
   "keywords": ["cuốn sách", "bàn đá", "tấm khăn", "chữ", "chạm trổ", "giá sách"]},
  {"id": "BRANCH_2D", "title": "Phong cảnh xa", "short": "Phong cảnh xa",
   "keywords": ["phong cảnh", "núi", "biển", "bến cảng", "cây bách", "sương"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sự ngỡ ngàng, dịu dàng và trang nghiêm của khoảnh khắc báo tin"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "tranh treo bên một bàn thờ phụ, người xem nhìn từ dưới, lệch một bên"},
                 "BRANCH_3C": {"title": "Những bước đầu của Leonardo", "focus": "những nét riêng của Leonardo đã có từ tác phẩm lớn đầu tiên"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "uffizi", "học trò", "đầu tiên"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Leonardo da Vinci vẽ bức tranh khoảng 1472–1476, khi còn là học trò trong xưởng Andrea del Verrocchio ở Florence. Đây là tác phẩm lớn sớm nhất còn lại của ông, vẽ bằng sơn dầu và tempera trên một tấm gỗ dương lớn. Từ năm 1867 tranh ở Phòng trưng bày Uffizi, Florence."},
  {"code": "C2", "topic": "Cảnh Truyền tin", "source": W, "keywords": ["truyền tin", "cảnh gì", "luca", "gabriel báo tin"],
   "trigger_condition": "Hỏi Truyền tin là cảnh gì",
   "content": "Cảnh lấy từ Phúc Âm Luca (1,26–39): thiên thần Gabriel báo cho Đức Mẹ Maria rằng bà sẽ thụ thai một cách nhiệm mầu và sinh một con trai tên là Giêsu, được gọi là Con Thiên Chúa. Đề tài này rất phổ biến ở Florence thế kỷ 15, Fra Angelico cũng vẽ nhiều lần."},
  {"code": "C3", "topic": "Ai đặt vẽ", "source": W, "certainty": "contested", "keywords": ["đặt vẽ", "tu viện", "san bartolomeo", "phòng thánh"],
   "trigger_condition": "Hỏi ai đặt vẽ bức tranh",
   "content": "Chi tiết về việc đặt vẽ và lịch sử ban đầu của bức tranh còn chưa rõ. Vì tranh được đưa về Uffizi từ tu viện Olivetan San Bartolomeo, các nhà nghiên cứu cho rằng có thể chính các tu sĩ ở đó đặt vẽ cho phòng thánh sau khi nhà thờ được sửa năm 1472."},
  {"code": "C4", "topic": "Chiếc bàn đá", "source": W, "keywords": ["bàn đá", "mộ medici", "verrocchio tạc", "chạm trổ"],
   "trigger_condition": "Hỏi chiếc bàn đá lấy mẫu từ đâu",
   "content": "Chiếc bàn đá trước Đức Mẹ có lẽ lấy mẫu từ ngôi mộ của Piero và Giovanni de' Medici trong Vương cung thánh đường San Lorenzo, Florence, do chính Verrocchio tạc cùng thời gian ấy."},
  {"code": "C5", "topic": "Cuốn sách và tấm khăn", "source": W, "certainty": "contested", "keywords": ["cuốn sách", "tấm khăn", "chữ trên trang", "đọc", "lời tiên tri"],
   "trigger_condition": "Hỏi Đức Mẹ đang đọc gì, về tấm khăn",
   "content": "Tấm khăn mỏng trong suốt dưới cuốn Kinh Thánh Đức Mẹ đang đọc được vẽ rất tinh tế, tượng trưng cho những lời tiên tri trong Cựu Ước. Trang sách có những chữ cái và ký hiệu viết tắt Latin của người chép sách thời Trung cổ, nhưng không tạo thành nghĩa: có lẽ Đức Mẹ đang suy niệm về hình dáng các chữ, theo một lối đọc thiêng liêng."},
  {"code": "C6", "topic": "Cành huệ trắng", "source": W, "keywords": ["hoa huệ", "cành hoa", "trinh khiết", "florence"],
   "trigger_condition": "Hỏi thiên thần cầm hoa gì",
   "content": "Thiên thần cầm một cành huệ Madonna, biểu tượng sự trinh khiết của Đức Mẹ và cũng là biểu tượng của thành Florence."},
  {"code": "C7", "topic": "Đôi cánh", "source": W, "keywords": ["đôi cánh", "cánh chim", "kéo dài", "vẽ thêm"],
   "trigger_condition": "Hỏi về đôi cánh thiên thần",
   "content": "Là người quan sát thiên nhiên tỉ mỉ, Leonardo có lẽ đã vẽ đôi cánh thiên thần giống cánh một con chim đang bay; về sau đôi cánh bị một họa sĩ khác kéo dài ra đáng kể."},
  {"code": "C8", "topic": "Phối cảnh và cánh tay Đức Mẹ", "source": W, "certainty": "contested", "keywords": ["phối cảnh", "cánh tay dài", "điểm tụ", "sai", "bàn thờ phụ"],
   "trigger_condition": "Hỏi vì sao cánh tay Đức Mẹ trông dài, phối cảnh có đúng không",
   "content": "Kiến trúc được vẽ theo luật phối cảnh với một điểm tụ ở giữa. Tuy vậy có vài chỗ lạ, như cánh tay phải của Đức Mẹ trông dài ra. Có thể đó là kết quả những nghiên cứu quang học đầu tiên của Leonardo, tính tới góc nhìn lệch một bên và từ dưới thấp, vì ban đầu tranh được treo trên một bàn thờ phụ trong nhà thờ."},
  {"code": "C9", "topic": "Những nét riêng của Leonardo", "source": W, "keywords": ["sfumato", "phối cảnh không khí", "sáng tối", "phong cảnh tuscany"],
   "trigger_condition": "Hỏi về cách vẽ, kỹ thuật của Leonardo",
   "content": "Dù là bức tranh đặt hàng sớm nhất được biết của Leonardo, nó đã có những nét đổi mới đặc trưng của ông: sfumato (chuyển sáng tối mềm như khói) và phối cảnh không khí (xa thì nhạt và xanh dần). Cảnh diễn ra ở một khoảng sân mở, nhìn ra phong cảnh Tuscany và biển; ông dùng sáng tối để làm mềm hình dáng thiên thần và Đức Mẹ."},
  {"code": "C10", "topic": "Nhận ra tay Leonardo", "source": W, "keywords": ["ghirlandaio", "1869", "liphart", "bản vẽ tay áo", "oxford"],
   "trigger_condition": "Hỏi bức tranh từng được cho là của ai",
   "content": "Khi về Uffizi năm 1867, tranh được cho là của Domenico Ghirlandaio, người cũng học ở xưởng Verrocchio. Năm 1869, Karl Eduard von Liphart xác định đây là tác phẩm thời trẻ của Leonardo. Sau đó, một bản vẽ của Leonardo ở Christ Church, Oxford được nhận ra là bản phác cho ống tay áo thiên thần, củng cố thêm nhận định này."},
  {"code": "C11", "topic": "Chuyến đi Tokyo năm 2007", "source": W, "keywords": ["tokyo", "2007", "cho mượn", "tranh cãi", "rutelli"],
   "trigger_condition": "Hỏi bức tranh có từng rời Uffizi không",
   "content": "Năm 2007, việc Bộ trưởng Văn hóa Ý cho mượn bức tranh triển lãm ở Nhật gây tranh cãi lớn; khoảng 300 chính khách và chuyên gia viết thư phản đối. Trước đó tranh chỉ rời bảo tàng ba lần: hai triển lãm ở Paris và Milan những năm 1930, và để cất giữ an toàn trong Thế chiến II. Tranh được đưa tới Bảo tàng Quốc gia Tokyo với an ninh nghiêm ngặt, nơi từng trưng bày Mona Lisa những năm 1970."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Truyền tin là cảnh gì?",
                     "Vì sao cánh tay Đức Mẹ dài lạ?", "Thiên thần cầm hoa gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: thiên thần quỳ bên trái, Đức Mẹ ngồi bên phải, chiếc bàn đá ở giữa, phong cảnh mờ xa phía sau. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Trang nghiêm", "Bạn cảm được sự trang nghiêm của một khoảnh khắc quan trọng.", q("Q1.1_A")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng ở cả thiên thần lẫn Đức Mẹ.", q("Q1.1_B")),
   ("Ngỡ ngàng", "Bạn thấy sự ngỡ ngàng của Đức Mẹ khi nghe tin.", q("Q1.1_C")),
   ("Yên bình", "Bạn thấy một khu vườn yên bình, cỏ hoa, cây bách.", q("Q1.1_D")),
   ("Rộng mở", "Bạn thấy không gian mở ra tới tận núi và biển xa.", q("Q1.1_E")),
   ("Hơi lạ", "Bạn thấy có gì đó hơi lạ trong cách sắp xếp.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự trang nghiêm trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Bàn tay giơ chào", "Bạn thấy sự trang nghiêm ở bàn tay thiên thần giơ lên chào.", b("BRANCH_2A")),
   ("Chân bàn chạm trổ", "Bạn thấy chiếc bàn đá chạm trổ như một bàn thờ.", b("BRANCH_2C")),
   ("Hàng cây bách", "Bạn thấy hàng cây bách thẳng đứng như những cột trụ.", b("BRANCH_2D")),
   ("Kiến trúc cân đối", "Bạn thấy ngôi nhà đá và những đường thẳng cân đối.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm xem sự trang nghiêm ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự dịu dàng thường hiện qua gương mặt và cử chỉ. Bạn thấy nó ở đâu?", [
   ("Gương mặt nghiêng", "Bạn thấy gương mặt nghiêng hiền hòa của thiên thần.", b("BRANCH_2A")),
   ("Gương mặt Đức Mẹ", "Bạn thấy gương mặt dịu dàng của Đức Mẹ.", b("BRANCH_2B")),
   ("Tấm khăn trong suốt", "Bạn thấy tấm khăn mỏng trong suốt dưới cuốn sách.", b("BRANCH_2C")),
   ("Sương xanh", "Bạn thấy làn sương xanh mềm phủ phong cảnh.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi sự dịu dàng ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự ngỡ ngàng thường hiện qua cử chỉ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Bàn tay giơ lên", "Bạn thấy bàn tay Đức Mẹ giơ lên như ngạc nhiên.", b("BRANCH_2B")),
   ("Những chữ trên trang", "Bạn thấy Đức Mẹ như vừa ngẩng lên khỏi trang sách.", b("BRANCH_2C")),
   ("Bàn tay giơ chào", "Bạn thấy thiên thần vừa giơ tay báo tin.", b("BRANCH_2A")),
   ("Khoảng cách hai người", "Bạn thấy khoảng trống giữa hai người như hơi thở bị giữ lại.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo khoảnh khắc ngỡ ngàng ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự yên bình hiện ra ở đâu rõ nhất với bạn?", [
   ("Thảm cỏ hoa", "Bạn thấy thảm cỏ đầy hoa nhỏ.", b("BRANCH_2E")),
   ("Hàng cây bách", "Bạn thấy hàng cây bách sẫm đứng yên.", b("BRANCH_2D")),
   ("Bến cảng xa", "Bạn thấy bến cảng yên ả phía xa.", b("BRANCH_2D")),
   ("Đức Mẹ đọc sách", "Bạn thấy Đức Mẹ đang yên lặng đọc sách.", b("BRANCH_2B")),
 ], fb="Mình cùng tìm nơi sự yên bình ấy bắt đầu nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự rộng mở hiện ra khi mắt đi từ gần ra xa. Bạn thấy nó ở đâu?", [
   ("Núi nhọn", "Bạn để ý ngọn núi nhọn mờ xanh xa xa.", b("BRANCH_2D")),
   ("Sương xanh", "Bạn thấy sương xanh làm không gian sâu thẳm.", b("BRANCH_2E"), CL),
   ("Khoảng sân mở", "Bạn thấy khoảng sân không tường bao, nhìn thẳng ra ngoài.", b("BRANCH_2E")),
   ("Đôi cánh", "Bạn thấy đôi cánh thiên thần như vừa bay từ trời xuống.", b("BRANCH_2A")),
 ], fb="Mình cùng xem không gian ấy được mở ra thế nào nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Điều hơi lạ ấy nằm ở đâu, theo bạn?", [
   ("Cánh tay dài", "Bạn thấy cánh tay Đức Mẹ đặt trên sách hơi dài.", b("BRANCH_2B")),
   ("Đôi cánh", "Bạn thấy đôi cánh thiên thần hơi lạ.", b("BRANCH_2A")),
   ("Chân bàn chạm trổ", "Bạn thấy chiếc bàn đá to và nặng.", b("BRANCH_2C")),
   ("Kiến trúc cân đối", "Bạn thấy góc ngôi nhà có gì đó chưa khớp.", b("BRANCH_2E")),
 ], fb="Con mắt tinh của bạn đã nhận ra điều các nhà nghiên cứu vẫn bàn.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Thiên thần", "Bạn chọn thiên thần Gabriel bên trái, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Đức Mẹ", "Bạn chọn Đức Mẹ bên phải, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Cuốn sách và bàn đá", "Bạn chọn chiếc bàn ở giữa, mình cùng nhìn cuốn sách nhé.", b("BRANCH_2C")),
   ("Phong cảnh xa", "Bạn chọn phía xa, mình cùng nhìn núi và biển nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn phối cảnh và ánh sáng nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn thiên thần Gabriel bên trái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt nghiêng", "Bạn để ý gương mặt nghiêng, tóc xoăn vàng.", q("Q2A.2_A")),
   ("Bàn tay giơ chào", "Bạn để ý bàn tay phải giơ lên chào.", q("Q2A.2_A")),
   ("Đôi cánh", "Bạn để ý đôi cánh nâu như cánh chim.", q("Q2A.2_B")),
   ("Cành huệ trắng", "Bạn để ý cành huệ trắng trong tay thiên thần.", q("Q2A.2_C")),
 ], fb="Thiên thần vừa đáp xuống, mang theo một tin quan trọng."),
 "Q2A.2_A": Q("Mình đã phóng to thiên thần trên màn hình rồi đó: gương mặt nghiêng, tay phải giơ lên chào, tay trái cầm cành huệ trắng. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Trang trọng", "Bạn thấy một lời chào trang trọng.", None),
   ("Dịu dàng", "Bạn thấy thiên thần chào nhẹ nhàng, không làm Đức Mẹ sợ.", None),
   ("Như ban phúc", "Bạn thấy bàn tay như đang ban phúc.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn kỹ ngón tay nhé.", None),
 ], fb="Cử chỉ tay là cách thiên thần 'nói' trong tranh.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Thiên thần quỳ trên cỏ, thấp hơn Đức Mẹ. Bạn thấy tư thế ấy nói gì?", [
   ("Sự tôn kính", "Bạn thấy thiên thần tôn kính Đức Mẹ.", None),
   ("Sự khiêm nhường", "Bạn thấy thiên thần khiêm nhường dù đến từ trời.", None),
   ("Vừa đáp xuống", "Bạn thấy thiên thần như vừa đáp xuống, chưa đứng dậy.", None),
 ], fb="Một sứ giả từ trời lại quỳ trước một cô gái: đó là điều đặc biệt.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi Truyền tin là cảnh gì", "C2")),
 "Q2A.4_A": Q("Nếu thiên thần có thể nói một câu, bạn nghĩ đó sẽ là câu gì?", [
   ("Kính chào bà", "Bạn nghe thiên thần nói \"kính chào bà\".", None),
   ("Đừng sợ", "Bạn nghe thiên thần nói \"đừng sợ\".", None),
   ("Tôi mang tin vui", "Bạn nghe thiên thần nói \"tôi mang tin vui\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn đôi cánh: màu nâu, xếp lớp như lông chim thật. Bạn thấy chúng giống cánh con gì?", [
   ("Chim ưng", "Bạn thấy đôi cánh giống cánh chim ưng.", None),
   ("Chim bồ câu", "Bạn thấy đôi cánh giống cánh chim bồ câu.", None),
   ("Không giống loài nào", "Bạn thấy đó là cánh của thiên thần, không giống loài nào.", None),
 ], fb="Leonardo quan sát chim rất kỹ, cả đời ông say mê chuyện bay.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Leonardo có lẽ vẽ đôi cánh như cánh chim đang bay, nhưng về sau một họa sĩ khác đã kéo chúng dài ra. Bạn thấy điều đó thế nào?", [
   ("Tiếc", "Bạn tiếc vì không thấy đôi cánh gốc.", None),
   ("Không để ý", "Bạn không nhận ra đôi cánh bị sửa.", None),
   ("Thú vị", "Bạn thấy thú vị khi một bức tranh có nhiều bàn tay qua thời gian.", None),
 ], fb="Bức tranh hôm nay không hoàn toàn như lúc Leonardo vẽ xong.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về đôi cánh", "C7")),
 "Q2A.2_C": Q("Thiên thần cầm một cành huệ trắng. Bạn đoán bông hoa ấy mang ý nghĩa gì?", [
   ("Sự trong trắng", "Bạn đoán hoa trắng tượng trưng sự trong trắng.", None),
   ("Một món quà", "Bạn đoán đó là món quà thiên thần mang tới.", None),
   ("Mùa xuân", "Bạn đoán hoa gợi mùa xuân.", None),
 ], fb="Hoa huệ là biểu tượng của sự trinh khiết và của Florence.", d=q("Q2A.3_C"),
    **trig("Người dùng hỏi thiên thần cầm hoa gì", "C6")),
 "Q2A.3_C": Q("Hoa huệ còn là biểu tượng của thành Florence, nơi bức tranh được vẽ. Bạn thấy chi tiết ấy làm bức tranh gần với người Florence thế nào?", [
   ("Như chữ ký của thành phố", "Bạn thấy hoa huệ như chữ ký của Florence.", None),
   ("Như một niềm tự hào", "Bạn thấy người Florence sẽ tự hào khi nhìn.", None),
   ("Mình không thấy liên quan", "Bạn thấy hoa chủ yếu nói về Đức Mẹ.", None),
 ], fb="Một biểu tượng có thể mang hai lớp nghĩa cùng lúc.", d=b("BRANCH_3A")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn Đức Mẹ bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt Đức Mẹ", "Bạn để ý gương mặt trẻ, tóc vàng xõa.", q("Q2B.2_A")),
   ("Bàn tay giơ lên", "Bạn để ý bàn tay trái giơ lên.", q("Q2B.2_A")),
   ("Cánh tay dài", "Bạn để ý cánh tay phải đặt trên sách, trông hơi dài.", q("Q2B.2_B")),
   ("Áo đỏ khăn xanh", "Bạn để ý áo đỏ và tấm khăn xanh rộng phủ chân.", q("Q2B.2_C")),
 ], fb="Đức Mẹ là người nhận tin, và cử chỉ của bà là câu trả lời."),
 "Q2B.2_A": Q("Mình đã phóng to Đức Mẹ trên màn hình rồi đó: bà ngẩng lên, tay trái giơ lên, tóc vàng xõa xuống vai. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Ngạc nhiên", "Bạn thấy bà ngạc nhiên trước tin báo.", None),
   ("Đón nhận", "Bạn thấy bà bình thản đón nhận.", None),
   ("Hơi lo", "Bạn thấy một chút lo lắng.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn ánh mắt bà nhé.", None),
 ], fb="Một bàn tay giơ lên có thể vừa là ngỡ ngàng vừa là chấp nhận.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Đức Mẹ không nhìn thẳng vào thiên thần mà hơi nhìn xuống. Bạn thấy ánh mắt ấy nói gì?", [
   ("Khiêm nhường", "Bạn thấy sự khiêm nhường.", None),
   ("Suy nghĩ", "Bạn thấy bà đang suy nghĩ về lời báo.", None),
   ("Bối rối", "Bạn thấy bà hơi bối rối.", None),
 ], fb="Ánh mắt hơi cúi là cách Đức Mẹ thường được vẽ trong cảnh này.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt tên cho khoảnh khắc của Đức Mẹ, bạn chọn tên nào?", [
   ("Lắng nghe", "Bạn chọn \"lắng nghe\".", None),
   ("Ngỡ ngàng", "Bạn chọn \"ngỡ ngàng\".", None),
   ("Chấp nhận", "Bạn chọn \"chấp nhận\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho khoảnh khắc là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Cánh tay phải của Đức Mẹ đặt trên cuốn sách trông dài hơn bình thường. Bạn có thấy vậy không?", [
   ("Có, khá rõ", "Bạn thấy cánh tay dài rõ ràng.", None),
   ("Chỉ hơi hơi", "Bạn thấy chỉ hơi dài một chút.", None),
   ("Không thấy", "Bạn không thấy gì lạ.", None),
 ], fb="Đây là một trong những 'chỗ lạ' người ta hay nhắc về bức tranh.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Có ý kiến cho rằng tranh vốn treo trên một bàn thờ phụ, người xem nhìn từ dưới và lệch sang bên, nên Leonardo vẽ cánh tay theo góc nhìn ấy. Bạn thấy cách giải thích ấy thế nào?", [
   ("Hợp lý", "Bạn thấy hợp lý, Leonardo rất quan tâm cách mắt nhìn.", None),
   ("Có thể ông vẽ chưa chuẩn", "Bạn nghĩ có thể ông còn trẻ nên vẽ chưa chuẩn.", None),
   ("Mình muốn thử nhìn từ góc khác", "Bạn muốn thử nhìn tranh từ dưới và lệch sang bên.", None),
 ], fb="Có thể đó là dấu vết những nghiên cứu quang học đầu tiên của Leonardo.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi vì sao cánh tay dài", "C8")),
 "Q2B.2_C": Q("Áo đỏ và tấm khăn xanh rộng phủ kín chân Đức Mẹ, xếp thành những nếp lớn. Bạn thấy màu áo ấy thế nào?", [
   ("Trang trọng", "Bạn thấy màu đỏ và xanh trang trọng.", None),
   ("Ấm và mát", "Bạn thấy đỏ ấm, xanh mát cân nhau.", None),
   ("Nặng", "Bạn thấy tấm khăn xanh nặng nề.", None),
 ], fb="Đỏ và xanh là màu áo quen thuộc của Đức Mẹ trong tranh.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Thiên thần mặc áo đỏ, Đức Mẹ cũng mặc áo đỏ. Bạn thấy màu đỏ lặp lại ấy làm gì?", [
   ("Nối hai người", "Bạn thấy màu đỏ nối thiên thần với Đức Mẹ.", None),
   ("Cân bằng hai bên", "Bạn thấy hai mảng đỏ giữ thăng bằng cho tranh.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt hai người nhé.", None),
 ], fb="Màu lặp lại là sợi chỉ nối hai đầu bức tranh.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn cuốn sách và chiếc bàn đá ở giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tấm khăn trong suốt", "Bạn để ý tấm khăn mỏng trong suốt rủ xuống.", q("Q2C.2_A")),
   ("Những chữ trên trang", "Bạn để ý trang sách có chữ dưới tay Đức Mẹ.", q("Q2C.2_B")),
   ("Chân bàn chạm trổ", "Bạn để ý chân bàn chạm vỏ sò, chân thú.", q("Q2C.2_C")),
 ], fb="Chiếc bàn đá đứng giữa hai nhân vật như một ranh giới."),
 "Q2C.2_A": Q("Mình đã phóng to cuốn sách trên màn hình rồi đó: bàn tay đặt trên trang sách, tấm khăn mỏng trong suốt rủ xuống mép bàn. Bạn thấy tấm khăn ấy thế nào?", [
   ("Rất tinh tế", "Bạn thấy tấm khăn mỏng như sương, vẽ rất khéo.", None),
   ("Như che giấu điều gì", "Bạn thấy tấm khăn như che một bí mật.", None),
   ("Mình không để ý", "Bạn thấy nó chỉ là tấm khăn.", None),
   ("Mình không nhìn rõ", "Không sao, tấm khăn rất mỏng; bạn thử nhìn mép bàn nhé.", None),
 ], fb="Vẽ được một tấm khăn trong suốt là việc rất khó.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Có cách hiểu cho rằng tấm khăn tượng trưng cho những lời tiên tri trong Cựu Ước, nay sắp thành sự thật. Bạn thấy cách hiểu ấy thế nào?", [
   ("Sâu sắc", "Bạn thấy một chi tiết nhỏ mang ý nghĩa lớn.", None),
   ("Hơi xa", "Bạn thấy cách hiểu ấy hơi xa.", None),
   ("Mình thích nhìn nó đẹp", "Bạn thích nhìn tấm khăn như một chi tiết đẹp.", None),
 ], fb="Một biểu tượng chỉ là một cách đọc, không phải cách duy nhất.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi về tấm khăn, cuốn sách", "C5")),
 "Q2C.4_A": Q("Bạn nghĩ Đức Mẹ đang đọc gì khi thiên thần đến?", [
   ("Kinh Thánh", "Bạn nghĩ bà đang đọc Kinh Thánh.", None),
   ("Một lời cầu nguyện", "Bạn nghĩ bà đang đọc một lời cầu nguyện.", None),
   ("Không quan trọng", "Bạn thấy điều quan trọng là bà vừa bị ngắt quãng.", None),
 ], fb="Trang sách có chữ Latin nhưng không thành nghĩa, như để suy niệm hình dáng chữ.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Trang sách có những chữ cái và ký hiệu viết tắt Latin nhưng không thành câu có nghĩa. Bạn nghĩ vì sao?", [
   ("Để trông giống sách thật", "Bạn nghĩ họa sĩ chỉ muốn trang sách trông thật.", None),
   ("Để người xem không đọc được", "Bạn nghĩ đó là bí mật giữa Đức Mẹ và trang sách.", None),
   ("Một lối đọc thiêng liêng", "Bạn nghĩ Đức Mẹ đang ngẫm hình dáng chữ.", None),
 ], fb="Có ý kiến cho rằng Đức Mẹ đang suy niệm theo một lối đọc thiêng liêng.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi chữ trên trang sách", "C5")),
 "Q2C.3_B": Q("Nếu Đức Mẹ đang làm việc khác, như may vá, thay vì đọc sách, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Đời thường hơn", "Bạn thấy cảnh sẽ đời thường hơn.", None),
   ("Mất vẻ suy tư", "Bạn thấy sẽ mất vẻ suy tư, chiêm niệm.", None),
   ("Không khác mấy", "Bạn thấy điều chính vẫn là tin báo.", None),
 ], fb="Thử đổi một hành động là cách thấy họa sĩ đã chọn kỹ thế nào.", d=b("BRANCH_3A")),
 "Q2C.2_C": Q("Chân bàn đá được chạm vỏ sò, lá cuộn và chân thú. Bạn thấy chiếc bàn giống gì?", [
   ("Một bàn thờ", "Bạn thấy nó giống một bàn thờ.", None),
   ("Một ngôi mộ", "Bạn thấy nó nặng nề như một ngôi mộ đá.", None),
   ("Một món đồ quý", "Bạn thấy nó như món đồ quý của nhà quyền thế.", None),
 ], fb="Chiếc bàn có lẽ lấy mẫu từ một ngôi mộ do Verrocchio tạc.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi chiếc bàn đá", "C4")),
 "Q2C.3_C": Q("Chiếc bàn có lẽ lấy mẫu từ ngôi mộ nhà Medici do chính thầy của Leonardo tạc. Bạn thấy chi tiết ấy nói gì?", [
   ("Học trò học từ thầy", "Bạn thấy Leonardo học hỏi từ tác phẩm của thầy.", None),
   ("Gợi sự sống và cái chết", "Bạn thấy một ngôi mộ trong cảnh báo tin sự sống là một sự đối lập.", None),
   ("Chỉ là đồ trang trí", "Bạn thấy đó chỉ là món đồ đẹp trong tranh.", None),
 ], fb="Bức tranh gắn kết những chủ đề sự sống, cái chết và tái sinh.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn ra phong cảnh xa phía sau nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Núi nhọn", "Bạn để ý ngọn núi nhọn mờ xanh.", q("Q2D.2_A")),
   ("Bến cảng xa", "Bạn để ý bến cảng có tàu thuyền.", q("Q2D.2_A")),
   ("Hàng cây bách", "Bạn để ý hàng cây bách sẫm thẳng đứng.", q("Q2D.2_B")),
   ("Sương xanh", "Bạn để ý làn sương xanh phủ lên mọi thứ ở xa.", q("Q2D.2_C")),
 ], fb="Phong cảnh xa mở bức tranh ra thế giới bên ngoài."),
 "Q2D.2_A": Q("Mình đã phóng to phong cảnh trên màn hình rồi đó: núi nhọn mờ xanh, mặt biển, những con tàu và bến cảng nhỏ. Phong cảnh ấy cho bạn cảm giác gì?", [
   ("Như giấc mơ", "Bạn thấy phong cảnh như trong mơ.", None),
   ("Rất xa", "Bạn thấy nó xa xăm, khó với tới.", None),
   ("Sống động", "Bạn thấy có tàu thuyền, bến cảng, một thế giới đang sống.", None),
   ("Mình không chắc", "Không chắc cũng không sao, phong cảnh khá nhỏ; bạn thử nhìn kỹ bến cảng nhé.", None),
 ], fb="Leonardo vẽ phong cảnh như một thế giới riêng.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Núi và biển càng xa càng nhạt và xanh. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Sâu thẳm", "Bạn thấy không gian sâu thẳm.", None),
   ("Có không khí", "Bạn thấy như có hơi nước, có không khí giữa mình và núi.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so màu cây bách gần với núi xa nhé.", None),
 ], fb="Cách vẽ này gọi là phối cảnh không khí, một nét riêng của Leonardo.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi về phối cảnh không khí, sfumato", "C9")),
 "Q2D.4_A": Q("Nếu phải đặt tên cho phong cảnh ấy, bạn chọn tên nào?", [
   ("Thế giới bên ngoài", "Bạn chọn \"thế giới bên ngoài\".", None),
   ("Miền đất hứa", "Bạn chọn \"miền đất hứa\".", None),
   ("Buổi sớm", "Bạn chọn \"buổi sớm\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho phong cảnh là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2D.2_B": Q("Hàng cây bách sẫm đứng thẳng như những cột trụ sau bức tường thấp. Bạn thấy chúng làm gì cho bức tranh?", [
   ("Như hàng rào", "Bạn thấy chúng như hàng rào tách vườn với thế giới.", None),
   ("Tạo nhịp", "Bạn thấy chúng tạo nhịp đều đặn.", None),
   ("Làm phong cảnh sáng hơn", "Bạn thấy thân cây tối làm phong cảnh xa sáng hơn.", None),
 ], fb="Cây sẫm ở gần làm khoảng xa phía sau như sáng lên.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Một bức tường thấp ngăn khu vườn với thế giới bên ngoài. Bạn thấy bức tường ấy có ý nghĩa gì không?", [
   ("Khu vườn khép kín", "Bạn thấy khu vườn như một nơi được bảo vệ.", None),
   ("Ranh giới trời và đất", "Bạn thấy bức tường như ranh giới giữa thiêng và đời.", None),
   ("Chỉ là bức tường", "Bạn thấy đó chỉ là một phần của khu vườn.", None),
 ], fb="Một khu vườn có tường bao thường xuất hiện trong cảnh Truyền tin.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Làn sương xanh phủ lên núi, biển và bến cảng. Bạn thấy màu xanh ấy hợp với hai nhân vật thế nào?", [
   ("Làm họ nổi bật", "Bạn thấy nền xanh làm hai nhân vật nổi bật hơn.", None),
   ("Làm cảnh mơ màng", "Bạn thấy cả cảnh như trong mơ.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt nhân vật rồi phong cảnh nhé.", None),
 ], fb="Màu xanh của phong cảnh đối lập với đỏ của áo.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu sau lưng hai nhân vật là bức tường kín, không có phong cảnh, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Ngột ngạt", "Bạn thấy bức tranh sẽ ngột ngạt.", None),
   ("Tập trung hơn", "Bạn thấy mắt sẽ chỉ tập trung vào hai người.", None),
   ("Giống tranh cũ hơn", "Bạn thấy nó sẽ giống những bức Truyền tin trong nhà kín hơn.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy gì nổi rõ nhất?", [
   ("Hai người hai bên", "Bạn thấy thiên thần và Đức Mẹ đứng hai đầu tranh.", None),
   ("Khoảng trống ở giữa", "Bạn thấy khoảng trống giữa hai người mở ra phong cảnh.", None),
   ("Những đường thẳng của ngôi nhà", "Bạn thấy góc nhà đá và sàn đá kẻ đường thẳng.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn từ thiên thần sang Đức Mẹ nhé.", None),
 ], fb="Bố cục ngang dài để hai nhân vật đối diện nhau qua một khoảng trống.", d=q("Q2E.2")),
 "Q2E.2": Q("Kiến trúc được vẽ theo luật phối cảnh, với một điểm tụ ở giữa. Bạn thấy những đường thẳng ấy dẫn mắt về đâu?", [
   ("Về phong cảnh xa", "Bạn thấy chúng dẫn mắt ra phong cảnh giữa tranh.", None),
   ("Về Đức Mẹ", "Bạn thấy chúng dẫn mắt về phía Đức Mẹ.", None),
   ("Mình không nhận ra", "Bạn không thấy rõ đường dẫn nào.", None),
 ], fb="Phối cảnh một điểm tụ là bài học quen thuộc của tranh Phục Hưng.", d=q("Q2E.5"),
    **trig("Người dùng hỏi về phối cảnh", "C8")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng bạn đứng thấp và lệch sang phải, như đứng trước một bàn thờ phụ. Bạn nghĩ cánh tay Đức Mẹ sẽ trông thế nào?", [
   ("Bình thường hơn", "Bạn nghĩ cánh tay sẽ trông đúng hơn.", None),
   ("Vẫn dài", "Bạn nghĩ cánh tay vẫn dài.", None),
   ("Mình khó tưởng tượng", "Bạn thấy khó tưởng tượng, và điều đó cũng dễ hiểu.", None),
   ("Mình không chắc", "Không sao, bạn thử nghiêng màn hình nhìn từ dưới lên nhé.", None),
 ], fb="Có ý kiến cho rằng Leonardo đã tính đến góc nhìn ấy.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Bầu trời xa", "Bạn thấy bầu trời và núi xa sáng nhất.", q("Q2E.3_C")),
   ("Áo thiên thần", "Bạn thấy tay áo trắng của thiên thần sáng lên.", q("Q2E.3_A")),
   ("Chiếc bàn đá", "Bạn thấy chiếc bàn đá trắng sáng.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng sáng tối nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng mềm làm hai nhân vật nổi khối.", _light_entry=True),
 "Q2E.3_A": Q("Tay áo thiên thần và bàn đá sáng lên trên nền cỏ tối. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Nổi khối", "Bạn thấy mọi thứ nổi khối như tượng.", None),
   ("Mềm mại", "Bạn thấy ánh sáng chuyển mềm, không gắt.", None),
   ("Trang nghiêm", "Bạn thấy sáng tối làm cảnh trang nghiêm.", None),
 ], fb="Leonardo dùng sáng tối để làm mềm hình dáng nhân vật.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về ánh sáng", "C9")),
 "Q2E.3_B": Q("Đỏ của áo, xanh của khăn và phong cảnh, nâu của cỏ. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Cân bằng", "Bạn thấy màu ấm và lạnh cân nhau.", None),
   ("Trầm ấm", "Bạn thấy bức tranh trầm ấm.", None),
   ("Phong cảnh nổi bật", "Bạn thấy phong cảnh xanh sáng nổi giữa màu tối.", None),
 ], fb="Những mảng màu lớn giữ nhịp cho cả bức tranh.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Bầu trời và phong cảnh xa sáng hơn tiền cảnh. Bạn thấy điều đó tạo cảm giác gì?", [
   ("Như cửa sổ ra thế giới", "Bạn thấy khoảng giữa như cửa sổ mở ra.", None),
   ("Như ánh sáng từ xa đến", "Bạn thấy ánh sáng như đến từ nơi thiên thần bay tới.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so độ sáng gần và xa nhé.", None),
 ], fb="Một khoảng xa sáng ở giữa tranh kéo mắt người xem vào sâu.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to thảm cỏ trên màn hình rồi đó: những bông hoa nhỏ trắng, xanh, đỏ rải trên thảm cỏ sẫm. Bạn nghĩ thảm cỏ hoa thêm gì cho bức tranh?", [
   ("Sự sống", "Bạn thấy thảm hoa gợi sự sống, mùa xuân.", None),
   ("Sự tỉ mỉ", "Bạn thấy từng cánh hoa vẽ tỉ mỉ, như người quan sát thiên nhiên.", None),
   ("Một khu vườn thiêng", "Bạn thấy thảm hoa như khu vườn thiêng.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn phía dưới, giữa hai nhân vật nhé.", None),
 ], fb="Leonardo là người quan sát thiên nhiên tỉ mỉ từ rất sớm.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Thiên thần giơ tay chào, Đức Mẹ giơ tay đáp. Bạn thấy hai bàn tay ấy nói chuyện với nhau thế nào?",
   "Nếu Đức Mẹ đứng dậy đi về phía thiên thần, bạn nghĩ cảm giác bức tranh sẽ đổi ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Một tay Đức Mẹ còn đặt trên sách, tay kia đã giơ lên. Bạn thấy khoảnh khắc ấy là trước hay sau khi nghe tin?",
   "Nếu cuốn sách đã gấp lại, bạn nghĩ câu chuyện sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Đôi cánh như cánh chim, phong cảnh mở ra phía sau. Bạn thấy thiên thần vừa bay tới từ đâu?",
   "Nếu không có phong cảnh, bạn có còn cảm thấy thiên thần đến từ xa không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Bàn đá nặng nề ở gần, núi biển nhẹ nhàng ở xa. Bạn thấy hai thứ ấy cân nhau thế nào?",
   "Nếu chiếc bàn đá nhỏ và đơn giản, bạn nghĩ khoảng giữa tranh sẽ ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Cánh tay Đức Mẹ trông dài, có lẽ vì góc nhìn từ bàn thờ phụ. Bạn thấy chỗ 'sai' ấy làm phiền hay thú vị?",
   "Nếu Leonardo vẽ đúng hoàn toàn, bạn nghĩ mình có nhận ra điều gì khác không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Phong cảnh xa mờ dần trong sương xanh. Bạn thấy nét vẽ ấy báo trước điều gì ở Leonardo sau này?",
   "Nếu phong cảnh rõ nét như tiền cảnh, bạn nghĩ không gian còn sâu không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm của một lời báo tin.", q("Q3A.2_A")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng giữa hai nhân vật.", q("Q3A.2_B")),
   ("Ngỡ ngàng", "Bạn thấy khoảnh khắc ngỡ ngàng của Đức Mẹ.", q("Q3A.2_C")),
   ("Yên bình", "Bạn thấy một khu vườn yên bình.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: trang nghiêm, dịu dàng và chờ đợi.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự trang nghiêm hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở thiên thần quỳ", "Bạn thấy nó ở tư thế quỳ của thiên thần.", None),
   ("Ở bàn đá", "Bạn thấy nó ở chiếc bàn đá như bàn thờ.", None),
   ("Ở kiến trúc", "Bạn thấy nó ở ngôi nhà đá cân đối.", None),
 ], fb="Sự trang nghiêm được dựng bằng cả người lẫn kiến trúc.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự dịu dàng ấy làm bạn cảm thấy thế nào?", [
   ("Bình yên", "Bạn thấy bình yên.", None),
   ("Xúc động", "Bạn thấy xúc động trước một tin vui.", None),
   ("Muốn nhìn lâu", "Bạn muốn ngắm lâu hơn.", None),
 ], fb="Sự dịu dàng là không khí chung của cảnh.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự dịu dàng rõ hơn. Đó là chi tiết nào?", [
   ("Gương mặt nghiêng", "Bạn chọn gương mặt nghiêng của thiên thần.", q("Q3A.4")),
   ("Tấm khăn trong suốt", "Bạn chọn tấm khăn mỏng dưới cuốn sách.", q("Q3A.4")),
   ("Sương xanh", "Bạn chọn làn sương xanh phía xa; mình cùng nghĩ thêm về những nét riêng của Leonardo nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự ngỡ ngàng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở bàn tay Đức Mẹ", "Bạn thấy nó ở bàn tay giơ lên.", None),
   ("Ở cuốn sách còn mở", "Bạn thấy nó ở cuốn sách còn đang đọc dở.", None),
   ("Ở khoảng trống giữa hai người", "Bạn thấy nó ở khoảng lặng giữa hai người.", None),
 ], fb="Khoảnh khắc ngay sau lời báo là trọng tâm của cảnh Truyền tin.", d=q("Q3A.4"),
    **trig("Người dùng hỏi Truyền tin là cảnh gì", "C2")),
 "Q3A.2_D": Q("Sự yên bình hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở thảm cỏ hoa", "Bạn thấy nó ở thảm cỏ đầy hoa.", None),
   ("Ở phong cảnh xa", "Bạn thấy nó ở bến cảng yên ả.", None),
   ("Ở ánh sáng mềm", "Bạn thấy nó ở ánh sáng dịu.", None),
 ], fb="Thiên nhiên làm khoảnh khắc thiêng thêm êm dịu.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ thiên thần sang Đức Mẹ, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ báo tin sang đón nhận", "Bạn thấy từ lời báo sang sự đón nhận.", None),
   ("Từ động sang tĩnh", "Bạn thấy từ thiên thần vừa đến sang Đức Mẹ ngồi yên.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải một lần nữa nhé.", None),
 ], fb="Đọc tranh từ trái sang phải là đọc câu chuyện Truyền tin.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại thiên thần", "Bạn muốn nhìn lại thiên thần, mình cùng quay về bên trái nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đứng khi tranh treo trên bàn thờ phụ.", b("BRANCH_3B")),
   ("Những bước đầu của Leonardo", "Bạn chọn tìm những nét riêng của Leonardo trong bức tranh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc thiêng, cũng có thể giữ lại bước đầu của một họa sĩ. Theo bạn, bức tranh này giữ lại điều gì?", [
   ("Khoảnh khắc Truyền tin", "Bạn thấy bức tranh giữ lại khoảnh khắc báo tin.", None),
   ("Bước đầu của Leonardo", "Bạn thấy bức tranh giữ lại những bước đầu của một thiên tài.", None),
   ("Cả hai", "Bạn thấy bức tranh giữ lại cả hai.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Đây là tác phẩm lớn sớm nhất còn lại của Leonardo.", d=q("Q3A.6"),
    **trig("Người dùng hỏi ai vẽ, vẽ khi nào", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy sự dịu dàng ấy.", None),
   ("Có lẽ khác", "Bạn nghĩ người biết chuyện Leonardo sẽ nhìn khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý cánh, người để ý cánh tay, người để ý phong cảnh.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Có ý kiến cho rằng tranh vốn treo trên một bàn thờ phụ, người xem đứng thấp và lệch sang bên. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người đang cầu nguyện", "Bạn thấy mình như người quỳ cầu nguyện trước bàn thờ.", q("Q3B.2_A")),
   ("Như người đứng ngoài vườn", "Bạn thấy mình như người đứng bên bức tường nhìn vào.", q("Q3B.2_B")),
   ("Như một thiên thần thứ hai", "Bạn thấy mình như đứng sau lưng thiên thần.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người quỳ cầu nguyện trước bức tranh, bạn sẽ nhìn vào đâu nhiều nhất?", [
   ("Đức Mẹ", "Bạn sẽ nhìn Đức Mẹ nhiều nhất.", None),
   ("Thiên thần", "Bạn sẽ nhìn thiên thần.", None),
   ("Phong cảnh", "Bạn sẽ nhìn phong cảnh ở giữa.", None),
 ], fb="Đặt mình vào chỗ người xem xưa là cách hiểu bức tranh.", d=q("Q3B.5"),
    **trig("Người dùng hỏi ai đặt vẽ bức tranh", "C3")),
 "Q3B.2_B": Q("Đứng ngoài bức tường nhìn vào, bạn cảm thấy thế nào?", [
   ("Như được chứng kiến điều bí mật", "Bạn thấy mình như chứng kiến một điều bí mật.", None),
   ("Không dám vào", "Bạn thấy không nên bước vào khu vườn ấy.", None),
   ("Tò mò", "Bạn muốn nghe hai người nói gì.", None),
 ], fb="Cảm giác của người xem là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Đứng sau lưng thiên thần, bạn thấy Đức Mẹ thế nào?", [
   ("Xa và thiêng", "Bạn thấy Đức Mẹ xa và thiêng liêng.", None),
   ("Gần và hiền", "Bạn thấy Đức Mẹ gần gũi, hiền hậu.", None),
   ("Như đang chờ", "Bạn thấy Đức Mẹ như đang chờ câu tiếp theo.", None),
 ], fb="Đứng ở vị trí một nhân vật làm mình hiểu nhân vật hơn.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng Đức Mẹ có thể đáp lại một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Sao có thể như thế", "Bạn nghe bà hỏi \"sao có thể như thế\".", None),
   ("Xin vâng", "Bạn nghe bà nói \"xin vâng\".", None),
   ("Mình không đoán được", "Một cử chỉ tay thì khó đoán lời, có lẽ bà để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh treo ngay giữa bàn thờ chính, người xem đứng thẳng trước mặt. Bạn nghĩ Leonardo sẽ phải vẽ khác đi thế nào?", [
   ("Vẽ cánh tay bình thường", "Bạn nghĩ cánh tay Đức Mẹ sẽ được vẽ bình thường.", None),
   ("Không cần khác", "Bạn nghĩ bức tranh vẫn như thế.", None),
   ("Phối cảnh sẽ khác", "Bạn nghĩ cả phối cảnh sẽ được tính lại.", None),
 ], fb="Tưởng tượng một chỗ treo khác giúp thấy họa sĩ đã tính tới người xem thế nào.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi vì sao phối cảnh lạ", "C8")),
}

B3C = {
 "Q3C.1": Q("Đây là tác phẩm lớn đầu tiên của Leonardo, nhưng đã có sfumato và phối cảnh không khí, những nét sau này làm nên Mona Lisa. Bạn thấy điều đó thế nào?", [
   ("Thú vị", "Bạn thấy thú vị khi tìm dấu vết thiên tài từ sớm.", q("Q3C.2_A")),
   ("Bất ngờ", "Bạn bất ngờ khi một học trò đã vẽ được như vậy.", q("Q3C.2_B")),
   ("Mình thấy còn non", "Bạn thấy vẫn còn vài chỗ non tay như cánh tay Đức Mẹ.", q("Q3C.2_C")),
 ], fb="Những tác phẩm đầu tay thường chứa mầm của những gì sẽ đến.",
    **trig("Người dùng hỏi về sfumato, kỹ thuật Leonardo", "C9")),
 "Q3C.2_A": Q("Nhớ lại một việc đầu tiên bạn làm, như bài vẽ hay bài viết đầu tiên. Nó có chứa điều gì bạn vẫn giữ tới giờ không?", [
   ("Có", "Bạn nhận ra mình vẫn giữ vài thói quen từ lúc đầu.", None),
   ("Không", "Bạn thấy mình đã thay đổi nhiều.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Bức tranh từng được cho là của Ghirlandaio, rồi mới được nhận ra là của Leonardo. Bạn nghĩ người ta dựa vào đâu để nhận ra?", [
   ("Cách vẽ phong cảnh", "Bạn nghĩ nhờ phong cảnh mờ xa đặc trưng.", None),
   ("Một bản vẽ phác", "Bạn nghĩ nhờ một bản vẽ phác của Leonardo.", None),
   ("Con mắt chuyên gia", "Bạn nghĩ nhờ con mắt của người am hiểu.", None),
 ], fb="Một bản vẽ tay áo thiên thần ở Oxford đã củng cố nhận định này.", d=q("Q3C.3"),
    **trig("Người dùng hỏi bức tranh từng được cho là của ai", "C10")),
 "Q3C.2_C": Q("Bức tranh bị chê vài chỗ chưa chính xác, nhưng vẫn là một trong những bức Truyền tin nổi tiếng nhất. Bạn thấy điều gì giữ nó nổi tiếng?", [
   ("Vẻ đẹp tổng thể", "Bạn thấy vẻ đẹp tổng thể vượt qua những chỗ sai.", None),
   ("Tên tuổi Leonardo", "Bạn thấy tên Leonardo làm nó nổi tiếng.", None),
   ("Phong cảnh", "Bạn thấy phong cảnh đẹp là điểm mạnh nhất.", None),
 ], fb="Một bức tranh có thể vừa chưa hoàn hảo vừa rất đáng nhớ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh để tìm những dấu hiệu của Leonardo. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nhìn bức tranh như bước đầu của Leonardo. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi biết bối cảnh, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó quý hơn", "Bạn thấy bức tranh quý hơn như một khởi đầu.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại phong cảnh", "Bạn muốn nhìn lại phong cảnh, mình cùng ra phía xa nhé.", b("BRANCH_2D")),
 ], fb="Biết lịch sử một bức tranh thường làm nó đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ khi nào?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Truyền tin là cảnh gì?", "", q("Q3D.2_B"), {"context": ["C2", "C6"]}),
   ("Cuốn sách và bàn đá?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Vì sao cánh tay dài lạ?", "", q("Q3D.2_D"), {"context": ["C8"]}),
   ("Đôi cánh có bị sửa?", "", q("Q3D.2_E"), {"context": ["C7", "C9"]}),
   ("Từng được cho là của ai?", "", q("Q3D.2_F"), {"context": ["C10"]}),
   ("Tranh có rời Uffizi không?", "", q("Q3D.2_G"), {"context": ["C11"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Leonardo vẽ bức tranh khi còn là học trò của Verrocchio, có lẽ cho các tu sĩ một tu viện gần Florence. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, như bài thi của học trò", "Bạn thấy bức tranh như bài thi tốt nghiệp của Leonardo.", S4),
   ("Mình tò mò về tu viện", "Bạn tò mò bức tranh từng treo ở đâu trong tu viện.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết hoàn cảnh vẽ giúp mình đọc tranh rõ hơn."),
 "Q3D.2_B": Q("Truyền tin là cảnh thiên thần báo tin Đức Mẹ sẽ sinh Chúa Giêsu; cành huệ là biểu tượng trinh khiết và của Florence. Bạn thấy Leonardo kể cảnh ấy khác ở đâu?", [
   ("Ngoài trời, nhìn ra xa", "Bạn thấy khác ở chỗ cảnh diễn ra ngoài vườn, nhìn ra phong cảnh.", S4),
   ("Thiên nhiên tỉ mỉ", "Bạn thấy khác ở thảm hoa và đôi cánh như thật.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Một câu chuyện quen thuộc được kể lại theo cách riêng."),
 "Q3D.2_C": Q("Bàn đá lấy mẫu từ mộ nhà Medici do Verrocchio tạc; tấm khăn tượng trưng lời tiên tri. Bạn có muốn nhìn lại chiếc bàn không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về cuốn sách và bàn đá nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_D": Q("Cánh tay dài có thể do Leonardo tính góc nhìn từ bàn thờ phụ, thấp và lệch bên. Bạn có muốn nhìn lại Đức Mẹ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Đức Mẹ nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một chỗ 'sai' có thể là dấu vết của một nghiên cứu."),
 "Q3D.2_E": Q("Đôi cánh vốn giống cánh chim bay, về sau bị người khác kéo dài; phong cảnh đã có sfumato. Bạn thấy điều gì thú vị nhất?", [
   ("Đôi cánh bị sửa", "Bạn thấy thú vị khi bức tranh bị sửa sau này.", None),
   ("Sfumato từ sớm", "Bạn thấy thú vị khi nét riêng của Leonardo có từ rất sớm.", None),
   ("Cánh chim thật", "Bạn thấy thú vị khi Leonardo học từ chim thật.", None),
 ], fb="Mỗi chi tiết là một mảnh ghép về Leonardo thời trẻ.", d=S4),
 "Q3D.2_F": Q("Bức tranh từng được gán cho Ghirlandaio, rồi năm 1869 mới được nhận ra là của Leonardo. Bạn thấy chuyện ấy nói gì về việc xác định tác giả?", [
   ("Rất khó", "Bạn thấy xác định tác giả tranh cổ rất khó.", S4),
   ("Cần nhiều bằng chứng", "Bạn thấy cần bản vẽ phác và phân tích kỹ.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Nhiều bức tranh cổ từng đổi tên tác giả."),
 "Q3D.2_G": Q("Năm 2007 bức tranh được đưa sang Tokyo dù bị phản đối; trước đó nó chỉ rời bảo tàng ba lần. Bạn nghĩ có nên cho mượn kiệt tác đi xa không?", [
   ("Nên, để nhiều người được xem", "Bạn thấy nên chia sẻ kiệt tác với thế giới.", S4),
   ("Không nên, quá rủi ro", "Bạn thấy rủi ro hư hỏng quá lớn.", S4),
   ("Tùy trường hợp", "Bạn thấy cần cân nhắc từng lần.", S4),
 ], fb="Câu hỏi cho mượn kiệt tác vẫn được tranh luận ở nhiều bảo tàng."),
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
   ("Qua mắt thiên thần", "Bạn nhìn từ thiên thần: làm sao báo tin mà không làm cô gái sợ.", None),
   ("Qua mắt Đức Mẹ", "Bạn nhìn từ Đức Mẹ: một buổi đọc sách bỗng thay đổi cả cuộc đời.", None),
   ("Qua mắt Leonardo trẻ", "Bạn nhìn từ người học trò: bức tranh lớn đầu tiên của mình.", None),
   ("Qua mắt một tu sĩ", "Bạn nhìn từ người tu sĩ cầu nguyện trước bức tranh mỗi ngày.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước khoảnh khắc báo tin ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn thiên thần Gabriel quỳ trên cỏ hoa, giơ tay chào, cầm cành huệ trắng.",
  "Bạn đã để ý Đức Mẹ ngẩng lên, bàn tay giơ lên và cánh tay đặt trên sách dài một cách lạ.",
  "Bạn nhớ cuốn sách với tấm khăn trong suốt trên chiếc bàn đá chạm trổ.",
  "Bạn đã nhìn ra phong cảnh xa: hàng cây bách, núi nhọn, bến cảng trong sương xanh.",
  "Bạn nhớ những đường phối cảnh và thảm cỏ hoa vẽ tỉ mỉ của Leonardo thời trẻ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
