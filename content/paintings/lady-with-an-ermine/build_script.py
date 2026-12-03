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
   ("Sống động, như đang chuyển động", "Bạn cảm được sự sống động: cô như vừa quay đầu, và con vật trong tay cũng như vừa trở mình theo.", q("Q1.1_B")),
   ("Bí ẩn", "Bạn cảm thấy bí ẩn: cô nhìn ra ngoài khung tranh, về phía một điều mà người xem không thấy được.", q("Q1.1_C")),
   ("Lạ vì con vật", "Một con vật trắng to được bế như mèo con: chi tiết khiến nhiều người dừng lại.", q("Q1.1_D")),
   ("Dịu dàng, bình yên", "Bạn cảm được sự dịu dàng: gương mặt trẻ, ánh sáng mềm và một bàn tay vuốt nhẹ lên bộ lông trắng.", q("Q1.1_E")),
   ("Lạnh, vì nền tối", "Bạn để ý nền đen: nó làm cô gái nổi lên như đứng dưới một ngọn đèn trong căn phòng tối.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Vẻ thanh lịch thường nằm ở những chi tiết rất nhỏ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Đường cổ và gương mặt", "Bạn thấy vẻ thanh lịch ở đường cổ thon dài và gương mặt nghiêng nhẹ, nối với nhau thành một đường cong liền.", b("BRANCH_2A")),
   ("Bàn tay mảnh mai", "Bạn để ý những ngón tay dài, mảnh, hơi cong, đặt nhẹ trên lưng con vật.", b("BRANCH_2C")),
   ("Chuỗi hạt và mái tóc", "Bạn để ý chuỗi hạt sẫm vòng quanh cổ và mái tóc ép gọn, những nét nhỏ làm nên vẻ chỉn chu.", b("BRANCH_2D")),
   ("Cách cô đứng nghiêng", "Bạn thấy thân cô hướng một phía còn gương mặt quay phía kia, một dáng đứng rất có chủ ý.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem vẻ thanh lịch ấy được tạo nên thế nào nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Chuyển động trong một bức chân dung là điều hiếm. Bạn thấy chuyển động rõ nhất ở đâu?", [
   ("Cái quay đầu của cô gái", "Bạn thấy chuyển động ở cái quay đầu: mặt cô quay ngược với hướng thân, như vừa nghe ai gọi.", b("BRANCH_2A")),
   ("Con vật đang trở mình", "Bạn để ý con vật cũng xoay đầu cùng hướng với cô, một chân trước giơ lên.", b("BRANCH_2B")),
   ("Bàn tay đang vuốt", "Bạn thấy bàn tay như đang dừng giữa một cái vuốt ve, chưa xong mà cũng chưa rời ra.", b("BRANCH_2C")),
   ("Người và vật cùng xoay theo một nhịp", "Bạn thấy người và vật cùng xoay theo một nhịp, như một đường xoắn ốc đi từ dưới lên.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo những chuyển động ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bí ẩn thường đến từ điều không được nói ra. Với bạn, nó nằm ở đâu?", [
   ("Ánh mắt nhìn ra ngoài khung", "Bạn thấy bí ẩn ở ánh mắt nhìn ra ngoài khung, về một điều người xem không bao giờ thấy được.", b("BRANCH_2A")),
   ("Con vật kỳ lạ", "Bạn thấy con vật vừa quen vừa lạ, như mang một ý nghĩa nào đó chưa được nói ra.", b("BRANCH_2B")),
   ("Nụ cười rất nhẹ", "Bạn để ý khóe miệng như có một nụ cười mà cũng như không, rất khó nói chắc.", b("BRANCH_2A")),
   ("Nền tối không có gì", "Bạn thấy nền tối không có gì: không phòng, không cửa sổ, ta không biết cô đang ở đâu.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng lần theo những manh mối của sự bí ẩn ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Con vật trong tay cô gái đúng là một chi tiết khó quên. Bạn muốn nhìn kỹ điều gì ở nó?", [
   ("Hình dáng con vật", "Bạn muốn nhìn hình dáng con vật: thân dài, lông trắng, đầu nhỏ, mình cùng xem nó giống con gì nhé.", b("BRANCH_2B")),
   ("Cách cô gái bế nó", "Bạn muốn xem cách cô bế nó, bàn tay đặt lên lưng con vật như đang vỗ về.", b("BRANCH_2C")),
   ("Con vật và cô gái giống nhau", "Bạn để ý cô và con vật cùng quay đầu về một hướng, như soi gương nhau.", b("BRANCH_2A")),
   ("Vì sao lại là con vật này", "Bạn tò mò vì sao lại là con vật này, một câu hỏi đáng giữ lại; mình cùng nhìn kỹ nó trước nhé.", b("BRANCH_2B")),
 ], fb="Con vật là chìa khóa của nhiều bí mật trong bức tranh.", condition="Q1 == D"),
 "Q1.1_E": Q("Cảm giác dịu dàng thường đến từ những cử chỉ nhỏ. Bạn thấy nó ở đâu?", [
   ("Gương mặt trẻ trung", "Bạn thấy sự dịu dàng trên gương mặt còn rất trẻ, làn da mịn, ánh mắt sáng.", b("BRANCH_2A")),
   ("Cái vuốt ve con vật", "Bạn thấy sự dịu dàng trong cái vuốt ve, một bàn tay đặt nhẹ lên lưng con vật.", b("BRANCH_2C")),
   ("Ánh sáng mềm trên da", "Bạn để ý ánh sáng chiếu nhẹ trên da, chuyển dần sang bóng tối mà không có đường gắt nào.", b("BRANCH_2E"), CL),
   ("Màu sắc ấm của áo", "Bạn thấy những màu áo đỏ, xanh, vàng ấm áp, nổi lên dịu dàng trên nền tối.", b("BRANCH_2D")),
 ], fb="Mình cùng tìm nơi sự dịu dàng ấy bắt đầu nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Nền đen làm bức tranh có vẻ lạnh và trang nghiêm. Bạn muốn nhìn vào điều gì trước?", [
   ("Cô gái nổi lên trên nền tối", "Bạn muốn xem cô gái được tách khỏi nền tối thế nào, mình cùng nhìn ánh sáng nhé.", b("BRANCH_2E"), CL),
   ("Gương mặt sáng nhất", "Bạn chọn gương mặt, chỗ sáng nhất trên nền tối, mình cùng nhìn gần nhé.", b("BRANCH_2A")),
   ("Bộ lông trắng của con vật", "Bạn chọn bộ lông trắng, mảng sáng thứ hai trên nền đen, mình cùng nhìn con vật nhé.", b("BRANCH_2B")),
   ("Những màu áo", "Bạn chọn những màu áo ấm áp giữa nền lạnh, mình cùng nhìn trang phục nhé.", b("BRANCH_2D")),
 ], fb="Nền tối có câu chuyện riêng của nó, mình sẽ nhắc tới sau.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Gương mặt cô gái", "Bạn chọn gương mặt cô gái: mình cùng nhìn gần ánh mắt quay đi, khóe môi và chuỗi hạt quanh cổ nhé.", b("BRANCH_2A")),
   ("Con vật trắng", "Bạn chọn con vật trắng: mình cùng nhìn gần bộ lông, cái đầu nhỏ và bàn chân giơ lên của nó nhé.", b("BRANCH_2B")),
   ("Đôi bàn tay", "Bạn chọn đôi bàn tay: mình cùng nhìn gần những ngón tay dài đang đặt trên lưng con vật nhé.", b("BRANCH_2C")),
   ("Áo và trang sức", "Bạn chọn áo và trang sức, mình cùng nhìn chuỗi hạt, áo và kiểu tóc nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn muốn lùi lại một bước, mình cùng nhìn cách người và vật được sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn gần gương mặt cô gái nhé. Điều gì ở gương mặt giữ mắt bạn lại đầu tiên?", [
   ("Ánh mắt nhìn ra ngoài khung", "Bạn để ý ánh mắt cô hướng ra ngoài khung tranh, về phía một điều ta không thấy.", q("Q2A.2_A")),
   ("Nụ cười rất nhẹ", "Bạn để ý khóe miệng: hơi cong lên một chút, như cô sắp cười hoặc vừa cười xong với ai đó.", q("Q2A.2_B")),
   ("Cái quay đầu", "Bạn để ý cái quay đầu: thân hướng một phía, đầu quay ngược lại, như cô vừa nghe ai gọi tên mình.", q("Q2A.2_C")),
   ("Làn da sáng mịn", "Bạn để ý làn da sáng như được chiếu đèn, chuyển dần vào bóng tối ở rìa gương mặt.", q("Q2A.2_B")),
 ], fb="Gương mặt là nơi Leonardo giấu nhiều cảm xúc nhất."),
 "Q2A.2_A": Q("Bạn thử nhìn theo ánh mắt cô gái: cô nhìn về phía bên phải, ra ngoài khung tranh. Bạn đoán cô đang nhìn gì?", [
   ("Một người vừa bước vào", "Bạn hình dung ai đó vừa xuất hiện ở cửa, khiến cô quay đầu lại nhìn.", None),
   ("Một người đang nói chuyện với cô", "Bạn hình dung có người đang nói chuyện với cô, và cô đang chăm chú lắng nghe.", None),
   ("Ánh sáng từ cửa sổ", "Bạn để ý ánh sáng như chiếu tới từ phía cô nhìn, như cô đang quay về phía nguồn sáng.", None),
   ("Không gì cả, cô đang nghĩ", "Bạn nghĩ cô không nhìn gì cả, ánh mắt chỉ đang chìm trong suy nghĩ của riêng mình.", None),
 ], fb="Điều cô gái nhìn là bí ẩn lớn nhất của bức tranh, và họa sĩ để ta tự đoán.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi cô gái đang nhìn gì", "C4")),
 "Q2A.3_A": Q("Cô không nhìn người xem. Bạn cảm thấy thế nào khi người trong chân dung nhìn đi nơi khác?", [
   ("Như đang lén nhìn cô", "Bạn cảm thấy như đang lén nhìn cô, vô tình chứng kiến một khoảnh khắc riêng tư.", None),
   ("Như bị phớt lờ", "Bạn cảm thấy hơi bị phớt lờ: mình đứng ngay đây mà cô không hề để ý.", None),
   ("Tự nhiên hơn", "Bạn thấy cô tự nhiên hơn, vì không phải tạo dáng nhìn thẳng ra phía người xem.", None),
 ], fb="Một ánh mắt nhìn nơi khác biến người xem thành người quan sát thầm lặng.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu phải đặt cho gương mặt cô gái một từ, bạn chọn từ nào?", [
   ("Chăm chú", "Bạn chọn “chăm chú”, như cô đang dồn hết sự chú ý vào một điều ngoài khung.", None),
   ("Thông minh", "Bạn chọn \"thông minh\": đôi mắt sáng, tỉnh táo, như đang theo dõi rất kỹ điều gì ngoài khung.", None),
   ("Kín đáo", "Bạn chọn \"kín đáo\": môi khép, nét mặt yên, gương mặt không để lộ nhiều điều cô đang nghĩ.", None),
   ("Trẻ trung", "Bạn chọn \"trẻ trung\": làn da mịn, gò má đầy, một gương mặt còn rất trẻ và đầy sức sống.", None),
 ], fb="Đặt tên cho một gương mặt là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Mình đã phóng to nửa dưới gương mặt cô trên màn hình rồi đó. Nhìn thật lâu vào khóe miệng, bạn đọc thấy điều gì ở đó?", [
   ("Một nụ cười rất nhẹ", "Bạn đọc thấy một nụ cười rất nhẹ, kín đáo, như chỉ dành cho người cô đang nhìn.", None),
   ("Không cười, chỉ bình thản", "Bạn đọc thấy sự bình thản: đôi môi khép, gương mặt điềm tĩnh, không biểu lộ.", None),
   ("Như sắp cười", "Bạn đọc thấy khoảnh khắc ngay trước khi nụ cười nở ra, khóe môi như sắp động.", None),
   ("Mình không chắc", "Không chắc cũng dễ hiểu, vì khóe miệng ấy chuyển rất mềm vào bóng tối; bạn thử nhìn thêm một lúc nhé.", None),
 ], fb="Những nụ cười mơ hồ là dấu ấn quen thuộc trong chân dung của Leonardo.", d=q("Q2A.3_B"),
    **trig("Người dùng so sánh với Mona Lisa", "C3")),
 "Q2A.3_B": Q("Ánh sáng chiếu lên một bên gương mặt, bên kia chìm dần vào bóng. Sự chuyển sáng tối ấy tạo cảm giác gì?", [
   ("Mềm mại", "Bạn thấy sự mềm mại: không có đường viền gắt, gương mặt như được vẽ bằng khói.", None),
   ("Có chiều sâu", "Bạn thấy chiều sâu: một bên má sáng, bên kia chìm dần vào bóng, gương mặt nổi khối như tượng.", None),
   ("Bí ẩn", "Bạn thấy một nửa gương mặt trong bóng luôn gợi một điều chưa nói hết.", None),
 ], fb="Leonardo nổi tiếng với cách chuyển sáng tối mềm mại trên gương mặt.", d=b("BRANCH_3A")),
 "Q2A.2_C": Q("Bạn thử để ý: thân cô hướng về phía bên trái bức tranh, còn đầu lại quay sang bên phải. Dáng ấy gợi cho bạn điều gì?", [
   ("Cô vừa bị gọi", "Bạn đọc ra một khoảnh khắc bị gọi: cô quay đầu lại trong tích tắc, thân chưa kịp xoay theo.", None),
   ("Cô đang chú ý điều gì đó", "Bạn thấy cơ thể ở đây mà tâm trí đã hướng sang chỗ khác, như đang chú ý một điều gì.", None),
   ("Cô đang tạo dáng", "Bạn thấy một dáng được sắp đặt để trông duyên dáng nhất, có chủ ý từng đường.", None),
 ], fb="Một cái quay đầu biến bức chân dung tĩnh thành một khoảnh khắc sống.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu cô nhìn thẳng vào người xem như nhiều chân dung khác, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất đi sự sống động", "Bạn nghĩ một cái nhìn thẳng sẽ làm khoảnh khắc đứng yên lại, mất đi sự sống động.", b("BRANCH_3B")),
   ("Gần gũi hơn", "Bạn nghĩ ánh mắt nhìn thẳng sẽ kéo người xem vào cuộc trò chuyện, gần gũi hơn.", b("BRANCH_3B")),
   ("Mình muốn biết cô đang nhìn ai", "Bạn muốn biết cô đang nhìn ai, mình cùng nghĩ về điều ngoài khung tranh nhé.", b("BRANCH_3C")),
 ], fb="Thử đổi hướng nhìn giúp thấy hướng nhìn hiện tại quan trọng thế nào."),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn con vật trắng trong tay cô gái nhé. Điều gì ở nó thu hút bạn đầu tiên?", [
   ("Bộ lông trắng", "Bạn để ý bộ lông: trắng mịn, sáng nổi bật giữa nền tối, tay áo đỏ và tấm choàng xanh.", q("Q2B.2_A")),
   ("Cái đầu quay cùng hướng", "Bạn thấy đầu con vật quay cùng hướng với đầu cô gái, như hai cái quay đầu soi bóng nhau.", q("Q2B.2_B")),
   ("Bàn chân giơ lên", "Bạn để ý bàn chân: một chân trước giơ lên, những móng vuốt nhỏ cong lại rất rõ ràng.", q("Q2B.2_C")),
   ("Kích thước của nó", "Bạn để ý kích thước: con vật dài gần bằng cánh tay cô, khá to so với cách được bế gọn trên tay.", q("Q2B.2_A")),
 ], fb="Con vật là nhân vật thứ hai của bức chân dung, và cũng bí ẩn không kém."),
 "Q2B.2_A": Q("Theo bạn, con vật này giống con vật nào bạn từng thấy nhất?", [
   ("Một con chồn", "Bạn thấy một loài chồn: thân dài, đầu nhỏ, tai tròn, mõm nhọn, dáng uốn cong rất linh hoạt.", None),
   ("Một con mèo", "Bạn thấy một con mèo: cô bế nó áp vào người, tay vuốt lưng, như ôm một con mèo quen.", None),
   ("Không giống con nào cụ thể", "Bạn thấy nó không giống hẳn con nào, như được ghép từ nhiều con vật khác nhau.", None),
 ], fb="Con vật trong tranh không nhất thiết phải giống thật, và đó là một manh mối.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi con vật là con gì", "C5")),
 "Q2B.3_A": Q("Con vật to và mạnh hơn một con chồn thật. Bạn nghĩ vì sao họa sĩ vẽ nó như vậy?", [
   ("Để nó nổi bật hơn", "Bạn nghĩ con vật to để nổi bật, chiếm một chỗ quan trọng trong bố cục.", None),
   ("Vì nó mang một ý nghĩa", "Bạn nghĩ con vật mang một ý nghĩa, như một biểu tượng hơn là một con vật thật.", None),
   ("Để cân với cô gái", "Bạn thấy người và vật cần có sức nặng tương đương, để hai bên tranh cân nhau.", None),
 ], fb="Khi một chi tiết không giống thật, thường là vì nó đang nói một điều khác.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu phải đặt cho con vật một tính cách, bạn chọn tính cách nào?", [
   ("Kiêu hãnh", "Bạn chọn \"kiêu hãnh\": đầu ngẩng, mắt sáng, chân trước giơ lên, một dáng đứng đầy tự tin.", None),
   ("Ngoan ngoãn", "Bạn chọn \"ngoan ngoãn\": nó nằm yên trong vòng tay cô, để những ngón tay vuốt dọc lưng mình.", None),
   ("Cảnh giác", "Bạn chọn “cảnh giác”: chân giơ lên, mắt nhìn chăm chú như sẵn sàng phản ứng.", None),
   ("Hoang dã", "Bạn chọn “hoang dã”: móng vuốt và thân hình săn chắc gợi bản năng của nó.", None),
 ], fb="Gán tính cách cho con vật là cách đọc mối quan hệ giữa nó và cô gái.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Đầu con vật và đầu cô gái quay cùng một hướng. Bạn nghĩ sự giống nhau ấy nói gì?", [
   ("Cả hai cùng nghe một điều", "Bạn nghĩ cả hai cùng nghe một điều, như người và vật bị cùng một âm thanh thu hút.", None),
   ("Con vật là hình ảnh của cô", "Bạn đọc con vật như một hình ảnh của chính cô gái, một phiên bản khác của cô.", None),
   ("Chỉ để bố cục đẹp", "Bạn thấy hai đầu quay cùng hướng tạo một nhịp điệu hài hòa cho bố cục.", None),
 ], fb="Hai nhân vật cùng chuyển động là một trong những sáng tạo của bố cục này.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi về sự xoay người", "C4")),
 "Q2B.3_B": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che phần dưới, chỉ để lại cô gái từ vai trở lên trên màn hình. Không còn con vật, bức tranh có còn sống động như trước không?", [
   ("Kém sống động hơn", "Bạn thấy bức tranh kém sống động hơn, vì con vật góp một nửa chuyển động.", None),
   ("Trống trải hơn", "Bạn thấy bức tranh trống trải hơn, phần dưới sẽ có một khoảng trống lớn.", None),
   ("Vẫn như cũ", "Bạn thấy gương mặt cô gái đã đủ làm bức tranh sống, dù không có con vật.", None),
 ], fb="Thử bỏ đi một phần là cách thấy phần ấy làm gì cho bức tranh.", d=b("BRANCH_3C"),
    **cond("Người dùng muốn biết con vật có ý nghĩa gì", b("BRANCH_3D"))),
 "Q2B.2_C": Q("Mình đã phóng to bàn chân trước của con vật trên màn hình rồi đó: móng vuốt rõ ràng, các ngón xòe ra. Chi tiết ấy cho bạn cảm giác gì?", [
   ("Mạnh mẽ", "Bạn thấy móng vuốt cho biết con vật không hề yếu đuối, dù đang nằm yên.", None),
   ("Như đang bám vào áo", "Bạn thấy bàn chân như đang bám: móng vuốt xòe ra trên tay áo, như để giữ thăng bằng trong vòng tay.", None),
   ("Hơi đáng sợ", "Bạn để ý móng vuốt sắc ngay gần bàn tay mềm mại, một chút căng thẳng giữa hai thứ.", None),
 ], fb="Một chi tiết nhỏ như móng vuốt có thể thay đổi cảm giác về cả con vật.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Một con vật có móng vuốt nằm yên dưới bàn tay mềm mại. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Sự thuần hóa", "Bạn đọc ra sự thuần hóa: một sức mạnh hoang dã được bàn tay dịu dàng giữ yên.", None),
   ("Sự tin tưởng", "Bạn đọc ra sự tin tưởng: con vật mạnh mẽ mà vẫn tin người đang bế nó.", None),
   ("Sự đối lập", "Bạn đọc ra sự đối lập: mềm và cứng, dịu dàng và hoang dã cùng có mặt.", None),
 ], fb="Đặt hai điều trái ngược cạnh nhau là cách tạo chiều sâu cho bức tranh.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn bàn tay cô gái đặt trên lưng con vật nhé. Điều gì ở bàn tay thu hút bạn đầu tiên?", [
   ("Những ngón tay dài", "Bạn để ý những ngón tay dài, mảnh, hơi cong, trải trên bộ lông trắng.", q("Q2C.2_A")),
   ("Khớp tay rõ ràng", "Bạn để ý khớp tay: từng đốt ngón, từng nếp da, cả đường gân trên mu bàn tay được vẽ rất kỹ.", q("Q2C.2_B")),
   ("Cử chỉ vuốt ve", "Bạn để ý cử chỉ: những ngón tay cong nhẹ trên lưng con vật, như dừng lại giữa một cái vuốt ve.", q("Q2C.2_C")),
   ("Bàn tay khá to", "Bạn để ý kích thước: bàn tay dài và to hơn mình nghĩ, nhất là đặt cạnh gương mặt nhỏ nhắn.", q("Q2C.2_A")),
 ], fb="Bàn tay là một trong những chỗ Leonardo vẽ kỹ nhất bức tranh."),
 "Q2C.2_A": Q("Bạn thử so bàn tay với gương mặt cô gái. Bàn tay có hợp với gương mặt không?", [
   ("Hợp, đều thanh mảnh", "Bạn thấy bàn tay và gương mặt hợp nhau, cùng mảnh mai và duyên dáng.", None),
   ("Bàn tay trông lớn hơn", "Bạn thấy bàn tay trông lớn hơn: ngón dài, khớp rõ, mạnh mẽ hơn hẳn gương mặt trẻ trung phía trên.", None),
   ("Bàn tay trông già hơn", "Bạn thấy những khớp tay rõ ràng làm bàn tay trông trưởng thành hơn gương mặt.", None),
 ], fb="So sánh các phần cơ thể giúp ta thấy họa sĩ nhấn mạnh điều gì.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Bàn tay nằm ngay giữa bức tranh, gần trung tâm. Bạn nghĩ vì sao họa sĩ đặt nó ở đó?", [
   ("Để nối cô gái với con vật", "Bạn thấy bàn tay là cầu nối giữa người và vật, đặt đúng chỗ hai bên gặp nhau.", None),
   ("Để khoe tài vẽ tay", "Bạn nghĩ người vẽ muốn khoe tay nghề: một bàn tay khó vẽ đặt ngay giữa tranh, chỗ ai cũng thấy.", None),
   ("Để dẫn mắt người xem", "Bạn thấy bàn tay dẫn mắt: từ gương mặt đi xuống bàn tay rồi tới con vật.", None),
 ], fb="Vị trí của một chi tiết trong khung tranh luôn có lý do.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Mình đã phóng to bàn tay trên màn hình rồi đó: móng tay, nếp nhăn quanh khớp, cả đường gân khi ngón tay cong. Bạn thấy độ chi tiết ấy thế nào?", [
   ("Như thật", "Bạn thấy chi tiết đến mức như bàn tay sắp cử động, ngón tay sắp miết thêm một đường.", None),
   ("Như bản vẽ giải phẫu", "Bạn thấy người vẽ hẳn đã quan sát bàn tay người rất kỹ, như một bản vẽ cơ thể.", None),
   ("Mình không để ý trước đó", "Không sao, bàn tay thường bị gương mặt làm lu mờ; giờ phóng to rồi, bạn thử nhìn từng khớp ngón nhé.", None),
 ], fb="Độ chi tiết của bàn tay cho thấy hiểu biết sâu sắc của họa sĩ về cơ thể người.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về bàn tay được vẽ kỹ", "C7")),
 "Q2C.3_B": Q("Một bàn tay vẽ kỹ như vậy nói gì về cách họa sĩ nhìn con người, theo bạn?", [
   ("Ông nhìn rất kỹ mọi thứ", "Bạn thấy người vẽ nhìn rất kỹ mọi thứ, không chi tiết nào là không đáng quan sát.", None),
   ("Ông hiểu cơ thể từ bên trong", "Bạn thấy đường gân chuyển động cho biết người vẽ hiểu cách một bàn tay hoạt động.", None),
   ("Ông muốn nhân vật sống động", "Bạn thấy một bàn tay thật, có khớp, có gân, làm cả nhân vật như đang sống, đang cử động.", None),
 ], fb="Cách họa sĩ vẽ một chi tiết nói lên cách họ nhìn cả thế giới.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Bàn tay đặt trên lưng con vật như đang vuốt ve. Bạn nghĩ cử chỉ ấy nói gì về cô gái?", [
   ("Cô dịu dàng", "Bạn đọc thấy sự dịu dàng: một cái vuốt nhẹ cho thấy cô trìu mến con vật.", None),
   ("Cô đang giữ con vật yên", "Bạn thấy cô đang giữ con vật yên: những ngón tay vừa vuốt vừa ấn nhẹ, để nó khỏi vùng ra.", None),
   ("Cô làm theo thói quen", "Bạn thấy một thói quen: bàn tay vuốt lưng con vật, còn ánh mắt và tâm trí cô đã hướng chỗ khác.", None),
 ], fb="Một cử chỉ tay có thể nói nhiều về tính cách nhân vật.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Tay cô đang vuốt con vật, mắt cô lại nhìn sang nơi khác. Bạn thấy hai điều ấy cùng nhau gợi gì?", [
   ("Cô đang phân tâm", "Bạn thấy cô đang phân tâm: một nửa ở đây với con vật, một nửa ở nơi khác.", None),
   ("Cô rất bình thản", "Bạn thấy cô rất bình thản, vuốt ve theo thói quen mà không cần nhìn xuống.", None),
   ("Có điều gì quan trọng hơn ngoài kia", "Bạn nghĩ điều ngoài kia hẳn quan trọng hơn, đủ để kéo ánh mắt cô khỏi con vật.", None),
 ], fb="Sự lệch giữa tay và mắt là một trong những điều làm bức tranh sống động.", d=q("Q2C.4_C")),
 "Q2C.4_C": Q("Mình đã phóng to chỗ đầu ngón tay chạm vào bộ lông trên màn hình rồi đó. Nhìn gần, bạn thấy bàn tay đang ấn xuống hay chỉ chạm hờ?", [
   ("Ấn xuống, giữ chặt", "Bạn để ý những ngón tay lún nhẹ vào bộ lông, như đang giữ con vật nằm yên.", None),
   ("Chỉ chạm hờ", "Bạn thấy đầu ngón tay như vừa đặt lên, nhẹ tới mức bộ lông gần như không bị ép xuống.", None),
   ("Đang miết theo lông", "Bạn đọc những ngón tay cong như đang miết dọc theo lưng, giữa chừng một cái vuốt.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn chỗ bộ lông quanh đầu ngón tay, xem nó có bị lõm xuống không nhé.", None),
 ], fb="Lực của một bàn tay có thể cho biết người ấy đang giữ hay đang vỗ về.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn trang phục và trang sức của cô gái nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Chuỗi hạt sẫm màu", "Bạn để ý chuỗi hạt sẫm màu vòng hai lần quanh cổ, một vòng rủ dài xuống ngực.", q("Q2D.2_A")),
   ("Kiểu tóc ép gọn", "Bạn để ý tóc ép sát đầu, có dải băng mảnh trên trán và một tấm voan mỏng.", q("Q2D.2_B")),
   ("Chiếc áo nhiều màu", "Bạn để ý chiếc áo nhiều màu: tay đỏ, viền vàng, tấm choàng xanh vắt qua vai.", q("Q2D.2_C")),
   ("Dải băng trên trán", "Bạn để ý dải băng: một sợi đen rất mảnh chạy ngang trán, giữ tấm voan, nét nhỏ mà rõ.", q("Q2D.2_B")),
 ], fb="Trang phục cho biết nhiều về địa vị và thời đại của người trong tranh."),
 "Q2D.2_A": Q("Chuỗi hạt sẫm màu nổi trên làn da sáng. Bạn thấy nó làm gì cho bức chân dung?", [
   ("Làm cổ trông thanh hơn", "Bạn thấy cổ trông thanh hơn: chuỗi hạt sẫm vòng xuống thành đường cong, tôn lên dáng cổ thon.", None),
   ("Tạo điểm nhấn", "Bạn thấy mảng tối nhỏ giữa vùng da sáng thành một điểm nhấn thu hút ánh nhìn.", None),
   ("Cho thấy sự giàu có", "Bạn đọc chuỗi hạt như dấu hiệu giàu có: trang sức trên cổ là thứ người có địa vị mới đeo.", None),
 ], fb="Một món trang sức nhỏ có thể dẫn dắt ánh nhìn của người xem.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Chuỗi hạt vòng thứ hai rủ xuống, dẫn mắt từ cổ xuống tới con vật. Bạn có thấy đường dẫn ấy không?", [
   ("Có, rất rõ", "Bạn thấy mắt mình được đưa xuống dần theo vòng hạt, như theo một sợi dây.", None),
   ("Mình chưa thấy", "Không sao, bạn thử dò theo vòng hạt dài từ cổ xuống tới chỗ con vật nhé.", None),
   ("Mình thấy nó chỉ là trang sức", "Bạn nhìn chuỗi hạt như một món trang sức, không cần nó làm đường dẫn cho mắt.", None),
 ], fb="Các đường cong trong tranh thường âm thầm dẫn mắt người xem đi.", d=q("Q2D.4_A")),
 "Q2D.4_A": Q("Mình đã phóng to chuỗi hạt trên màn hình rồi đó. Bạn thử đếm: chuỗi hạt vòng quanh cổ cô mấy vòng?", [
   ("Hai vòng", "Bạn đếm được hai vòng: một vòng ôm sát cổ, một vòng dài rủ xuống ngực.", None),
   ("Một vòng rất dài", "Bạn thấy chuỗi hạt như một sợi dài duy nhất, quấn lại rồi buông xuống.", None),
   ("Nhiều hơn hai", "Bạn để ý những đoạn hạt chồng lên nhau, khiến chuỗi trông như có nhiều vòng.", None),
   ("Khó đếm", "Khó đếm cũng dễ hiểu, vì hạt sẫm gần màu với bóng tối; bạn thử dò từ gáy xuống ngực nhé.", None),
 ], fb="Đếm từng vòng là cách nhìn chậm một món trang sức tưởng như rất đơn giản.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Bạn thử nhìn kiểu tóc: tóc ép sát đầu, ôm quanh cằm, có tấm voan mỏng và dải băng. Kiểu tóc ấy gợi cho bạn điều gì?", [
   ("Gọn gàng, nghiêm chỉnh", "Bạn thấy vẻ gọn gàng: tóc ép sát đầu, ôm quanh cằm, không một sợi tóc nào rối ra ngoài.", None),
   ("Thời trang của thời ấy", "Bạn thấy thời trang của một thời xa: tóc ép, voan mỏng, dải băng trên trán, rất khác ngày nay.", None),
   ("Làm gương mặt nổi bật", "Bạn thấy gương mặt nổi bật: tóc ép sát như một khung tối ôm lấy, để làn da sáng hiện ra trọn vẹn.", None),
 ], fb="Kiểu tóc là một dấu hiệu thời trang và địa vị của người thời Phục Hưng.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về kiểu tóc", "C9")),
 "Q2D.3_B": Q("Mình đã phóng to phần trán và mái tóc trên màn hình rồi đó. Tấm voan mỏng gần như trong suốt trên tóc. Bạn thấy người vẽ thể hiện độ mỏng ấy thế nào?", [
   ("Rất tinh tế", "Bạn thấy sự tinh tế: tấm voan mỏng gần như trong suốt, chỉ lộ ra ở đường viền mảnh trên tóc.", None),
   ("Mình không nhìn thấy", "Không sao, tấm voan rất mỏng; giờ phóng to rồi, bạn thử tìm đường viền vàng chạy qua trán nhé.", None),
   ("Như không có gì", "Bạn thấy tấm voan như không có gì: màu tóc hiện xuyên qua, chỉ một đường viền cho biết nó ở đó.", None),
 ], fb="Vẽ được thứ gần như vô hình là một thử thách của tài năng.", d=b("BRANCH_3C")),
 "Q2D.2_C": Q("Chiếc áo có tay đỏ, viền vàng thêu, và một tấm choàng xanh vắt qua một bên vai. Bạn thấy trang phục ấy thế nào?", [
   ("Sang trọng", "Bạn thấy sự sang trọng: tay áo đỏ, viền vàng thêu, tấm choàng xanh, toàn màu của người giàu có.", None),
   ("Hài hòa", "Bạn thấy sự hài hòa: đỏ của tay áo, xanh của tấm choàng, vàng của đường thêu cân nhau trên nền tối.", None),
   ("Đơn giản hơn mình nghĩ", "Bạn thấy sự tiết chế: trang phục không quá lộng lẫy, như được giữ giản dị để gương mặt nổi lên.", None),
 ], fb="Trang phục được vẽ vừa đủ sang, không lấn át gương mặt và con vật.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi về trang phục", "C9")),
 "Q2D.3_C": Q("Nếu cô gái mặc thêm nhiều trang sức và áo lộng lẫy hơn, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Rối mắt hơn", "Bạn nghĩ quá nhiều chi tiết sẽ làm mắt người xem không biết nhìn vào đâu.", None),
   ("Mất đi vẻ thanh lịch", "Bạn thấy sẽ mất vẻ thanh lịch: chính sự tiết chế ở áo và trang sức làm cô trông nhã nhặn.", None),
   ("Sang trọng hơn", "Bạn nghĩ sẽ sang trọng hơn: thêm vàng bạc, thêm vải lộng lẫy, bức chân dung sẽ khoe địa vị rõ hơn.", None),
 ], fb="Tiết chế chi tiết là một lựa chọn để giữ ánh nhìn vào điều quan trọng nhất.", d=b("BRANCH_3A")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn hình khối của người và vật cùng nhau nhé. Bạn thấy chúng tạo thành hình gì?", [
   ("Một hình tam giác", "Bạn thấy một hình tam giác vững chãi, từ đầu cô gái xuống hai vai và con vật.", None),
   ("Một vòng xoắn", "Bạn thấy một vòng xoắn: thân xoay một hướng, đầu xoay hướng khác, con vật cũng xoay theo cô.", None),
   ("Một đường chéo", "Bạn thấy một đường chéo: từ gương mặt cô xuống bàn tay rồi tới con vật, mắt đi theo một đường nghiêng.", None),
   ("Mình không thấy hình gì rõ", "Không sao, bạn thử nheo mắt lại, chỉ nhìn các khối sáng, xem chúng xếp thành hình gì nhé.", None),
 ], fb="Những hình khối ẩn trong dáng người quyết định cảm giác của cả bức tranh.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục", "C4")),
 "Q2E.2": Q("Bạn thử nheo mắt nhìn tổng thể: chỉ còn lại các mảng màu. Bạn thấy những màu nào nổi lên?", [
   ("Trắng ngà của da và lông", "Bạn thấy hai mảng sáng nhất là gương mặt và con vật, màu trắng ngà nổi trên nền đen.", None),
   ("Đỏ của tay áo", "Bạn để ý mảng đỏ: tay áo ấm áp nằm ngay giữa tranh, sát cạnh bộ lông trắng của con vật.", None),
   ("Xanh của tấm choàng", "Bạn để ý mảng xanh: tấm choàng lạnh hơn, vắt qua một bên vai, cân lại với màu đỏ của tay áo.", None),
   ("Đen của nền", "Bạn để ý nền đen: bao quanh cô gái từ mọi phía, làm da, lông, áo đều sáng lên rõ rệt.", None),
 ], fb="Nheo mắt nhìn là cách để thấy bộ khung màu của bức tranh.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: mình đã che gương mặt, chỉ để lại bàn tay và con vật trên màn hình. Khi không thấy gương mặt, bạn có còn đoán được cô là người thế nào không?", [
   ("Vẫn đoán được, qua bàn tay", "Bạn thấy bàn tay đặt nhẹ và những ngón dài vẫn kể về một người dịu dàng, chỉn chu.", None),
   ("Đoán được qua con vật", "Bạn đọc con vật như một tấm gương của chủ nó: kiêu hãnh, cảnh giác, mà vẫn nằm yên.", None),
   ("Khó đoán hơn hẳn", "Bạn nhận ra gương mặt là nơi giữ phần lớn câu chuyện, thiếu nó, người trong tranh như biến mất.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn bàn tay rồi nhìn đầu con vật, xem chúng có nói cùng một điều không nhé.", None),
 ], fb="Che bớt gương mặt giúp mình thấy những phần khác của bức chân dung cũng đang kể chuyện.", d=b("BRANCH_3A")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh, nơi mắt mình dừng lại đầu tiên. Ánh sáng tập trung ở đâu?", [
   ("Gương mặt cô gái", "Bạn tìm thấy gương mặt: chỗ sáng nhất tranh, như cô đang quay về phía một ngọn đèn.", q("Q2E.3_A")),
   ("Bộ lông con vật", "Bạn tìm thấy bộ lông: màu trắng bắt ánh sáng rất mạnh, sáng ngang gương mặt phía trên.", q("Q2E.3_A")),
   ("Bàn tay", "Bạn tìm thấy bàn tay: những ngón tay sáng nổi lên trên nền áo đỏ và bộ lông con vật.", q("Q2E.3_B")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn lại, xem mảng nào sáng nhất nhé.", q("Q2E.3_C")),
 ], fb="Chỗ sáng nhất trong tranh thường là chỗ họa sĩ muốn mình nhìn trước.", _light_entry=True),
 "Q2E.3_A": Q("Ánh sáng chiếu từ phía cô gái đang nhìn tới. Bạn thấy điều đó có ý nghĩa gì?", [
   ("Cô đang nhìn về phía ánh sáng", "Bạn thấy ánh nhìn và nguồn sáng cùng một hướng, như cô bị thu hút về phía ấy.", None),
   ("Ánh sáng làm cô nổi bật", "Bạn thấy ánh sáng làm cô nổi bật: đơn giản là để gương mặt sáng rõ nhất giữa nền tối.", None),
   ("Mình chưa để ý hướng sáng", "Chưa để ý hướng sáng cũng không sao: bạn thử so hai bên má, xem bên nào sáng hơn, bên nào chìm vào bóng nhé.", None),
 ], fb="Hướng ánh sáng và hướng ánh nhìn trùng nhau là một chi tiết tinh tế.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Bàn tay được chiếu sáng gần như ngang gương mặt. Bạn nghĩ vì sao họa sĩ làm vậy?", [
   ("Để bàn tay quan trọng ngang gương mặt", "Bạn thấy bàn tay được coi quan trọng ngang gương mặt, cũng là một phần câu chuyện.", None),
   ("Để nối gương mặt với con vật", "Bạn thấy ánh sáng nối các phần: từ gương mặt xuống bàn tay rồi tới con vật, mắt đi theo một đường.", None),
   ("Chỉ là ánh sáng tự nhiên", "Bạn thấy ánh sáng tự nhiên: nó chiếu lên những gì ở gần nó, gương mặt, bàn tay, bộ lông.", None),
 ], fb="Ánh sáng là cách họa sĩ nói điều gì quan trọng.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nền tranh hoàn toàn đen, không có phòng, không có cửa sổ. Bạn thấy nền ấy làm gì cho bức tranh?", [
   ("Làm cô gái nổi bật hẳn", "Bạn thấy nền đen làm cô gái nổi bật hẳn, không gì cạnh tranh với cô.", None),
   ("Làm bức tranh lạnh lẽo", "Bạn thấy nền tối lạnh lẽo: không phòng, không cửa sổ, chỉ một màu đen tạo không khí nghiêm trang.", None),
   ("Làm mình tò mò cô đang ở đâu", "Bạn thấy không có bối cảnh, người xem phải tự tưởng tượng cô đang ở đâu.", None),
 ], fb="Nền tranh cũng có câu chuyện riêng của nó.", d=q("Q2E.4"),
    **trig("Người dùng hỏi vì sao nền đen", "C8")),
 "Q2E.4": Q("Hãy tưởng tượng nền tranh có màu xám xanh nhạt thay vì đen. Bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Nhẹ nhàng, tươi sáng hơn", "Bạn thấy sẽ nhẹ nhàng hơn: một nền xám xanh nhạt sẽ làm cô gái bớt nghiêm, như đứng giữa ban ngày.", None),
   ("Cô gái bớt nổi bật", "Bạn thấy nền sáng sẽ làm đường viền người kém rõ, cô gái bớt nổi lên.", None),
   ("Như có không khí xung quanh", "Bạn thấy một nền màu sẽ tạo cảm giác có không khí xung quanh, không còn như trong bóng tối.", None),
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
   ("Chăm chú lắng nghe", "Bạn thấy cô đang chăm chú lắng nghe: cái quay đầu và ánh mắt hướng ra ngoài như đang nghe ai đó.", q("Q3A.2_A")),
   ("Vui vẻ kín đáo", "Bạn thấy một niềm vui kín đáo: khóe môi hơi cong, đôi mắt sáng, như cô vừa nghe một điều dễ chịu.", q("Q3A.2_B")),
   ("Bình thản", "Bạn thấy sự bình thản: gương mặt điềm tĩnh, không một nét căng thẳng.", q("Q3A.2_C")),
   ("Mong đợi", "Bạn thấy sự mong đợi, như cô đang chờ một điều sắp đến từ phía mình nhìn.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc, và gương mặt này quả thật không dễ gói vào một chữ.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những gương mặt cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Nếu cô đang lắng nghe, bạn nghĩ cô đang nghe điều gì?", [
   ("Một lời gọi", "Bạn hình dung một lời gọi, như ai đó vừa gọi tên cô từ phía bên kia căn phòng.", None),
   ("Một câu chuyện thú vị", "Bạn hình dung một câu chuyện thú vị: đủ để cô quay hẳn đầu lại, mắt sáng lên lắng nghe.", None),
   ("Âm nhạc", "Bạn hình dung tiếng nhạc vọng tới từ đâu đó, kéo cô về phía âm thanh.", None),
 ], fb="Tưởng tượng điều cô gái nghe là cách bước vào khoảnh khắc của bức tranh.", d=q("Q3A.4"),
    **trig("Người dùng hỏi cô đang nghe gì", "C4")),
 "Q3A.2_B": Q("Niềm vui kín đáo hiện rõ nhất ở đâu, theo bạn?", [
   ("Khóe miệng", "Bạn thấy niềm vui ở khóe miệng, một nụ cười nhẹ như chỉ mình cô biết.", None),
   ("Đôi mắt sáng", "Bạn thấy niềm vui ở đôi mắt: sáng, có chút lấp lánh, như ánh mắt của người đang thích thú.", None),
   ("Cái vuốt ve con vật", "Bạn thấy niềm vui trong cái vuốt ve thư thái của người đang thấy dễ chịu.", None),
 ], fb="Niềm vui kín đáo là một trong những cảm xúc khó vẽ nhất.", d=q("Q3A.4")),
 "Q3A.2_C": Q("Sự bình thản của cô đến từ đâu, theo bạn?", [
   ("Từ sự tự tin", "Bạn thấy sự bình thản đến từ sự tự tin của một người biết vị trí của mình.", None),
   ("Từ thói quen tạo dáng", "Bạn nghĩ ngồi cho người vẽ đòi hỏi sự kiên nhẫn, và sự điềm tĩnh ấy hiện lên gương mặt.", None),
   ("Từ tuổi trẻ vô tư", "Bạn thấy sự bình thản của tuổi trẻ: làn da mịn, gương mặt chưa một nếp lo âu.", None),
 ], fb="Sự bình thản cũng có nhiều nguồn gốc khác nhau.", d=q("Q3A.3_C")),
 "Q3A.3_C": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự bình thản ấy rõ hơn. Đó là chi tiết nào?", [
   ("Gương mặt không căng", "Bạn chọn gương mặt không căng: không một nếp nhăn, không một nét lo âu trên làn da trẻ.", q("Q3A.4")),
   ("Bàn tay thư thả", "Bạn chọn bàn tay thư thả: những ngón tay đặt nhẹ trên lưng con vật, không gồng, không siết.", q("Q3A.4")),
   ("Nền tối tĩnh lặng", "Bạn chọn nền tối tĩnh lặng, thứ làm khung cảnh yên tĩnh; mình cùng nghĩ thêm nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_D": Q("Nếu cô đang mong đợi, bạn nghĩ cô mong đợi ai hay điều gì?", [
   ("Một người quan trọng với cô", "Bạn nghĩ cô đang chờ một người quan trọng, ánh mắt như đã biết người ấy sắp tới.", None),
   ("Một tin tức", "Bạn nghĩ cô đang chờ một tin tức, một điều có thể thay đổi cuộc sống.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, điều cô chờ vốn được để ngoài khung tranh.", None),
 ], fb="Sự mong đợi làm bức chân dung tĩnh trở thành một khoảnh khắc có trước có sau.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Một gương mặt có thể mang nhiều cảm xúc cùng lúc. Bạn nghĩ đó là những cảm xúc nào?", [
   ("Tò mò và điềm tĩnh", "Bạn thấy ánh mắt tò mò trên một gương mặt điềm tĩnh, hai điều cùng có mặt.", None),
   ("Vui và e dè", "Bạn thấy vui và e dè: một nụ cười rất nhẹ ở khóe môi, mà gương mặt vẫn giữ khoảng cách.", None),
   ("Dịu dàng và tự tin", "Bạn thấy bàn tay dịu dàng và dáng đứng tự tin cùng nằm trong một con người.", None),
 ], fb="Nhận ra nhiều lớp cảm xúc là một cách nhìn gương mặt rất tinh.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại gương mặt", "Bạn muốn nhìn lại gương mặt: ánh mắt quay đi và khóe môi ấy vẫn còn nhiều điều để nhìn thêm.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu một gương mặt kín đáo như vậy.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Người không nhìn mình", "Bạn chọn người không nhìn mình: mình cùng nghĩ về vị trí của người đứng xem trước cô gái nhé.", b("BRANCH_3B")),
   ("Điều ngoài khung tranh", "Bạn chọn điều ngoài khung tranh: mình cùng nghĩ về điều cô đang quay đầu lại nhìn nhé.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức chân dung có thể giữ lại một gương mặt, cũng có thể giữ lại một khoảnh khắc. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Khoảnh khắc quay đầu", "Bạn thấy bức tranh giữ lại khoảnh khắc quay đầu, một tích tắc được giữ mãi.", None),
   ("Tuổi trẻ của một người", "Bạn thấy bức tranh giữ lại tuổi trẻ của một người, nguyên vẹn qua hơn năm thế kỷ.", None),
   ("Một mối quan hệ", "Bạn thấy bức tranh giữ lại một mối quan hệ, giữa cô và người cô nhìn, hay giữa cô và con vật.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người vẽ muốn không bị quên.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn cô gái này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì cái quay đầu đủ rõ để ai cũng cảm nhận.", None),
   ("Có lẽ khác", "Bạn nghĩ người khác sẽ thấy khác: một gương mặt kín đáo như vậy sẽ được mỗi người đọc một kiểu.", None),
   ("Tùy họ đoán cô nhìn gì", "Bạn thấy điều mỗi người đoán ở ngoài khung tranh sẽ quyết định cảm xúc họ đọc được.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Cô gái nhìn đi nơi khác, không nhìn người xem. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Một người quan sát thầm lặng", "Bạn thấy mình là người quan sát thầm lặng, đứng ở góc phòng nhìn cô.", q("Q3B.2_A")),
   ("Một người bị phớt lờ", "Bạn thấy mình bị phớt lờ: có mặt ngay trước cô mà cô quay hẳn đi, không một lần nhìn tới.", q("Q3B.2_B")),
   ("Một người tò mò", "Bạn thấy mình tò mò: muốn quay đầu theo hướng cô nhìn để xem ngoài khung tranh có gì.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Là người quan sát thầm lặng, bạn thấy mình được phép nhìn những gì mà người cô đang nhìn không thấy?", [
   ("Bàn tay đang vuốt", "Bạn thấy mình được nhìn rõ cử chỉ của bàn tay, điều người phía bên kia khó thấy.", None),
   ("Gương mặt nghiêng", "Bạn thấy mình được nhìn cô từ một góc nghiêng, góc mà người cô đang nhìn không thể thấy.", None),
   ("Mọi chi tiết", "Bạn thấy người quan sát thầm lặng có thể nhìn tất cả, lâu bao nhiêu cũng được.", None),
 ], fb="Người quan sát thầm lặng có một đặc quyền: nhìn mà không bị nhìn lại.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Cảm giác bị phớt lờ ấy dễ chịu hay khó chịu với bạn?", [
   ("Dễ chịu", "Bạn thấy dễ chịu: không bị nhìn lại, mình được tự do quan sát gương mặt ấy bao lâu cũng được.", None),
   ("Hơi khó chịu", "Bạn thấy hơi khó chịu: đứng ngay trước mặt mà cô không nhìn tới, mình muốn được cô để ý.", None),
   ("Lạ", "Bạn thấy lạ: khác hẳn những bức chân dung nhìn thẳng ra, ở đây mình đứng ngoài khoảnh khắc.", None),
 ], fb="Cảm giác của người xem cũng là một phần của bức tranh.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Nếu bạn quay đầu theo hướng cô nhìn, bạn mong sẽ thấy gì?", [
   ("Một người đang nói chuyện", "Bạn mong thấy một người đang nói chuyện với cô: người đã khiến cô quay đầu và mỉm cười.", None),
   ("Một ô cửa sáng", "Bạn mong thấy một ô cửa sáng: nơi ánh sáng ấm chiếu tới, rọi lên gương mặt cô.", None),
   ("Một điều bất ngờ", "Bạn mong thấy một điều bất ngờ: đủ khiến cô quay đầu ngay, và con vật cũng ngẩng lên nhìn.", None),
 ], fb="Tò mò về điều ngoài khung tranh là phản ứng mà bức tranh này muốn tạo ra.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng cô gái có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Ai đó vừa gọi tôi", "Bạn nghe cô nói “ai đó vừa gọi tôi”, một câu hợp với cái quay đầu đột ngột.", None),
   ("Xem kìa", "Bạn nghe cô nói “xem kìa”, một lời mời người xem cùng nhìn theo hướng cô.", None),
   ("Mình không đoán được", "Một gương mặt kín đáo như vậy quả thật khó đoán lời, và có lẽ cô giữ điều ấy cho riêng mình.", None),
 ], fb="Cho nhân vật một câu nói là cách mình bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng cô gái quay hẳn lại nhìn thẳng vào bạn. Khoảnh khắc ấy sẽ thay đổi thế nào?", [
   ("Mình thành người cô đang chờ", "Bạn thấy mình sẽ thành người cô đang chờ: ánh mắt và nụ cười kia sẽ dành cho chính mình.", None),
   ("Mất đi sự tự nhiên", "Bạn thấy sẽ mất sự tự nhiên: một ánh nhìn tạo dáng sẽ thay cho khoảnh khắc quay đầu rất thật.", None),
   ("Gần gũi hơn", "Bạn thấy ánh mắt nhìn thẳng sẽ tạo một mối liên hệ trực tiếp, gần gũi hơn.", None),
 ], fb="Tưởng tượng một ánh nhìn khác giúp thấy ánh nhìn hiện tại quan trọng thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Cô gái đang nhìn và lắng nghe một điều nằm ngoài khung tranh. Bạn nghĩ điều không được vẽ ra ấy quan trọng thế nào?", [
   ("Rất quan trọng, nó là lý do của mọi thứ", "Bạn thấy điều ngoài khung là lý do của mọi thứ: cái quay đầu, ánh mắt, nụ cười đều vì nó.", q("Q3C.2_A")),
   ("Nó tạo ra bí ẩn", "Bạn thấy chính vì không được vẽ ra, nó tạo nên bí ẩn để người xem tự tưởng tượng mãi.", q("Q3C.2_B")),
   ("Nó nối bức tranh với thế giới thật", "Bạn thấy bức tranh như mở ra ngoài khung, vào căn phòng của người đang xem.", q("Q3C.2_C")),
 ], fb="Điều không được vẽ đôi khi quan trọng như điều được vẽ."),
 "Q3C.2_A": Q("Nhớ lại một lần bạn quay đầu vì nghe ai gọi, cảm giác lúc ấy có giống cô gái trong tranh không?", [
   ("Có, rất giống", "Bạn nhận ra khoảnh khắc ấy trong chính mình: ngắn mà trọn vẹn sự chú ý.", None),
   ("Có, nhưng mình không bình thản như vậy", "Bạn thấy ngoài đời mình thường giật mình hơn, không bình thản như cô.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, có thể giờ nghĩ lại, bức tranh sẽ gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức chân dung hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Nếu họa sĩ vẽ luôn người cô đang nhìn vào tranh, bạn nghĩ bức tranh sẽ thay đổi thế nào?", [
   ("Mất đi bí ẩn", "Bạn thấy bức tranh sẽ mất đi bí ẩn: biết rồi thì không còn gì để tưởng tượng.", None),
   ("Thành một câu chuyện rõ ràng", "Bạn thấy bức tranh sẽ thành một câu chuyện rõ ràng, kể về hai người thay vì một.", None),
   ("Cô gái sẽ bớt nổi bật", "Bạn thấy cô gái sẽ bớt nổi bật, vì một nhân vật mới sẽ chia sẻ sự chú ý.", None),
 ], fb="Giữ một điều ngoài khung tranh là cách giữ sự bí ẩn cho bức tranh.", d=q("Q3C.3"),
    **trig("Người dùng hỏi cô đang nhìn ai", "C1")),
 "Q3C.2_C": Q("Nếu điều cô nhìn nằm trong căn phòng của người xem, bạn thấy mình và bức tranh liên hệ với nhau thế nào?", [
   ("Mình như ở cùng một không gian", "Bạn thấy mình như ở cùng một không gian, bức tranh như ô cửa mở vào phòng mình.", None),
   ("Mình như đứng cạnh người cô đang nhìn", "Bạn thấy mình như đứng cạnh người cô đang nhìn, gần điều quan trọng với cô.", None),
   ("Mình chưa nghĩ ra", "Câu hỏi này không dễ, mình cứ giữ lại; bạn thử nhìn lại hướng mắt cô khi đi tiếp nhé.", None),
 ], fb="Một ánh nhìn ra ngoài khung là cách bức tranh mở rộng vào thế giới thật.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ý nghĩ ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã nghĩ về điều nằm ngoài khung tranh. Khi nghĩ về điều ấy, cảm nhận của bạn về bức tranh có thay đổi không?", [
   ("Bức tranh trở nên sống động hơn", "Bạn thấy bức tranh sống động hơn, như có cả trước và sau quanh khoảnh khắc ấy.", b("BRANCH_3E")),
   ("Mình tò mò hơn", "Bạn thấy mình tò mò hơn, và sự tò mò là dấu hiệu bức tranh đã chạm tới bạn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại con vật", "Bạn muốn quay lại con vật: mình cùng nhìn lại bộ lông trắng và bàn chân giơ lên trong tay cô nhé.", b("BRANCH_2B")),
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
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Biết cô là người được Công tước Milan yêu, bạn nghĩ cô đang nhìn ai trong khoảnh khắc ấy?", [
   ("Chính người ấy", "Bạn nghĩ cô đang nhìn chính người ấy, một cách đọc lãng mạn mà nhiều người cũng nghĩ tới.", S4),
   ("Một người khác", "Bạn nghĩ cô có thể đang nhìn bất kỳ ai: tranh không cho thấy người ấy, nên ta không biết chắc.", S4),
   ("Mình muốn nhìn lại gương mặt", "Bạn muốn nhìn lại gương mặt: mình cùng quay về ánh mắt và khóe môi của cô gái nhé.", b("BRANCH_2A")),
 ], fb="Biết người trong tranh giúp đoán ánh nhìn, nhưng điều ấy vẫn còn bỏ ngỏ."),
 "Q3D.2_B": Q("Con vật vừa là biểu tượng trong sạch, vừa là huy hiệu của Công tước, vừa chơi chữ với tên cô. Bạn thấy cách dùng biểu tượng ấy thế nào?", [
   ("Rất thông minh", "Bạn thấy cách dùng ấy rất thông minh: một con vật mang nhiều tầng nghĩa cùng lúc.", S4),
   ("Hơi phức tạp", "Bạn thấy hơi phức tạp, vì người xem ngày nay khó đoán ra nếu không ai giải thích.", S4),
   ("Mình muốn nhìn lại con vật", "Bạn muốn nhìn lại con vật: mình cùng quay về bộ lông trắng và cái đầu nhỏ trong tay cô nhé.", b("BRANCH_2B")),
 ], fb="Biểu tượng nhiều lớp là một trò chơi trí tuệ người thời Phục Hưng rất yêu thích."),
 "Q3D.2_C": Q("Có người tin cô đang lắng nghe một người không thấy trong tranh. Bạn thấy cách hiểu ấy hợp với những gì bạn đã nhìn không?", [
   ("Rất hợp", "Bạn đọc cô như đang lắng nghe: cái quay đầu và ánh mắt tập trung là dáng của người vừa nghe ai gọi.", S4),
   ("Chưa chắc", "Bạn chưa chắc: ánh mắt sáng và tập trung kia có thể là của người đang nhìn hơn là đang nghe.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Đối chiếu một cách hiểu với điều mình thấy là cách đọc tranh tỉnh táo."),
 "Q3D.2_D": Q("Một bức tranh nhỏ trên tấm gỗ mỏng, còn in dấu vân tay họa sĩ. Bạn thấy chi tiết vân tay ấy thế nào?", [
   ("Rất xúc động", "Bạn thấy xúc động, như người vẽ vẫn còn để lại dấu vết của mình trên tranh.", S4),
   ("Thú vị về kỹ thuật", "Bạn thấy thú vị về cách làm: người vẽ dùng cả đầu ngón tay để làm mềm lớp màu.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Những dấu vết nhỏ của người vẽ làm bức tranh trở nên con người hơn."),
 "Q3D.2_E": Q("Nền đen ngày nay không phải màu gốc. Bạn có muốn tưởng tượng lại bức tranh với nền xám xanh không?", [
   ("Có", "Bạn muốn tưởng tượng lại: mình cùng lùi lại nhìn ánh sáng và nền tranh phía sau cô gái nhé.", b("BRANCH_2E")),
   ("Mình thích nền đen hơn", "Bạn thích nền đen hơn, vì nó đã thành một phần quen thuộc của bức tranh.", S4),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một bức tranh hôm nay là kết quả của cả người vẽ lẫn những người đến sau."),
 "Q3D.2_F": Q("Trang phục được vẽ đơn giản hơn thực tế để không rối mắt. Bạn thấy lựa chọn ấy thế nào?", [
   ("Khôn ngoan", "Bạn thấy đó là lựa chọn khôn ngoan, giữ ánh nhìn vào gương mặt và con vật.", S4),
   ("Đáng tiếc", "Bạn thấy đáng tiếc: bạn muốn thấy trang phục đúng như người thời ấy thật sự mặc.", S4),
   ("Mình muốn nhìn lại trang phục", "Bạn muốn nhìn lại trang phục, mình cùng quay lại áo và trang sức nhé.", b("BRANCH_2D")),
 ], fb="Họa sĩ đôi khi sửa thực tế để bức tranh nói rõ hơn."),
 "Q3D.2_G": Q("Bức tranh từng bị chiếm đoạt trong chiến tranh rồi được trả về. Biết câu chuyện ấy, bạn nhìn bức tranh có khác không?", [
   ("Quý giá hơn", "Bạn thấy bức tranh quý giá hơn: một tấm gỗ nhỏ đã đi qua chiến tranh mà vẫn còn nguyên vẹn.", S4),
   ("Mình hiểu vì sao nó là quốc bảo", "Bạn hiểu vì sao bức tranh được trân trọng như quốc bảo, vì nó mang theo ký ức của cả một đất nước.", S4),
   ("Không khác nhiều", "Bạn vẫn nhìn bức tranh như trước, vì điều nó nói không phụ thuộc vào những gì nó đã trải qua.", S4),
 ], fb="Hành trình của một bức tranh cũng là một phần câu chuyện của nó."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một nhân vật khác trong tranh để bắt đầu nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một nhân vật khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt con vật", "Bạn nhìn từ con vật: cô gái là người che chở, còn thế giới ngoài kia thật lạ.", None),
   ("Qua mắt người cô đang nhìn", "Bạn nhìn từ người cô đang nhìn: chính mình là người khiến cô quay đầu và khẽ mỉm cười.", None),
   ("Qua mắt họa sĩ", "Bạn nhìn qua mắt người vẽ: đây là một khoảnh khắc mình muốn giữ lại.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác khi đứng trước ánh mắt quay đi ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã dừng lâu ở gương mặt quay đi, nơi ánh mắt hướng ra ngoài khung tranh.",
  "Bạn nhớ con vật trắng: bộ lông sáng, cái đầu nhỏ quay cùng hướng với cô, bàn chân giơ lên.",
  "Bạn đã để ý bàn tay vẽ kỹ từng khớp, một chi tiết nhiều người lướt qua.",
  "Bạn đã nhìn trang phục và trang sức, những nét nhỏ kể về cả một thời.",
  "Bạn nhớ cách người và vật được xếp thành một vòng xoắn, như con mắt của họa sĩ.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
