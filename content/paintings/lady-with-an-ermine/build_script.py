"""Kịch bản Socratic: Người đàn bà bế chồn ermine (Leonardo da Vinci). Chạy: python content/paintings/lady-with-an-ermine/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Lady with an Ermine"
BRIEF = {
 "title_vi": "Người đàn bà bế chồn ermine", "artist_vi": "Leonardo da Vinci", "painting_type": "portrait",
 "figure_terms": "cô gái / người phụ nữ",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Gương mặt", "short": "Gương mặt",
   "keywords": ["gương mặt", "ánh mắt", "nụ cười", "quay đầu", "nhìn sang"]},
  {"id": "BRANCH_2B", "title": "Con chồn trắng", "short": "Con chồn trắng",
   "keywords": ["con chồn", "con vật", "ermine", "lông trắng", "móng vuốt"]},
  {"id": "BRANCH_2C", "title": "Bàn tay", "short": "Bàn tay",
   "keywords": ["bàn tay", "ngón tay", "khớp tay", "vuốt ve", "móng tay"]},
  {"id": "BRANCH_2D", "title": "Trang phục và trang sức", "short": "Trang phục và trang sức",
   "keywords": ["chuỗi hạt", "áo", "tay áo", "kiểu tóc", "dải băng", "khăn voan"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "cảm xúc kín đáo của người phụ nữ"},
                 "BRANCH_3B": {"title": "Người không nhìn mình", "focus": "người xem chứng kiến một ánh nhìn hướng đi nơi khác"},
                 "BRANCH_3C": {"title": "Điều ngoài khung tranh", "focus": "người hay điều cô gái đang quay sang nhìn"}},
 "facts": [
  {"code": "C1", "topic": "Người trong tranh", "source": W, "keywords": ["là ai", "cô gái là ai", "cecilia", "sforza", "người mẫu"],
   "trigger_condition": "Hỏi người phụ nữ là ai",
   "content": "Người phụ nữ được xác định khá chắc chắn là Cecilia Gallerani, người tình của Ludovico Sforza, Công tước Milan. Leonardo da Vinci khi ấy là họa sĩ của triều đình Sforza và vẽ bức chân dung khoảng 1489–1491."},
  {"code": "C2", "topic": "Vẽ trên gỗ óc chó", "source": W, "keywords": ["chất liệu", "gỗ", "kích thước", "vân tay", "vẽ bằng gì"],
   "trigger_condition": "Hỏi bức tranh vẽ trên chất liệu gì, lớn cỡ nào",
   "content": "Tranh vẽ sơn dầu trên một tấm gỗ óc chó nguyên khối, mỏng chỉ 4–5 mm, kích thước nhỏ: 54,8 × 40,3 cm. Leonardo ưa gỗ óc chó dù họa sĩ vùng Lombardy ít dùng; tấm gỗ có lẽ cùng một cây với gỗ của bức 'La Belle Ferronnière'. Trên gương mặt và đầu con vật còn dấu vân tay, điều thường gặp trong tranh Leonardo."},
  {"code": "C3", "topic": "Một trong bốn chân dung phụ nữ", "source": W, "keywords": ["mona lisa", "chân dung phụ nữ", "bao nhiêu bức", "leonardo vẽ"],
   "trigger_condition": "Hỏi Leonardo còn vẽ chân dung phụ nữ nào khác",
   "content": "Đây là bức thứ hai trong bốn chân dung phụ nữ còn lại của Leonardo; ba bức kia là 'Ginevra de' Benci', 'La Belle Ferronnière' và 'Mona Lisa'."},
  {"code": "C4", "topic": "Cú xoay người", "source": W, "keywords": ["xoay người", "quay đầu", "bố cục", "xoắn ốc", "đang nghe"],
   "trigger_condition": "Hỏi về dáng người, vì sao cô quay đầu",
   "content": "Thân người quay ba phần tư sang phải, còn gương mặt quay sang trái; con vật trong tay cũng xoay theo cùng một nhịp. Bố cục tạo thành một hình xoắn ốc kiểu kim tự tháp, cho thấy mối quan tâm suốt đời của Leonardo tới chuyển động. Nhà thơ triều đình Bernardo Bellincioni là người đầu tiên viết rằng Cecilia như đang lắng nghe một người không thấy trong tranh."},
  {"code": "C5", "topic": "Con vật không có thật", "source": W, "keywords": ["con chồn", "chồn ermine", "chồn sương", "quá to", "con vật gì"],
   "trigger_condition": "Hỏi con vật là con gì",
   "content": "Con vật thường được gọi là chồn ermine nhưng trông giống một con chồn sương bạch tạng, và quá to so với chồn ermine thật. Theo nhà sử học nghệ thuật Luke Syson, Leonardo không định vẽ cho giống thật: ông tạo ra một con vật thần thoại, ghép từ nhiều con vật ông vẽ nghiên cứu thời đó."},
  {"code": "C6", "topic": "Ý nghĩa con chồn", "source": W, "certainty": "contested", "keywords": ["ý nghĩa", "biểu tượng", "trong sạch", "tên cecilia", "huy hiệu"],
   "trigger_condition": "Hỏi con chồn có ý nghĩa gì",
   "content": "Có nhiều cách hiểu, thường được dùng cùng nhau. Chồn ermine lông trắng mùa đông là biểu tượng của sự trong sạch: Leonardo từng ghi rằng nó thà chết chứ không làm bẩn bộ lông. Chồn ermine cũng là biểu tượng riêng của Ludovico Sforza, người được nhận Huân chương Ermine năm 1488. Ngoài ra, chữ Hy Lạp 'galê' chỉ loài chồn còn là cách chơi chữ với họ Gallerani."},
  {"code": "C7", "topic": "Bàn tay được vẽ kỹ", "source": W, "keywords": ["bàn tay", "ngón tay", "móng tay", "gân tay", "khớp"],
   "trigger_condition": "Hỏi về bàn tay",
   "content": "Leonardo vẽ bàn tay đang duỗi của Cecilia rất chi tiết: hình dạng từng móng tay, nếp nhăn quanh khớp, cả đường gân chuyển động khi ngón tay cong lại. Đây là một ví dụ cho thấy hiểu biết sâu của ông về cơ thể người."},
  {"code": "C8", "topic": "Nền đen không phải bản gốc", "source": W, "keywords": ["nền đen", "phông nền", "vẽ đè", "chữ ký", "phục chế"],
   "trigger_condition": "Hỏi vì sao nền tranh màu đen",
   "content": "Một phân tích kỹ thuật năm 1992 cho thấy nền tranh ban đầu có lẽ màu xám xanh, bị vẽ đè màu đen vào giữa thế kỷ 18; dòng chữ ký ở góc trên bên trái có lẽ cũng được thêm vào lúc đó. Ngoài phần nền, tranh còn khá nguyên vẹn, trái với nhận định trước đây rằng nó bị vẽ đè nhiều."},
  {"code": "C9", "topic": "Trang phục và kiểu tóc", "source": W, "keywords": ["trang phục", "áo", "kiểu tóc", "khăn voan", "thời trang"],
   "trigger_condition": "Hỏi về trang phục, kiểu tóc",
   "content": "Chiếc váy kiểu Tây Ban Nha rất thời thượng ở Milan khi ấy. Một tấm choàng lụa vắt qua vai trái, được Leonardo vẽ đơn giản hơn cách mặc thông thường để không rối mắt. Tóc búi theo kiểu 'coazzone': ép sát đầu, có tấm voan mỏng viền chỉ vàng và một bím tóc dài phía sau."},
  {"code": "C10", "topic": "Hành trình của bức tranh", "source": W, "keywords": ["ở đâu", "bảo tàng", "kraków", "phát xít", "ba lan"],
   "trigger_condition": "Hỏi bức tranh hiện ở đâu",
   "content": "Hoàng thân Adam Jerzy Czartoryski mua bức tranh ở Ý năm 1798. Năm 1939 phát xít Đức chiếm lấy và treo trong văn phòng của Hans Frank; tranh được tìm lại sau chiến tranh và trả về Ba Lan năm 1946. Hiện tranh ở Bảo tàng Czartoryski tại Kraków và được coi là quốc bảo của Ba Lan."},
  {"code": "C11", "topic": "Được công nhận muộn", "source": W, "keywords": ["có phải leonardo", "xác nhận", "ai vẽ"],
   "trigger_condition": "Hỏi làm sao biết đây là tranh Leonardo",
   "content": "Người ta luôn biết Leonardo từng vẽ chân dung Cecilia Gallerani, nhưng bức này gần như không được giới nghiên cứu biết tới cho tới gần thế kỷ 20. Nó được công nhận rộng rãi là tranh Leonardo nhờ lối sáng tối, chi tiết tinh xảo và vẻ trầm tư đặc trưng."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Cô gái là ai?",
                     "Con vật trong tay cô là con gì?", "Cô đang nhìn gì vậy?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: người phụ nữ trẻ, con vật trắng trong tay, và nền tối phía sau. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Thanh lịch, duyên dáng", "Dáng cổ thon, đầu hơi nghiêng, bàn tay mềm mại: mọi đường nét đều rất duyên.", q("Q1.1_A")),
   ("Sống động, như đang chuyển động", "Cảm giác ấy có cơ sở: cô như vừa quay đầu, con vật cũng như vừa trở mình.", q("Q1.1_B")),
   ("Bí ẩn", "Cô nhìn ra ngoài khung tranh, về phía một điều mà ta không thấy được.", q("Q1.1_C")),
   ("Lạ vì con vật", "Một con vật trắng to được bế như mèo con: chi tiết khiến nhiều người dừng lại.", q("Q1.1_D")),
   ("Dịu dàng, bình yên", "Gương mặt trẻ, ánh sáng mềm, cái vuốt ve nhẹ: một khoảnh khắc rất êm.", q("Q1.1_E")),
   ("Lạnh, vì nền tối", "Nền đen làm cô gái nổi lên như dưới một ngọn đèn trong căn phòng tối.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng không sao, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Vẻ thanh lịch thường nằm ở những chi tiết rất nhỏ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Đường cổ và gương mặt", "Cổ thon dài, gương mặt nghiêng nhẹ: một đường cong liền mạch.", b("BRANCH_2A")),
   ("Bàn tay mảnh mai", "Những ngón tay dài, mềm mại đặt trên lưng con vật.", b("BRANCH_2C")),
   ("Chuỗi hạt và mái tóc", "Chuỗi hạt sẫm vòng quanh cổ và mái tóc ép gọn gàng.", b("BRANCH_2D")),
   ("Cách cô đứng nghiêng", "Thân quay một hướng, mặt quay hướng khác: một dáng đứng rất có chủ ý.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem vẻ thanh lịch ấy được tạo nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Chuyển động trong một bức chân dung là điều hiếm. Bạn thấy chuyển động rõ nhất ở đâu?", [
   ("Cái quay đầu của cô gái", "Mặt cô quay ngược với hướng thân, như vừa nghe ai gọi.", b("BRANCH_2A")),
   ("Con vật đang trở mình", "Con vật cũng xoay đầu cùng hướng với cô, chân giơ lên.", b("BRANCH_2B")),
   ("Bàn tay đang vuốt", "Bàn tay như đang dừng giữa một cái vuốt ve.", b("BRANCH_2C")),
   ("Người và vật cùng xoay theo một nhịp", "Người và vật cùng xoay như một đường xoắn ốc.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo những chuyển động ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bí ẩn thường đến từ điều không được nói ra. Với bạn, nó nằm ở đâu?", [
   ("Ánh mắt nhìn ra ngoài khung", "Cô nhìn về một điều mà người xem không bao giờ thấy được.", b("BRANCH_2A")),
   ("Con vật kỳ lạ", "Con vật vừa quen vừa lạ, như có ý nghĩa nào đó.", b("BRANCH_2B")),
   ("Nụ cười rất nhẹ", "Khóe miệng như có một nụ cười, mà cũng như không.", b("BRANCH_2A")),
   ("Nền tối không có gì", "Không có phòng, không có cửa sổ: ta không biết cô đang ở đâu.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo những manh mối của sự bí ẩn ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Con vật trong tay cô gái đúng là một chi tiết khó quên. Bạn muốn nhìn kỹ điều gì ở nó?", [
   ("Hình dáng con vật", "Thân dài, lông trắng, đầu nhỏ: nó trông giống con gì?", b("BRANCH_2B")),
   ("Cách cô gái bế nó", "Bàn tay đặt lên lưng con vật như đang vỗ về.", b("BRANCH_2C")),
   ("Con vật và cô gái giống nhau", "Cả hai cùng quay đầu một hướng, như soi gương nhau.", b("BRANCH_2A")),
   ("Vì sao lại là con vật này", "Câu hỏi rất hay, mình cùng nhìn kỹ con vật trước nhé.", b("BRANCH_2B")),
 ], fb="Con vật là chìa khóa của nhiều bí mật trong bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác dịu dàng thường đến từ những cử chỉ nhỏ. Bạn thấy nó ở đâu?", [
   ("Gương mặt trẻ trung", "Một gương mặt còn rất trẻ, làn da mịn, ánh mắt sáng.", b("BRANCH_2A")),
   ("Cái vuốt ve con vật", "Một bàn tay đặt nhẹ lên lưng con vật.", b("BRANCH_2C")),
   ("Ánh sáng mềm trên da", "Ánh sáng chiếu nhẹ, chuyển dần sang bóng tối không gắt.", b("BRANCH_2E"), CL),
   ("Màu sắc ấm của áo", "Áo đỏ, xanh, vàng ấm áp trên nền tối.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm nơi sự dịu dàng ấy bắt đầu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Nền đen làm bức tranh có vẻ lạnh và trang nghiêm. Bạn muốn nhìn vào điều gì trước?", [
   ("Cô gái nổi lên trên nền tối", "Mình cùng xem cô gái được tách khỏi nền tối thế nào nhé.", b("BRANCH_2E"), CL),
   ("Gương mặt sáng nhất", "Gương mặt là chỗ sáng nhất trên nền tối, mình nhìn gần nhé.", b("BRANCH_2A")),
   ("Bộ lông trắng của con vật", "Bộ lông trắng là mảng sáng thứ hai trên nền đen.", b("BRANCH_2B")),
   ("Những màu áo", "Những mảng màu áo ấm áp giữa nền lạnh.", b("BRANCH_2D")),
 ], fb="Nền tối có câu chuyện riêng của nó, mình sẽ nhắc tới sau.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Gương mặt cô gái", "Mình cùng nhìn gần gương mặt nhé.", b("BRANCH_2A")),
   ("Con vật trắng", "Mình cùng nhìn con vật trong tay cô nhé.", b("BRANCH_2B")),
   ("Đôi bàn tay", "Mình cùng nhìn bàn tay đang vuốt con vật nhé.", b("BRANCH_2C")),
   ("Áo và trang sức", "Mình cùng nhìn chuỗi hạt, áo và kiểu tóc nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Mình cùng lùi lại nhìn cách mọi thứ được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần gương mặt cô gái nhé. Điều gì ở gương mặt giữ mắt bạn lại đầu tiên?", [
   ("Ánh mắt nhìn ra ngoài khung", "Cô nhìn sang trái, về phía một điều nằm ngoài bức tranh.", q("Q2A.2_A")),
   ("Nụ cười rất nhẹ", "Khóe miệng hơi cong, như sắp cười hoặc vừa cười xong.", q("Q2A.2_B")),
   ("Cái quay đầu", "Đầu quay ngược hướng với thân, như vừa nghe ai gọi.", q("Q2A.2_C")),
   ("Làn da sáng mịn", "Làn da sáng như được chiếu đèn, chuyển dần vào bóng tối.", q("Q2A.2_B")),
 ], fb="Gương mặt là nơi Leonardo giấu nhiều cảm xúc nhất."),
 "Q2A.2_A": Q("Bạn thử nhìn theo ánh mắt cô gái: cô nhìn sang trái, ra ngoài khung tranh. Bạn đoán cô đang nhìn gì?", [
   ("Một người vừa bước vào", "Như có ai đó vừa xuất hiện ở cửa.", None),
   ("Một người đang nói chuyện với cô", "Như cô đang chăm chú lắng nghe ai đó.", None),
   ("Ánh sáng từ cửa sổ", "Ánh sáng chiếu tới từ phía cô nhìn.", None),
   ("Không gì cả, cô đang nghĩ", "Ánh mắt có thể không nhìn gì, chỉ đang chìm trong suy nghĩ.", None),
 ], fb="Điều cô gái nhìn là bí ẩn lớn nhất của bức tranh, và họa sĩ để ta tự đoán.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi cô gái đang nhìn gì", "C4")),
 "Q2A.3_A": Q("Cô không nhìn người xem. Bạn cảm thấy thế nào khi người trong chân dung nhìn đi nơi khác?", [
   ("Như đang lén nhìn cô", "Người xem như vô tình chứng kiến một khoảnh khắc riêng tư.", None),
   ("Như bị phớt lờ", "Một cảm giác lạ: mình đứng đây mà cô không để ý.", None),
   ("Tự nhiên hơn", "Không tạo dáng nhìn thẳng, cô trông thật hơn.", None),
 ], fb="Một ánh mắt nhìn nơi khác biến người xem thành người quan sát thầm lặng.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho gương mặt cô gái một từ, bạn chọn từ nào?", [
   ("Chăm chú", "Như đang dồn hết sự chú ý vào một điều.", None),
   ("Thông minh", "Ánh mắt sáng và tỉnh táo.", None),
   ("Kín đáo", "Gương mặt không để lộ nhiều cảm xúc.", None),
   ("Trẻ trung", "Một gương mặt còn rất trẻ, đầy sức sống.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Nhìn thật lâu vào khóe miệng cô gái, bạn đọc thấy điều gì ở đó?", [
   ("Một nụ cười rất nhẹ", "Một nụ cười kín đáo, như chỉ dành cho người cô đang nhìn.", None),
   ("Không cười, chỉ bình thản", "Một gương mặt điềm tĩnh, không biểu lộ.", None),
   ("Như sắp cười", "Như khoảnh khắc ngay trước khi nụ cười nở ra.", None),
   ("Mình không chắc", "Không chắc là phản ứng rất thường gặp với tranh của Leonardo.", None),
 ], fb="Những nụ cười mơ hồ là dấu ấn quen thuộc trong chân dung của Leonardo.", d=q("Q2A.3_B"),
    **trig("Người dùng so sánh với Mona Lisa", "C3")),
 "Q2A.3_B": Q("Ánh sáng chiếu lên một bên gương mặt, bên kia chìm dần vào bóng. Sự chuyển sáng tối ấy tạo cảm giác gì?", [
   ("Mềm mại", "Không có đường viền gắt, gương mặt như được vẽ bằng khói.", None),
   ("Có chiều sâu", "Sáng tối làm gương mặt nổi khối như tượng.", None),
   ("Bí ẩn", "Một nửa gương mặt trong bóng luôn gợi điều chưa nói hết.", None),
 ], fb="Leonardo nổi tiếng với cách chuyển sáng tối mềm mại trên gương mặt.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử để ý: vai cô quay sang phải, nhưng đầu lại quay sang trái. Dáng ấy gợi cho bạn điều gì?", [
   ("Cô vừa bị gọi", "Như có ai gọi tên, cô quay đầu lại trong tích tắc.", None),
   ("Cô đang chú ý điều gì đó", "Cơ thể ở đây nhưng tâm trí đã hướng sang chỗ khác.", None),
   ("Cô đang tạo dáng", "Một dáng được sắp đặt để trông duyên dáng nhất.", None),
 ], fb="Một cái quay đầu biến bức chân dung tĩnh thành một khoảnh khắc sống.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu cô nhìn thẳng vào người xem như nhiều chân dung khác, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất đi sự sống động", "Một cái nhìn thẳng sẽ làm khoảnh khắc đứng yên lại.", b("BRANCH_3B")),
   ("Gần gũi hơn", "Ánh mắt nhìn thẳng sẽ kéo người xem vào cuộc trò chuyện.", b("BRANCH_3B")),
   ("Mình muốn biết cô đang nhìn ai", "Mình cùng nghĩ về điều ngoài khung tranh nhé.", b("BRANCH_3C")),
 ], fb="Thử đổi hướng nhìn giúp thấy hướng nhìn hiện tại quan trọng thế nào."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn con vật trắng trong tay cô gái nhé. Điều gì ở nó thu hút bạn đầu tiên?", [
   ("Bộ lông trắng", "Bộ lông trắng mịn, sáng nổi bật trên nền tối và áo màu.", q("Q2B.2_A")),
   ("Cái đầu quay cùng hướng", "Đầu con vật quay sang trái, giống hệt hướng quay của cô gái.", q("Q2B.2_B")),
   ("Bàn chân giơ lên", "Một chân trước giơ lên, móng vuốt rõ ràng.", q("Q2B.2_C")),
   ("Kích thước của nó", "Con vật khá to so với cách được bế trên tay.", q("Q2B.2_A")),
 ], fb="Con vật là nhân vật thứ hai của bức chân dung, và cũng bí ẩn không kém."),
 "Q2B.2_A": Q("Theo bạn, con vật này giống con vật nào bạn từng thấy nhất?", [
   ("Một con chồn", "Thân dài, đầu nhỏ, tai tròn: rất giống một loài chồn.", None),
   ("Một con mèo", "Cách được bế trên tay giống như bế mèo.", None),
   ("Không giống con nào cụ thể", "Có lẽ đúng vậy: nó như được ghép từ nhiều con vật.", None),
 ], fb="Con vật trong tranh không nhất thiết phải giống thật, và đó là một manh mối.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi con vật là con gì", "C5")),
 "Q2B.3_A": Q("Con vật to và mạnh hơn một con chồn thật. Bạn nghĩ vì sao họa sĩ vẽ nó như vậy?", [
   ("Để nó nổi bật hơn", "Một con vật to sẽ chiếm vị trí quan trọng trong bố cục.", None),
   ("Vì nó mang một ý nghĩa", "Con vật có thể là biểu tượng hơn là một con vật thật.", None),
   ("Để cân với cô gái", "Người và vật cần có sức nặng tương đương trong tranh.", None),
 ], fb="Khi một chi tiết không giống thật, thường là vì nó đang nói một điều khác.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt cho con vật một tính cách, bạn chọn tính cách nào?", [
   ("Kiêu hãnh", "Đầu ngẩng, mắt sáng, dáng mạnh mẽ.", None),
   ("Ngoan ngoãn", "Nằm yên trong tay cô, để cô vuốt ve.", None),
   ("Cảnh giác", "Chân giơ lên, mắt nhìn chăm chú như sẵn sàng phản ứng.", None),
   ("Hoang dã", "Móng vuốt và thân hình săn chắc gợi bản năng hoang dã.", None),
 ], fb="Gán tính cách cho con vật là cách đọc mối quan hệ giữa nó và cô gái.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Đầu con vật và đầu cô gái quay cùng một hướng. Bạn nghĩ sự giống nhau ấy nói gì?", [
   ("Cả hai cùng nghe một điều", "Như cả người và vật cùng bị một âm thanh thu hút.", None),
   ("Con vật là hình ảnh của cô", "Con vật như một phiên bản khác của chính cô gái.", None),
   ("Chỉ để bố cục đẹp", "Hai đầu quay cùng hướng tạo một nhịp điệu hài hòa.", None),
 ], fb="Hai nhân vật cùng chuyển động là một trong những sáng tạo của bố cục này.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi về sự xoay người", "C4")),
 "Q2B.3_B": Q("Thử che con vật đi, chỉ để lại cô gái. Bức tranh có còn sống động như trước không?", [
   ("Kém sống động hơn", "Con vật góp một nửa chuyển động của bức tranh.", None),
   ("Trống trải hơn", "Phần dưới bức tranh sẽ có một khoảng trống lớn.", None),
   ("Vẫn như cũ", "Với bạn, gương mặt cô gái đã đủ làm bức tranh sống.", None),
 ], fb="Thử bỏ đi một phần là cách thấy phần ấy làm gì cho bức tranh.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết con vật có ý nghĩa gì", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Bạn thử nhìn kỹ bàn chân trước của con vật: móng vuốt rõ ràng, các ngón xòe ra. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Mạnh mẽ", "Móng vuốt cho thấy con vật không hề yếu đuối.", None),
   ("Như đang bám vào áo", "Bàn chân như đang bám vào tay áo cô gái.", None),
   ("Hơi đáng sợ", "Móng vuốt sắc gần bàn tay mềm mại tạo một chút căng thẳng.", None),
 ], fb="Một chi tiết nhỏ như móng vuốt có thể thay đổi cảm giác về cả con vật.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Một con vật có móng vuốt nằm yên dưới bàn tay mềm mại. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Sự thuần hóa", "Một sức mạnh hoang dã được bàn tay dịu dàng chế ngự.", None),
   ("Sự tin tưởng", "Con vật mạnh mẽ mà vẫn tin người bế nó.", None),
   ("Sự đối lập", "Mềm và cứng, dịu dàng và hoang dã cùng có mặt.", None),
 ], fb="Đặt hai điều trái ngược cạnh nhau là cách tạo chiều sâu cho bức tranh.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bàn tay cô gái đặt trên lưng con vật nhé. Điều gì ở bàn tay thu hút bạn đầu tiên?", [
   ("Những ngón tay dài", "Những ngón tay dài, mảnh, hơi cong.", q("Q2C.2_A")),
   ("Khớp tay rõ ràng", "Từng khớp ngón, từng nếp da được vẽ rất kỹ.", q("Q2C.2_B")),
   ("Cử chỉ vuốt ve", "Bàn tay như đang dừng giữa một cái vuốt.", q("Q2C.2_C")),
   ("Bàn tay khá to", "Bàn tay to hơn mong đợi so với gương mặt nhỏ nhắn.", q("Q2C.2_A")),
 ], fb="Bàn tay là một trong những chỗ Leonardo vẽ kỹ nhất bức tranh."),
 "Q2C.2_A": Q("Bạn thử so bàn tay với gương mặt cô gái. Bàn tay có hợp với gương mặt không?", [
   ("Hợp, đều thanh mảnh", "Cả hai đều mảnh mai và duyên dáng.", None),
   ("Bàn tay trông lớn hơn", "Bàn tay có vẻ to và mạnh hơn gương mặt trẻ trung.", None),
   ("Bàn tay trông già hơn", "Những khớp tay rõ ràng làm bàn tay trông trưởng thành hơn.", None),
 ], fb="So sánh các phần cơ thể giúp ta thấy họa sĩ nhấn mạnh điều gì.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Bàn tay nằm ngay giữa bức tranh, gần trung tâm. Bạn nghĩ vì sao họa sĩ đặt nó ở đó?", [
   ("Để nối cô gái với con vật", "Bàn tay là cầu nối giữa người và vật.", None),
   ("Để khoe tài vẽ tay", "Một bàn tay khó vẽ được đặt ở chỗ dễ thấy nhất.", None),
   ("Để dẫn mắt người xem", "Từ gương mặt, mắt ta đi xuống bàn tay rồi tới con vật.", None),
 ], fb="Vị trí của một chi tiết trong khung tranh luôn có lý do.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Bạn thử phóng to bàn tay: móng tay, nếp nhăn quanh khớp, cả đường gân khi ngón tay cong. Bạn thấy độ chi tiết ấy thế nào?", [
   ("Như thật", "Chi tiết đến mức như có thể thấy bàn tay đang cử động.", None),
   ("Như bản vẽ giải phẫu", "Họa sĩ hẳn đã quan sát bàn tay người rất kỹ.", None),
   ("Mình không để ý trước đó", "Bàn tay thường bị bỏ qua vì mắt bị gương mặt thu hút.", None),
 ], fb="Độ chi tiết của bàn tay cho thấy hiểu biết sâu sắc của họa sĩ về cơ thể người.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về bàn tay được vẽ kỹ", "C7")),
 "Q2C.3_B": Q("Một bàn tay vẽ kỹ như vậy nói gì về cách họa sĩ nhìn con người, theo bạn?", [
   ("Ông nhìn rất kỹ mọi thứ", "Không chi tiết nào là không đáng quan sát.", None),
   ("Ông hiểu cơ thể từ bên trong", "Đường gân chuyển động cho thấy ông hiểu cách bàn tay hoạt động.", None),
   ("Ông muốn nhân vật sống động", "Bàn tay thật làm cả nhân vật trở nên thật.", None),
 ], fb="Cách họa sĩ vẽ một chi tiết nói lên cách họ nhìn cả thế giới.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Bàn tay đặt trên lưng con vật như đang vuốt ve. Bạn nghĩ cử chỉ ấy nói gì về cô gái?", [
   ("Cô dịu dàng", "Một cái vuốt nhẹ cho thấy sự trìu mến.", None),
   ("Cô đang giữ con vật yên", "Bàn tay vừa vuốt vừa giữ con vật khỏi vùng ra.", None),
   ("Cô làm theo thói quen", "Tay vuốt mà tâm trí đang hướng chỗ khác.", None),
 ], fb="Một cử chỉ tay có thể nói nhiều về tính cách nhân vật.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Tay cô đang vuốt con vật, mắt cô lại nhìn sang nơi khác. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Cô đang phân tâm", "Một nửa ở đây với con vật, một nửa ở nơi khác.", None),
   ("Cô rất bình thản", "Vuốt ve theo thói quen, không cần nhìn.", None),
   ("Có điều gì quan trọng hơn ngoài kia", "Thứ cô đang nhìn hẳn rất đáng chú ý.", None),
 ], fb="Sự lệch giữa tay và mắt là một trong những điều làm bức tranh sống động.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn trang phục và trang sức của cô gái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chuỗi hạt sẫm màu", "Chuỗi hạt sẫm màu vòng hai lần quanh cổ, một vòng rủ xuống ngực.", q("Q2D.2_A")),
   ("Kiểu tóc ép gọn", "Tóc ép sát đầu, có dải băng mảnh trên trán và tấm voan mỏng.", q("Q2D.2_B")),
   ("Chiếc áo nhiều màu", "Áo có tay đỏ, viền vàng, tấm choàng xanh vắt qua vai.", q("Q2D.2_C")),
   ("Dải băng trên trán", "Một dải băng đen rất mảnh chạy ngang trán.", q("Q2D.2_B")),
 ], fb="Trang phục cho biết nhiều về địa vị và thời đại của người trong tranh."),
 "Q2D.2_A": Q("Chuỗi hạt sẫm màu nổi trên làn da sáng. Bạn thấy nó làm gì cho bức chân dung?", [
   ("Làm cổ trông thanh hơn", "Đường cong của chuỗi hạt tôn lên dáng cổ thon.", None),
   ("Tạo điểm nhấn", "Mảng tối nhỏ giữa vùng sáng thu hút ánh nhìn.", None),
   ("Cho thấy sự giàu có", "Trang sức là dấu hiệu của một người có địa vị.", None),
 ], fb="Một món trang sức nhỏ có thể dẫn dắt ánh nhìn của người xem.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Chuỗi hạt vòng thứ hai rủ xuống, dẫn mắt từ cổ xuống tới con vật. Bạn có thấy đường dẫn ấy không?", [
   ("Có, rất rõ", "Mắt người xem được đưa xuống dần như theo một sợi dây.", None),
   ("Mình chưa thấy", "Thử dò theo vòng hạt dài từ cổ xuống ngực nhé.", None),
   ("Mình thấy nó chỉ là trang sức", "Với bạn, đó là trang sức, không phải đường dẫn.", None),
 ], fb="Các đường cong trong tranh thường âm thầm dẫn mắt người xem đi.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Bạn thử nhìn kiểu tóc: tóc ép sát đầu, ôm quanh cằm, có tấm voan mỏng và dải băng. Kiểu tóc ấy gợi cho bạn điều gì?", [
   ("Gọn gàng, nghiêm chỉnh", "Không một sợi tóc rối, một vẻ rất chỉn chu.", None),
   ("Thời trang của thời ấy", "Một kiểu tóc rất khác với ngày nay, gợi một thời đại xa.", None),
   ("Làm gương mặt nổi bật", "Tóc ép sát khiến gương mặt hiện ra trọn vẹn.", None),
 ], fb="Kiểu tóc là một dấu hiệu thời trang và địa vị của người thời Phục Hưng.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về kiểu tóc", "C9")),
 "Q2D.3_B": Q("Tấm voan mỏng gần như trong suốt trên tóc. Bạn thấy họa sĩ vẽ được độ mỏng ấy thế nào?", [
   ("Rất tinh tế", "Một lớp mỏng mà vẫn thấy rõ mép viền.", None),
   ("Mình không nhìn thấy", "Tấm voan rất mỏng, thử phóng to phần trán nhé.", None),
   ("Như không có gì", "Tấm voan gần như vô hình, chỉ lộ ra ở đường viền.", None),
 ], fb="Vẽ được thứ gần như vô hình là một thử thách của tài năng.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Chiếc áo có tay đỏ, viền vàng thêu, và một tấm choàng xanh vắt qua một bên vai. Bạn thấy trang phục ấy thế nào?", [
   ("Sang trọng", "Màu sắc và đường thêu cho thấy người mặc rất giàu có.", None),
   ("Hài hòa", "Đỏ, xanh, vàng hòa với nhau trên nền tối.", None),
   ("Đơn giản hơn mình nghĩ", "Không quá lộng lẫy, như được tiết chế có chủ ý.", None),
 ], fb="Trang phục được vẽ vừa đủ sang, không lấn át gương mặt và con vật.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi về trang phục", "C9")),
 "Q2D.3_C": Q("Nếu cô gái mặc thêm nhiều trang sức và áo lộng lẫy hơn, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Rối mắt hơn", "Quá nhiều chi tiết sẽ làm mắt người xem không biết nhìn vào đâu.", None),
   ("Mất đi vẻ thanh lịch", "Sự tiết chế chính là điều làm cô thanh lịch.", None),
   ("Sang trọng hơn", "Một bức chân dung lộng lẫy hơn sẽ khoe địa vị rõ hơn.", None),
 ], fb="Tiết chế chi tiết là một lựa chọn để giữ ánh nhìn vào điều quan trọng nhất.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn hình khối của người và vật cùng nhau nhé. Bạn thấy chúng tạo thành hình gì?", [
   ("Một hình tam giác", "Từ đầu cô gái xuống hai vai và con vật, một hình tam giác vững chãi.", None),
   ("Một vòng xoắn", "Thân xoay một hướng, đầu xoay hướng khác: như một vòng xoắn ốc.", None),
   ("Một đường chéo", "Từ đầu cô gái xuống con vật là một đường chéo mạnh.", None),
   ("Mình không thấy hình gì rõ", "Thử nheo mắt lại, chỉ nhìn các khối sáng nhé.", None),
 ], fb="Những hình khối ẩn trong dáng người quyết định cảm giác của cả bức tranh.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục", "C4")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Trắng ngà của da và lông", "Hai mảng sáng nhất là gương mặt và con vật.", None),
   ("Đỏ của tay áo", "Mảng đỏ ấm áp ở giữa tranh.", None),
   ("Xanh của tấm choàng", "Mảng xanh lạnh cân lại với màu đỏ.", None),
   ("Đen của nền", "Nền đen bao quanh làm mọi màu khác sáng lên.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt cô gái", "Gương mặt là chỗ sáng nhất, như dưới một ngọn đèn.", q("Q2E.3_A")),
   ("Bộ lông con vật", "Bộ lông trắng phản chiếu ánh sáng rất mạnh.", q("Q2E.3_A")),
   ("Bàn tay", "Bàn tay sáng nổi trên nền áo và con vật.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, mình thử nhìn nền tranh nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu từ phía cô gái đang nhìn tới. Bạn thấy điều đó có ý nghĩa gì?", [
   ("Cô đang nhìn về phía ánh sáng", "Ánh nhìn và nguồn sáng cùng một hướng, như cô bị thu hút về đó.", None),
   ("Ánh sáng làm cô nổi bật", "Đơn giản là để gương mặt sáng rõ nhất.", None),
   ("Mình chưa để ý hướng sáng", "Thử so hai bên má: bên nào sáng hơn?", None),
 ], fb="Hướng ánh sáng và hướng ánh nhìn trùng nhau là một chi tiết tinh tế.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Bàn tay được chiếu sáng gần như ngang gương mặt. Bạn nghĩ vì sao họa sĩ làm vậy?", [
   ("Để bàn tay quan trọng ngang gương mặt", "Bàn tay cũng là một phần câu chuyện, không chỉ để giữ con vật.", None),
   ("Để nối gương mặt với con vật", "Ánh sáng dẫn mắt từ mặt xuống tay rồi tới con vật.", None),
   ("Chỉ là ánh sáng tự nhiên", "Với bạn, đó là cách ánh sáng chiếu tự nhiên.", None),
 ], fb="Ánh sáng là cách họa sĩ nói điều gì quan trọng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nền tranh hoàn toàn đen, không có phòng, không có cửa sổ. Bạn thấy nền ấy làm gì cho bức tranh?", [
   ("Làm cô gái nổi bật hẳn", "Không gì cạnh tranh, mọi ánh nhìn đều dồn vào cô.", None),
   ("Làm bức tranh lạnh lẽo", "Nền tối tạo không khí nghiêm trang, có phần lạnh.", None),
   ("Làm mình tò mò cô đang ở đâu", "Không có bối cảnh, người xem phải tự tưởng tượng.", None),
 ], fb="Nền tranh cũng có câu chuyện riêng của nó.", d=q("Q2E.4"),
    **trig("Người dùng hỏi vì sao nền đen", "C8")),
 "Q2E.4": Q("Hãy tưởng tượng nền tranh có màu xám xanh nhạt thay vì đen. Bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Nhẹ nhàng, tươi sáng hơn", "Một nền nhạt sẽ làm không khí bớt nghiêm trang.", None),
   ("Cô gái bớt nổi bật", "Nền sáng sẽ làm đường viền người kém rõ.", None),
   ("Như có không khí xung quanh", "Một nền màu sẽ tạo cảm giác không gian, không còn như trong bóng tối.", None),
 ], fb="Thử đổi màu nền là cách thấy màu nền ảnh hưởng tới cảm giác thế nào.", d=b("BRANCH_3C")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Cô gái và con vật cùng quay đầu một hướng. Bạn thấy họ giống nhau ở điểm nào khác nữa?",
   "Nếu con vật quay đầu ngược hướng với cô gái, bạn nghĩ cảm giác của bức tranh sẽ thay đổi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Mắt cô nhìn đi nơi khác, tay cô vẫn vuốt con vật. Bạn thấy tâm trí cô đang ở đâu?",
   "Nếu cô cúi xuống nhìn con vật trong tay, bạn nghĩ bức tranh có còn bí ẩn không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2C"], "questions": [
   "Bàn tay mềm mại đặt trên con vật có móng vuốt. Bạn thấy mối quan hệ giữa họ là gì?",
   "Nếu con vật nằm trên bàn thay vì trong tay cô, bạn nghĩ câu chuyện sẽ khác đi thế nào?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Kiểu tóc ép gọn làm gương mặt hiện ra trọn vẹn. Bạn thấy trang phục và gương mặt hỗ trợ nhau thế nào?",
   "Nếu cô gái để tóc xõa tự nhiên, bạn nghĩ cô sẽ trông trẻ hơn hay mất đi vẻ trang nghiêm?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Bộ lông trắng và gương mặt là hai mảng sáng nhất trên nền đen. Bạn thấy hai mảng ấy nối với nhau thế nào?",
   "Nếu con vật có lông màu nâu sẫm, bạn nghĩ nó có còn nổi bật như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Cô nhìn về phía ánh sáng chiếu tới. Bạn thấy ánh sáng và ánh nhìn cùng kể điều gì?",
   "Nếu ánh sáng chiếu từ phía sau lưng cô, bạn nghĩ gương mặt sẽ còn rõ cảm xúc không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cô gái đang cảm thấy gì trong khoảnh khắc này?", [
   ("Chăm chú lắng nghe", "Cái quay đầu và ánh mắt hướng ra ngoài như đang lắng nghe ai đó.", q("Q3A.2_A")),
   ("Vui vẻ kín đáo", "Nụ cười rất nhẹ có thể là một niềm vui không nói ra.", q("Q3A.2_B")),
   ("Bình thản", "Gương mặt điềm tĩnh, không một nét căng thẳng.", q("Q3A.2_C")),
   ("Mong đợi", "Như đang chờ một điều sắp đến từ phía cô nhìn.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Gương mặt này không dễ gói vào một cảm xúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Nếu cô đang lắng nghe, bạn nghĩ cô đang nghe điều gì?", [
   ("Một lời gọi", "Như ai đó vừa gọi tên cô từ phía bên kia căn phòng.", None),
   ("Một câu chuyện thú vị", "Như ai đó đang kể điều khiến cô chú ý.", None),
   ("Âm nhạc", "Như có tiếng nhạc vọng tới từ đâu đó.", None),
 ], fb="Tưởng tượng điều cô gái nghe là cách bước vào khoảnh khắc của bức tranh.", d=q("Q3A.4"),
    **trig("Người dùng hỏi cô đang nghe gì", "C4")),
 "Q3A.2_B": Q("Niềm vui kín đáo hiện rõ nhất ở đâu, theo bạn?", [
   ("Khóe miệng", "Một nụ cười nhẹ như chỉ mình cô biết.", None),
   ("Đôi mắt sáng", "Ánh mắt có chút lấp lánh vui tươi.", None),
   ("Cái vuốt ve con vật", "Một cử chỉ thư thái của người đang vui.", None),
 ], fb="Niềm vui kín đáo là một trong những cảm xúc khó vẽ nhất.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự bình thản của cô đến từ đâu, theo bạn?", [
   ("Từ sự tự tin", "Một người tự tin về vị trí của mình.", None),
   ("Từ thói quen tạo dáng", "Ngồi cho họa sĩ vẽ đòi hỏi sự kiên nhẫn và điềm tĩnh.", None),
   ("Từ tuổi trẻ vô tư", "Một người trẻ chưa nhiều lo nghĩ.", None),
 ], fb="Sự bình thản cũng có nhiều nguồn gốc khác nhau.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bình thản ấy rõ hơn. Đó là chi tiết nào?", [
   ("Gương mặt không căng", "Không một nếp nhăn lo âu trên gương mặt trẻ.", q("Q3A.4")),
   ("Bàn tay thư thả", "Bàn tay đặt nhẹ nhàng, không gồng.", q("Q3A.4")),
   ("Nền tối tĩnh lặng", "Nền tối không có gì làm khung cảnh yên tĩnh, mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Nếu cô đang mong đợi, bạn nghĩ cô mong đợi ai hay điều gì?", [
   ("Một người quan trọng với cô", "Ánh mắt có thể đang chờ một người đặc biệt.", None),
   ("Một tin tức", "Như đang chờ đợi một điều sẽ thay đổi cuộc sống.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, họa sĩ để điều ấy ngoài khung tranh.", None),
 ], fb="Sự mong đợi làm bức chân dung tĩnh trở thành một khoảnh khắc có trước có sau.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Một gương mặt có thể mang nhiều cảm xúc cùng lúc. Bạn nghĩ đó là những cảm xúc nào?", [
   ("Tò mò và điềm tĩnh", "Ánh mắt tò mò trên một gương mặt điềm tĩnh.", None),
   ("Vui và e dè", "Một nụ cười nhẹ nhưng vẫn giữ khoảng cách.", None),
   ("Dịu dàng và tự tin", "Bàn tay dịu dàng, dáng đứng tự tin.", None),
 ], fb="Nhận ra nhiều lớp cảm xúc là một cách nhìn gương mặt rất tinh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại gương mặt", "Mình cùng quay lại gương mặt cô gái nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Giữ nhiều khả năng cũng là một cách hiểu bức tranh.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Mình cùng nhìn bức tranh từ một hướng khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người không nhìn mình", "Mình cùng nghĩ về vị trí của người xem nhé.", b("BRANCH_3B")),
   ("Điều ngoài khung tranh", "Mình cùng nghĩ về điều cô đang nhìn nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại một gương mặt, cũng có thể giữ lại một khoảnh khắc. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Khoảnh khắc quay đầu", "Một tích tắc được giữ lại mãi mãi.", None),
   ("Tuổi trẻ của một người", "Một gương mặt trẻ được giữ nguyên qua hơn năm thế kỷ.", None),
   ("Một mối quan hệ", "Giữa cô và người cô đang nhìn, hay giữa cô và con vật.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn cô gái này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Cái quay đầu đủ rõ để nhiều người cùng cảm nhận.", None),
   ("Có lẽ khác", "Một gương mặt kín đáo sẽ được mỗi người đọc một kiểu.", None),
   ("Tùy họ đoán cô nhìn gì", "Điều ngoài khung tranh sẽ quyết định cảm xúc mỗi người đọc thấy.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Cách hiểu của bạn đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Mình cùng thử một góc nhìn khác nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Cô gái nhìn đi nơi khác, không nhìn người xem. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một người quan sát thầm lặng", "Như đứng ở góc phòng, lặng lẽ nhìn cô.", q("Q3B.2_A")),
   ("Một người bị phớt lờ", "Như mình có mặt mà cô không hề để ý.", q("Q3B.2_B")),
   ("Một người tò mò", "Như muốn quay đầu theo cô để xem cô đang nhìn gì.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Là người quan sát thầm lặng, bạn thấy mình được phép nhìn những gì mà người cô đang nhìn không thấy?", [
   ("Bàn tay đang vuốt", "Chỉ người đứng phía này mới thấy rõ cử chỉ ấy.", None),
   ("Gương mặt nghiêng", "Mình thấy cô từ một góc mà người kia không thấy.", None),
   ("Mọi chi tiết", "Người quan sát thầm lặng có thể nhìn tất cả, lâu bao nhiêu cũng được.", None),
 ], fb="Người quan sát thầm lặng có một đặc quyền: nhìn mà không bị nhìn lại.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Cảm giác bị phớt lờ ấy dễ chịu hay khó chịu với bạn?", [
   ("Dễ chịu", "Không bị nhìn lại, mình được tự do quan sát.", None),
   ("Hơi khó chịu", "Mình muốn được cô nhìn tới.", None),
   ("Lạ", "Một cảm giác mới so với những chân dung nhìn thẳng.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn quay đầu theo hướng cô nhìn, bạn mong sẽ thấy gì?", [
   ("Một người đang nói chuyện", "Một người đang trò chuyện với cô.", None),
   ("Một ô cửa sáng", "Một nguồn sáng ấm từ cửa sổ.", None),
   ("Một điều bất ngờ", "Một điều gì đó khiến cô phải quay đầu ngay.", None),
 ], fb="Tò mò về điều ngoài khung tranh là phản ứng mà bức tranh này muốn tạo ra.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng cô gái có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Ai đó vừa gọi tôi", "Một câu hợp với cái quay đầu đột ngột.", None),
   ("Xem kìa", "Một câu mời người xem cùng nhìn theo hướng cô.", None),
   ("Mình không đoán được", "Một gương mặt kín đáo như vậy đúng là khó đoán lời.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng cô gái quay hẳn lại nhìn thẳng vào bạn. Khoảnh khắc ấy sẽ thay đổi thế nào?", [
   ("Mình thành người cô đang chờ", "Người xem sẽ trở thành điều cô quan tâm.", None),
   ("Mất đi sự tự nhiên", "Một ánh nhìn tạo dáng sẽ thay thế một khoảnh khắc thật.", None),
   ("Gần gũi hơn", "Ánh mắt nhìn thẳng sẽ tạo một mối liên hệ trực tiếp.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Cô gái đang nhìn và lắng nghe một điều nằm ngoài khung tranh. Bạn nghĩ điều không được vẽ ra ấy quan trọng thế nào?", [
   ("Rất quan trọng, nó là lý do của mọi thứ", "Cái quay đầu, ánh mắt, nụ cười đều vì điều ấy.", q("Q3C.2_A")),
   ("Nó tạo ra bí ẩn", "Không vẽ ra, nên người xem phải tự tưởng tượng mãi.", q("Q3C.2_B")),
   ("Nó nối bức tranh với thế giới thật", "Bức tranh như mở rộng ra ngoài khung, vào căn phòng của người xem.", q("Q3C.2_C")),
 ], fb="Điều không được vẽ đôi khi quan trọng như điều được vẽ."),
 "Q3C.2_A": Q("Nhớ lại một lần bạn quay đầu vì nghe ai gọi, cảm giác lúc ấy có giống cô gái trong tranh không?", [
   ("Có, rất giống", "Một khoảnh khắc ngắn mà trọn vẹn sự chú ý.", None),
   ("Có, nhưng mình không bình thản như vậy", "Ngoài đời, ta thường giật mình hơn.", None),
   ("Mình chưa nghĩ tới", "Có lẽ giờ nghĩ lại, bạn sẽ thấy bức tranh gần mình hơn.", None),
 ], fb="Liên hệ bản thân làm một bức chân dung hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu họa sĩ vẽ luôn người cô đang nhìn vào tranh, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất đi bí ẩn", "Biết rồi thì không còn gì để tưởng tượng.", None),
   ("Thành một câu chuyện rõ ràng", "Bức tranh sẽ kể về hai người thay vì một.", None),
   ("Cô gái sẽ bớt nổi bật", "Một nhân vật mới sẽ chia sẻ sự chú ý.", None),
 ], fb="Giữ một điều ngoài khung tranh là cách giữ sự bí ẩn cho bức tranh.", d=q("Q3C.3"),
    **trig("Người dùng hỏi cô đang nhìn ai", "C1")),
 "Q3C.2_C": Q("Nếu điều cô nhìn nằm trong căn phòng của người xem, bạn thấy mình và bức tranh liên hệ với nhau thế nào?", [
   ("Mình như ở cùng một không gian", "Bức tranh như một ô cửa mở vào căn phòng của mình.", None),
   ("Mình như đứng cạnh người cô đang nhìn", "Người xem như đứng gần điều quan trọng với cô.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ nó lại nhé.", None),
 ], fb="Một ánh nhìn ra ngoài khung là cách bức tranh mở rộng vào thế giới thật.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về điều nằm ngoài khung tranh. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sống động hơn", "Khi có điều ngoài khung, bức tranh như có trước có sau.", b("BRANCH_3E")),
   ("Mình tò mò hơn", "Sự tò mò là dấu hiệu bức tranh đã chạm tới bạn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại con vật", "Mình cùng quay lại con vật trắng nhé.", b("BRANCH_2B")),
 ], fb="Nghĩ về điều không được vẽ thường làm bức tranh trọn vẹn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Cô gái là ai?", "", q("Q3D.2_A"), {"context": ["C1", "C3"]}),
   ("Con vật là con gì, có ý nghĩa gì?", "", q("Q3D.2_B"), {"context": ["C5", "C6"]}),
   ("Vì sao cô quay đầu như vậy?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Bức tranh được vẽ trên gì?", "", q("Q3D.2_D"), {"context": ["C2", "C7"]}),
   ("Vì sao nền tranh màu đen?", "", q("Q3D.2_E"), {"context": ["C8", "C11"]}),
   ("Trang phục của cô nói gì?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Bức tranh đã đi qua những đâu?", "", q("Q3D.2_G"), {"context": ["C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều bạn tò mò nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết cô là người được Công tước Milan yêu, bạn nghĩ cô đang nhìn ai trong khoảnh khắc ấy?", [
   ("Chính người ấy", "Một cách đọc lãng mạn mà nhiều người cũng nghĩ tới.", S4),
   ("Một người khác", "Cô cũng có thể đang nhìn bất kỳ ai, ta không biết chắc.", S4),
   ("Mình muốn nhìn lại gương mặt", "Mình cùng quay lại gương mặt cô gái nhé.", b("BRANCH_2A")),
 ], fb="Biết người trong tranh giúp đoán ánh nhìn, nhưng điều ấy vẫn còn bỏ ngỏ."),
 "Q3D.2_B": Q("Con vật vừa là biểu tượng trong sạch, vừa là huy hiệu của Công tước, vừa chơi chữ với tên cô. Bạn thấy cách dùng biểu tượng ấy thế nào?", [
   ("Rất thông minh", "Một con vật mang nhiều tầng nghĩa cùng lúc.", S4),
   ("Hơi phức tạp", "Người xem ngày nay khó đoán ra nếu không ai giải thích.", S4),
   ("Mình muốn nhìn lại con vật", "Mình cùng quay lại con vật trắng nhé.", b("BRANCH_2B")),
 ], fb="Biểu tượng nhiều lớp là một trò chơi trí tuệ người thời Phục Hưng rất yêu thích."),
 "Q3D.2_C": Q("Có người tin cô đang lắng nghe một người không thấy trong tranh. Bạn thấy cách hiểu ấy hợp với những gì bạn đã nhìn không?", [
   ("Rất hợp", "Cái quay đầu và ánh mắt tập trung đúng là dáng của người đang nghe.", S4),
   ("Chưa chắc", "Có thể cô đang nhìn hơn là đang nghe.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Đối chiếu một cách hiểu với điều mình thấy là cách đọc tranh tỉnh táo."),
 "Q3D.2_D": Q("Một bức tranh nhỏ trên tấm gỗ mỏng, còn in dấu vân tay họa sĩ. Bạn thấy chi tiết vân tay ấy thế nào?", [
   ("Rất xúc động", "Như họa sĩ vẫn còn để lại dấu vết của mình trên tranh.", S4),
   ("Thú vị về kỹ thuật", "Họa sĩ dùng cả ngón tay để làm mềm màu vẽ.", S4),
   ("Mình có câu hỏi khác", "Mình cùng xem thêm nhé.", q("Q3D.1")),
 ], fb="Những dấu vết nhỏ của người vẽ làm bức tranh trở nên con người hơn."),
 "Q3D.2_E": Q("Nền đen ngày nay không phải màu gốc. Bạn có muốn tưởng tượng lại bức tranh với nền xám xanh không?", [
   ("Có", "Mình cùng lùi lại nhìn ánh sáng và nền tranh nhé.", b("BRANCH_2E")),
   ("Mình thích nền đen hơn", "Nền đen đã trở thành một phần quen thuộc của bức tranh.", S4),
   ("Mình muốn sang phần nhìn lại", "Mình cùng nhìn lại cả hành trình nhé.", S4),
 ], fb="Một bức tranh hôm nay là kết quả của cả người vẽ lẫn những người đến sau."),
 "Q3D.2_F": Q("Trang phục được vẽ đơn giản hơn thực tế để không rối mắt. Bạn thấy lựa chọn ấy thế nào?", [
   ("Khôn ngoan", "Giữ ánh nhìn vào gương mặt và con vật.", S4),
   ("Đáng tiếc", "Mình muốn thấy trang phục đúng như thời ấy.", S4),
   ("Mình muốn nhìn lại trang phục", "Mình cùng quay lại áo và trang sức nhé.", b("BRANCH_2D")),
 ], fb="Họa sĩ đôi khi sửa thực tế để bức tranh nói rõ hơn."),
 "Q3D.2_G": Q("Bức tranh từng bị chiếm đoạt trong chiến tranh rồi được trả về. Biết câu chuyện ấy, bạn nhìn bức tranh có khác không?", [
   ("Quý giá hơn", "Một bức tranh đã đi qua bao biến cố càng đáng trân trọng.", S4),
   ("Mình hiểu vì sao nó là quốc bảo", "Bức tranh mang theo cả ký ức của một đất nước.", S4),
   ("Không khác nhiều", "Với bạn, bức tranh vẫn là bức tranh.", S4),
 ], fb="Hành trình của một bức tranh cũng là một phần câu chuyện của nó."),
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
   ("Qua mắt con vật", "Nhìn từ đó, cô gái là người che chở, còn thế giới ngoài kia thật lạ.", None),
   ("Qua mắt người cô đang nhìn", "Nhìn từ đó, mình là người khiến cô quay đầu.", None),
   ("Qua mắt họa sĩ", "Nhìn từ đó, đây là một khoảnh khắc mình muốn giữ lại.", None),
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
  "Gương mặt quay đi là nơi giữ chân người xem lâu nhất, và với bạn cũng vậy.",
  "Con vật trắng mang nhiều tầng nghĩa nhất, bạn có con mắt của người đi tìm.",
  "Bàn tay được vẽ kỹ từng khớp, một chi tiết nhiều người lướt qua.",
  "Trang phục và trang sức kể về cả một thời đại, và bạn đã để ý.",
  "Bạn nhớ cách người và vật được xếp thành một vòng xoắn, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
