"""Kịch bản Socratic: Thánh Gia (Tondo Doni) của Michelangelo. Chạy: python content/paintings/doni-tondo/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Doni Tondo"
BRIEF = {
 "title_vi": "Thánh Gia (Tondo Doni)", "artist_vi": "Michelangelo", "painting_type": "figure",
 "figure_terms": "Đức Mẹ, Chúa Hài Đồng, thánh Giuse, cậu bé Gioan và những người phía sau",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đức Mẹ Maria", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "maria", "người mẹ", "áo hồng", "khăn xanh", "ngồi trên cỏ", "cánh tay", "xoay người"]},
  {"id": "BRANCH_2B", "title": "Chúa Hài Đồng và thánh Giuse", "short": "Đứa trẻ và thánh Giuse",
   "keywords": ["chúa hài đồng", "đứa trẻ", "em bé", "giuse", "ông già", "râu bạc", "trao", "đỡ"]},
  {"id": "BRANCH_2C", "title": "Cậu bé Gioan và bức tường thấp", "short": "Cậu bé Gioan",
   "keywords": ["gioan", "cậu bé", "áo da thú", "bức tường", "bờ tường", "cây nhỏ", "ngước nhìn"]},
  {"id": "BRANCH_2D", "title": "Năm thanh niên phía sau", "short": "Những người phía sau",
   "keywords": ["khỏa thân", "thanh niên", "phía sau", "năm người", "gờ đá", "dãy núi", "hậu cảnh"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "sức mạnh, sự gắn bó và chuyển động trong một gia đình"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem gần như ngồi ngang mặt cỏ, nhìn lên gia đình Thánh"},
                 "BRANCH_3C": {"title": "Ba lớp không gian", "focus": "gia đình phía trước, Gioan ở giữa, những người khỏa thân phía sau"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "uffizi", "michelangelo", "duy nhất"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu",
   "content": "Tondo Doni (còn gọi là Đức Mẹ Doni) là bức tranh vẽ trên gỗ duy nhất đã hoàn thành của Michelangelo thời chín muồi còn lại tới nay. Ông vẽ xong trước khi bắt đầu trần nhà nguyện Sistine năm 1508. Tranh ở Phòng trưng bày Uffizi, Florence, và vẫn nằm trong khung gỗ gốc."},
  {"code": "C2", "topic": "Ai đặt vẽ, nhân dịp gì", "source": W, "certainty": "contested", "keywords": ["đặt vẽ", "agnolo doni", "đám cưới", "strozzi", "nhân dịp"],
   "trigger_condition": "Hỏi ai đặt vẽ, vẽ nhân dịp gì",
   "content": "Theo Giorgio Vasari, người đặt vẽ là thương gia Agnolo Doni. Có thể để mừng đám cưới của ông với Maddalena Strozzi, con gái một gia đình quyền thế, vào tháng Giêng năm 1504: huy hiệu ba vầng trăng khuyết của nhà Strozzi được chạm trên khung tranh. Cũng có ý kiến cho rằng tranh mừng sự ra đời của con gái ông, Maria, năm 1507."},
  {"code": "C3", "topic": "Hình tròn tondo", "source": W, "keywords": ["tròn", "tondo", "hình tròn", "vì sao tròn"],
   "trigger_condition": "Hỏi vì sao bức tranh hình tròn",
   "content": "Tondo trong tiếng Ý nghĩa là 'tròn'. Thời Phục Hưng, hình tròn thường gắn với những ý niệm về gia đình, nhà cửa. Trong tranh, gờ đá hình bán nguyệt sau lưng Gioan lặp lại hình tròn của khung và làm nền cho khối người đứng thẳng của gia đình Thánh."},
  {"code": "C4", "topic": "Đức Mẹ ngồi trên cỏ", "source": W, "keywords": ["đức mẹ", "ngồi trên cỏ", "mặt đất", "cơ bắp", "khỏe"],
   "trigger_condition": "Hỏi về Đức Mẹ, tư thế, vì sao trông khỏe mạnh",
   "content": "Đức Mẹ là nhân vật nổi bật nhất, chiếm phần lớn giữa tranh. Bà ngồi thẳng trên cỏ, không có đệm, có lẽ để nói về mối gắn bó của bà với mặt đất. Màu rực nhất của bức tranh nằm trên áo bà. Dáng bà khỏe, cơ bắp, có thể vì Michelangelo dùng người mẫu nam để vẽ nhân vật nữ, như ông làm ở nhà nguyện Sistine."},
  {"code": "C5", "topic": "Thánh Giuse và đứa trẻ", "source": W, "keywords": ["giuse", "trao", "đỡ", "ngai", "ai trao cho ai"],
   "trigger_condition": "Hỏi thánh Giuse ngồi ở đâu, ai trao đứa trẻ cho ai",
   "content": "Thánh Giuse ngồi cao hơn Đức Mẹ, điều khác thường trong tranh Thánh Gia. Đức Mẹ ngồi giữa hai chân ông, như được ông che chở; đôi chân lớn của ông tạo thành một kiểu ngai. Người ta vẫn tranh luận Đức Mẹ đang nhận đứa trẻ từ tay Giuse, hay đang trao đứa trẻ cho ông."},
  {"code": "C6", "topic": "Cậu bé Gioan", "source": W, "keywords": ["gioan", "cậu bé", "bổn mạng", "florence", "áo da thú"],
   "trigger_condition": "Hỏi cậu bé bên phải là ai",
   "content": "Cậu bé bên phải là Gioan Tẩy Giả, vị thánh bảo trợ của thành Florence, nên rất hay xuất hiện trong tranh Đức Mẹ và Chúa Hài Đồng ở Florence. Cậu ở khoảng giữa, giữa gia đình Thánh và nhóm người phía sau. Một dải ngang, có lẽ là bức tường thấp, tách tiền cảnh với hậu cảnh."},
  {"code": "C7", "topic": "Năm người khỏa thân phía sau", "source": W, "certainty": "contested", "keywords": ["khỏa thân", "năm người", "phía sau", "là ai", "ý nghĩa"],
   "trigger_condition": "Hỏi những người khỏa thân phía sau là ai, có ý nghĩa gì",
   "content": "Ý nghĩa của năm người khỏa thân phía sau vẫn còn được bàn cãi. Họ nhỏ hơn gia đình Thánh vì ở xa hơn, giúp tạo chiều sâu. Đức Mẹ và Giuse nhìn đứa trẻ, nhưng không ai trong năm người nhìn về phía ngài. Một cách hiểu cho rằng họ là những người chờ được rửa tội, tách khỏi gia đình Thánh bởi dải nước sau bức tường. Họ cũng được xem là tiền thân của những thanh niên khỏa thân trên trần nhà nguyện Sistine."},
  {"code": "C8", "topic": "Cách vẽ như tạc tượng", "source": W, "keywords": ["kỹ thuật", "màu", "cangiante", "điêu khắc", "đá cẩm thạch", "người phụ"],
   "trigger_condition": "Hỏi Michelangelo vẽ thế nào, về màu sắc",
   "content": "Người ta tin rằng Michelangelo tự vẽ bức này mà không có người phụ. Ông đặt những màu sáng rực cạnh nhau và chuyển màu ở chỗ tối sáng (cách gọi là cangiante), giống cách ông sẽ dùng trên trần Sistine. Nếp áo sắc nét, các nhân vật được tô khối như tạc từ đá cẩm thạch. Nhóm người phía sau được vẽ mềm, mờ hơn, còn tiền cảnh thì rõ nét. Ông dùng ít màu: trắng chì, xanh azurite, xanh đồng và vài màu khác."},
  {"code": "C9", "topic": "Những ảnh hưởng", "source": W, "certainty": "contested", "keywords": ["leonardo", "signorelli", "laocoön", "ảnh hưởng", "lấy ý"],
   "trigger_condition": "Hỏi Michelangelo lấy ý tưởng từ đâu",
   "content": "Bố cục có lẽ chịu ảnh hưởng một phần từ bản vẽ phác của Leonardo da Vinci cho bức 'Đức Mẹ, Chúa Hài Đồng và thánh Anna', mà Michelangelo xem năm 1501 khi đang tạc tượng David. Bức 'Đức Mẹ Medici' của Luca Signorelli cũng có dạng tròn, người khỏa thân phía sau và Đức Mẹ ngồi trên đất. Một số nhà nghiên cứu cho rằng dáng xoắn của người đứng sau Giuse lấy cảm hứng từ tượng cổ Laocoön, được đào lên năm 1506."},
  {"code": "C10", "topic": "Những cây cỏ trong tranh", "source": W, "certainty": "contested", "keywords": ["cây nhỏ", "cỏ ba lá", "cây cỏ", "biểu tượng"],
   "trigger_condition": "Hỏi về cây nhỏ trên bức tường, cây cỏ trong tranh",
   "content": "Cây nhỏ trước Gioan, mọc lên từ bức tường, có lẽ là cây bài hương (hyssop), biểu tượng của sự khiêm nhường của Chúa và của phép rửa. Cỏ ba lá ở tiền cảnh tượng trưng cho Chúa Ba Ngôi và sự cứu rỗi. Đây là những cách đọc biểu tượng của các nhà nghiên cứu."},
  {"code": "C11", "topic": "Khung tranh gốc", "source": W, "keywords": ["khung", "năm cái đầu", "trăng khuyết", "sư tử", "chạm khắc"],
   "trigger_condition": "Hỏi về khung tranh",
   "content": "Bức tranh vẫn nằm trong khung gỗ gốc, có thể chính Michelangelo góp ý thiết kế. Khung chạm năm cái đầu nhô hẳn ra ngoài, cùng trăng khuyết, ngôi sao, cây lá và đầu sư tử, có lẽ lấy từ huy hiệu hai nhà Doni và Strozzi; những vầng trăng được buộc bằng dải ruy băng đan vào đầu sư tử, như nói về cuộc hôn nhân của hai gia đình. (Ảnh trong ứng dụng chỉ có phần tranh tròn, không có khung.)"},
  {"code": "C12", "topic": "Món quà 'Doni'", "source": W, "certainty": "contested", "keywords": ["món quà", "doni nghĩa là", "quà tặng", "chơi chữ"],
   "trigger_condition": "Hỏi tên Doni có nghĩa gì",
   "content": "Nhà nghiên cứu Paul Barolsky cho rằng đây trước hết là một bức tranh để cầu nguyện. Trong tranh, Chúa Hài Đồng được nâng lên như một món quà; ông thấy ở đó một cách chơi chữ với tên người đặt vẽ, vì 'doni' trong tiếng Ý nghĩa là 'những món quà'."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Những người khỏa thân phía sau là ai?",
                     "Cậu bé bên phải là ai?", "Vì sao bức tranh lại tròn?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh tròn một lượt: Đức Mẹ ngồi giữa, đứa trẻ trên vai, thánh Giuse phía sau, và những người xa xa sau bức tường. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Mạnh mẽ", "Bạn cảm được sức mạnh: những thân người chắc khỏe, như được tạc từ đá.", q("Q1.1_A")),
   ("Gắn bó, yêu thương", "Bạn thấy sự gắn bó: ba người quấn vào nhau quanh một đứa trẻ.", q("Q1.1_B")),
   ("Chuyển động", "Bạn để ý chuyển động: Đức Mẹ xoay người, tay giơ cao, đứa trẻ như đang được chuyền qua.", q("Q1.1_C")),
   ("Rực rỡ", "Bạn thấy màu sắc rực rỡ: hồng, xanh lam, cam, như vừa được tô mới.", q("Q1.1_D")),
   ("Lạ lẫm", "Bạn thấy điều lạ: vì sao lại có những người khỏa thân phía sau một cảnh gia đình?", q("Q1.1_E")),
   ("Trang nghiêm", "Bạn thấy sự trang nghiêm của một bức tranh tôn giáo, cân đối trong khung tròn.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sức mạnh trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Cánh tay Đức Mẹ", "Bạn thấy sức mạnh ở cánh tay trần của Đức Mẹ, giơ cao qua vai.", b("BRANCH_2A")),
   ("Đôi chân thánh Giuse", "Bạn để ý đôi chân lớn của thánh Giuse, như một chiếc ngai đỡ cả gia đình.", b("BRANCH_2B")),
   ("Những thân người phía sau", "Bạn để ý những thân người cơ bắp của nhóm thanh niên phía sau.", b("BRANCH_2D")),
   ("Những nếp áo sắc nét", "Bạn thấy sức mạnh ở những nếp áo sắc như tạc, sáng tối rõ ràng.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm xem sức mạnh ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự gắn bó thường hiện qua cách người ta chạm vào nhau. Bạn thấy nó rõ nhất ở đâu?", [
   ("Bàn tay đỡ đứa trẻ", "Bạn thấy sự gắn bó ở những bàn tay cùng đỡ đứa trẻ.", b("BRANCH_2B")),
   ("Ánh mắt Đức Mẹ", "Bạn thấy sự gắn bó ở ánh mắt Đức Mẹ ngước lên nhìn con.", b("BRANCH_2A")),
   ("Cậu bé ngước nhìn", "Bạn để ý cậu bé bên phải ngước nhìn lên gia đình, như muốn được gần.", b("BRANCH_2C")),
   ("Khối người trong vòng tròn", "Bạn thấy ba người như một khối liền, gói gọn trong khung tròn.", b("BRANCH_2E")),
 ], fb="Mình cùng đi tìm nơi sự gắn bó ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Chuyển động trong tranh hiện ra qua dáng người. Bạn thấy nó rõ nhất ở đâu?", [
   ("Dáng xoay người", "Bạn thấy Đức Mẹ xoay nửa người, hai tay vươn về phía sau.", b("BRANCH_2A")),
   ("Bàn tay đỡ đứa trẻ", "Bạn để ý đứa trẻ như đang được chuyền qua vai mẹ, những bàn tay cùng đỡ.", b("BRANCH_2B")),
   ("Những người phía sau", "Bạn thấy những người phía sau người ngồi, người đứng, người vặn mình.", b("BRANCH_2D")),
   ("Những đường cong của khung tròn", "Bạn thấy khung tròn làm mắt mình chạy vòng quanh bức tranh.", b("BRANCH_2E")),
 ], fb="Mình cùng lần theo chuyển động ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Màu sắc rực rỡ ấy nằm ở nhiều chỗ. Bạn thấy nó rõ nhất ở chỗ nào?", [
   ("Áo hồng và khăn xanh", "Bạn để ý áo hồng và tấm khăn xanh lam rực rỡ của Đức Mẹ.", b("BRANCH_2A")),
   ("Áo cam của thánh Giuse", "Bạn để ý tấm áo cam vàng của thánh Giuse bên trái.", b("BRANCH_2B")),
   ("Những nếp áo sắc nét", "Bạn thấy màu đổi sắc ở chỗ sáng và chỗ tối trên nếp áo.", b("BRANCH_2E"), CL),
   ("Bầu trời và núi xanh", "Bạn để ý bầu trời và dãy núi xanh nhạt phía xa.", b("BRANCH_2D")),
 ], fb="Mình cùng xem những màu ấy được dùng ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Điều lạ trong tranh thường là chỗ đáng hỏi nhất. Bạn thấy lạ nhất ở đâu?", [
   ("Những người khỏa thân", "Bạn thấy lạ vì những người khỏa thân phía sau, chẳng liên quan gì đến gia đình.", b("BRANCH_2D")),
   ("Cậu bé áo da thú", "Bạn thấy lạ vì cậu bé mặc áo da thú đứng một mình sau bức tường.", b("BRANCH_2C")),
   ("Cánh tay Đức Mẹ", "Bạn thấy lạ vì Đức Mẹ có cánh tay chắc khỏe như một lực sĩ.", b("BRANCH_2A")),
   ("Đứa trẻ trên vai mẹ", "Bạn thấy lạ vì đứa trẻ đứng trên vai mẹ, không nằm trong lòng như thường thấy.", b("BRANCH_2B")),
 ], fb="Những điều lạ là lời mời nhìn kỹ hơn.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự trang nghiêm có thể đến từ cách sắp xếp. Bạn thấy nó ở đâu?", [
   ("Khối người trong vòng tròn", "Bạn thấy gia đình Thánh như một khối tháp vững chãi giữa vòng tròn.", b("BRANCH_2E")),
   ("Gương mặt thánh Giuse", "Bạn để ý gương mặt già, nghiêm trang của thánh Giuse.", b("BRANCH_2B")),
   ("Ánh mắt Đức Mẹ", "Bạn thấy Đức Mẹ nhìn con với vẻ thành kính.", b("BRANCH_2A")),
   ("Bức tường thấp", "Bạn thấy bức tường như ranh giới trang nghiêm giữa hai thế giới.", b("BRANCH_2C")),
 ], fb="Mình cùng xem sự trang nghiêm ấy được dựng lên thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Đức Mẹ", "Bạn chọn Đức Mẹ, mình cùng nhìn dáng ngồi và ánh mắt bà nhé.", b("BRANCH_2A")),
   ("Đứa trẻ và thánh Giuse", "Bạn chọn phía trên, mình cùng nhìn đứa trẻ và thánh Giuse nhé.", b("BRANCH_2B")),
   ("Cậu bé Gioan", "Bạn chọn bên phải, mình cùng nhìn cậu bé sau bức tường nhé.", b("BRANCH_2C")),
   ("Những người phía sau", "Bạn chọn hậu cảnh, mình cùng nhìn năm thanh niên và dãy núi nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn khung tròn và những mảng màu nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn Đức Mẹ ở giữa tranh nhé. Điều gì ở bà thu hút bạn đầu tiên?", [
   ("Ánh mắt Đức Mẹ", "Bạn để ý ánh mắt: bà ngẩng lên, nhìn về đứa trẻ trên vai.", q("Q2A.2_A")),
   ("Dáng xoay người", "Bạn để ý dáng xoay: thân hướng ra trước, tay vươn về phía sau.", q("Q2A.2_B")),
   ("Cánh tay Đức Mẹ", "Bạn để ý cánh tay trần chắc khỏe của bà.", q("Q2A.2_B")),
   ("Áo hồng và khăn xanh", "Bạn để ý áo hồng và tấm khăn xanh lam phủ trên chân bà.", q("Q2A.2_C")),
 ], fb="Đức Mẹ chiếm phần lớn bức tranh, và mọi đường nét đều xoay quanh bà."),
 "Q2A.2_A": Q("Mình đã phóng to gương mặt Đức Mẹ trên màn hình rồi đó: bà ngẩng lên, mắt nhìn về phía đứa trẻ, hai tay giơ cao. Ánh nhìn ấy cho bạn cảm giác gì?", [
   ("Yêu thương", "Bạn thấy tình yêu của người mẹ dõi theo con.", None),
   ("Thành kính", "Bạn thấy sự thành kính, như bà đang nhìn một điều thiêng liêng.", None),
   ("Tập trung", "Bạn thấy bà rất tập trung, như sợ đứa trẻ ngã.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn theo hướng mắt bà nhé.", None),
 ], fb="Ánh mắt của Đức Mẹ là sợi dây nối bà với đứa trẻ.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Đức Mẹ và thánh Giuse đều nhìn đứa trẻ, nhưng không ai trong số những người phía sau nhìn về phía ngài. Bạn thấy điều đó nói gì?", [
   ("Gia đình là một thế giới riêng", "Bạn thấy gia đình Thánh khép kín trong ánh nhìn của nhau.", None),
   ("Những người sau chưa biết", "Bạn nghĩ những người phía sau chưa biết điều gì đang diễn ra.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt hướng mắt của từng người nhé.", None),
 ], fb="Ai nhìn ai trong tranh là một cách đọc câu chuyện.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi những người phía sau nhìn đi đâu", "C7")),
 "Q2A.4_A": Q("Nếu phải đặt cho khoảnh khắc ấy một cái tên, bạn chọn tên nào?", [
   ("Trao con", "Bạn chọn \"trao con\", một khoảnh khắc chuyền đứa trẻ giữa hai người.", None),
   ("Ánh mắt người mẹ", "Bạn chọn \"ánh mắt người mẹ\", vì mọi thứ bắt đầu từ cái nhìn ấy.", None),
   ("Gia đình", "Bạn chọn đơn giản là \"gia đình\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho một khoảnh khắc là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn dáng Đức Mẹ: ngồi trên cỏ, chân hướng sang phải, thân xoay về sau, hai tay giơ lên qua vai. Dáng ấy cho bạn cảm giác gì?", [
   ("Mạnh mẽ", "Bạn thấy một dáng ngồi mạnh mẽ, đầy sức lực.", None),
   ("Khó, như đang gắng sức", "Bạn thấy một dáng khó, như bà đang gắng sức.", None),
   ("Uyển chuyển", "Bạn thấy dáng xoay mềm mại như một vòng xoắn.", None),
 ], fb="Dáng xoắn là một nét rất riêng của Michelangelo.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Đức Mẹ có cánh tay và bờ vai chắc khỏe như một người lực sĩ. Có ý kiến cho rằng Michelangelo dùng người mẫu nam để vẽ nhân vật nữ. Bạn thấy vẻ khỏe mạnh ấy thế nào?", [
   ("Mới lạ", "Bạn thấy một Đức Mẹ khác hẳn vẻ mảnh mai thường thấy.", None),
   ("Hợp với người mẹ", "Bạn thấy hợp: một người mẹ khỏe mạnh, che chở được con.", None),
   ("Hơi lạ mắt", "Bạn thấy hơi lạ mắt, chưa quen.", None),
 ], fb="Michelangelo trước hết là nhà điêu khắc, và ông vẽ người như tạc tượng.", d=q("Q2A.4_B"),
    **trig("Người dùng hỏi vì sao Đức Mẹ trông khỏe", "C4")),
 "Q2A.4_B": Q("Đức Mẹ ngồi thẳng trên cỏ, không có đệm hay ngai. Bạn nghĩ chi tiết ấy gợi gì?", [
   ("Sự khiêm nhường", "Bạn thấy sự khiêm nhường của một người mẹ bình dị.", None),
   ("Gắn bó với đất", "Bạn thấy bà như gắn liền với mặt đất, với đời thường.", None),
   ("Một buổi dã ngoại", "Bạn thấy cả gia đình như đang nghỉ trên bãi cỏ.", None),
 ], fb="Một chỗ ngồi cũng có thể mang ý nghĩa.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi vì sao Đức Mẹ ngồi trên cỏ", "C4")),
 "Q2A.2_C": Q("Áo hồng, khăn xanh lam của Đức Mẹ là chỗ rực rỡ nhất bức tranh. Bạn thấy màu áo ấy làm gì?", [
   ("Đặt bà ở trung tâm", "Bạn thấy màu rực làm mắt dừng ngay ở Đức Mẹ.", None),
   ("Làm bức tranh tươi sáng", "Bạn thấy màu áo làm cả bức tranh tươi sáng lên.", None),
   ("Như những phiến đá màu", "Bạn thấy nếp áo cứng và bóng như đá màu.", None),
 ], fb="Màu rực nhất thường dành cho nhân vật quan trọng nhất.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Nếu áo Đức Mẹ cũng nâu nhạt như những người phía sau, bạn nghĩ bức tranh sẽ khác đi thế nào?", [
   ("Bà sẽ chìm đi", "Bạn thấy bà sẽ chìm vào nền, mất vị trí trung tâm.", None),
   ("Bức tranh sẽ trầm hơn", "Bạn thấy bức tranh sẽ trầm và nặng hơn.", None),
   ("Không khác mấy", "Bạn thấy dáng người to và xoắn vẫn đủ giữ mắt.", None),
 ], fb="Thay đổi một mảng màu là cách hay để thấy vai trò của nó.", d=b("BRANCH_3C")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn lên phía trên: Chúa Hài Đồng và thánh Giuse nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Đứa trẻ tóc xoăn", "Bạn để ý đứa trẻ tóc xoăn đứng trên vai mẹ.", q("Q2B.2_A")),
   ("Gương mặt thánh Giuse", "Bạn để ý thánh Giuse: đầu hói, râu bạc, gương mặt hiền.", q("Q2B.2_B")),
   ("Bàn tay đỡ đứa trẻ", "Bạn để ý những bàn tay cùng đỡ đứa trẻ.", q("Q2B.2_A")),
   ("Đôi chân thánh Giuse", "Bạn để ý tấm áo cam phủ đôi chân lớn của thánh Giuse bên trái.", q("Q2B.2_C")),
 ], fb="Phía trên là nơi đứa trẻ, nhân vật quan trọng nhất, đang được trao đi."),
 "Q2B.2_A": Q("Mình đã phóng to đứa trẻ trên màn hình rồi đó: em đứng trên vai mẹ, một tay đặt lên đầu bà, thánh Giuse đỡ phía sau. Bạn nghĩ đứa trẻ đang được ai trao cho ai?", [
   ("Giuse trao cho Đức Mẹ", "Bạn thấy thánh Giuse đang trao đứa trẻ cho Đức Mẹ.", None),
   ("Đức Mẹ trao cho Giuse", "Bạn thấy Đức Mẹ đang đưa đứa trẻ lên cho thánh Giuse.", None),
   ("Cả hai cùng đỡ", "Bạn thấy cả hai cùng đỡ, không ai trao cho ai.", None),
   ("Mình không chắc", "Không chắc cũng đúng thôi, chính các nhà nghiên cứu cũng chưa thống nhất.", None),
 ], fb="Câu hỏi 'ai trao cho ai' vẫn còn được bàn đến hôm nay.", d=q("Q2B.3_A"),
    **trig("Người dùng hỏi ai trao đứa trẻ cho ai", "C5")),
 "Q2B.3_A": Q("Đứa trẻ được nâng lên cao, như một món quà. Có nhà nghiên cứu cho rằng đó là trò chơi chữ với tên Doni, nghĩa là 'những món quà'. Bạn thấy cách hiểu ấy thế nào?", [
   ("Thú vị", "Bạn thấy một trò chơi chữ thông minh và dễ thương.", None),
   ("Hơi xa", "Bạn thấy cách hiểu ấy thú vị nhưng hơi xa.", None),
   ("Mình thích nhìn đơn giản", "Bạn thích nhìn đơn giản: một gia đình đang bế con.", None),
 ], fb="Một cách hiểu là một lời mời, không phải câu trả lời cuối cùng.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi tên Doni có nghĩa gì", "C12")),
 "Q2B.4_A": Q("Bàn tay đứa trẻ đặt lên đầu mẹ. Bạn thấy cử chỉ nhỏ ấy gợi gì?", [
   ("Như một lời chúc phúc", "Bạn thấy cử chỉ ấy như một lời chúc phúc.", None),
   ("Như bám cho khỏi ngã", "Bạn thấy em đang bám vào mẹ cho khỏi ngã.", None),
   ("Sự thân thiết", "Bạn thấy sự thân thiết rất tự nhiên giữa mẹ và con.", None),
 ], fb="Một cử chỉ nhỏ có thể mang nhiều lớp nghĩa.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Bạn thử nhìn thánh Giuse: ông ngồi cao hơn Đức Mẹ, đầu hói, râu bạc, nhìn xuống đứa trẻ. Ông cho bạn cảm giác gì?", [
   ("Hiền từ", "Bạn thấy một người cha hiền từ.", None),
   ("Che chở", "Bạn thấy ông như đang che chở cả gia đình.", None),
   ("Già và mệt", "Bạn thấy một người đàn ông đã già, hơi mệt.", None),
 ], fb="Thánh Giuse thường được vẽ lùi lại phía sau, nhưng ở đây ông ngồi cao.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Thánh Giuse ngồi cao hơn Đức Mẹ, điều khác thường trong tranh Thánh Gia, và Đức Mẹ ngồi giữa hai chân ông. Bạn thấy sắp xếp ấy nói gì?", [
   ("Ông là chỗ dựa", "Bạn thấy ông như chỗ dựa vững chãi của gia đình.", None),
   ("Một gia đình gắn chặt", "Bạn thấy ba người như một khối không tách rời.", None),
   ("Mình thấy hơi lạ", "Bạn thấy lạ vì quen thấy Giuse đứng ở rìa tranh.", None),
 ], fb="Có người so đôi chân của Giuse với một chiếc ngai đỡ Đức Mẹ.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi về vị trí thánh Giuse", "C5")),
 "Q2B.2_C": Q("Tấm áo cam vàng phủ đôi chân lớn của thánh Giuse, kéo dài xuống tận góc trái. Bạn thấy mảng màu ấy làm gì?", [
   ("Làm ấm bức tranh", "Bạn thấy màu cam làm bức tranh ấm lên.", None),
   ("Cân bằng với màu xanh", "Bạn thấy màu cam bên trái cân bằng với khăn xanh của Đức Mẹ bên phải.", None),
   ("Tạo một bệ đỡ", "Bạn thấy mảng cam như một chiếc bệ đỡ cả khối người.", None),
 ], fb="Những mảng màu lớn giữ thăng bằng cho cả bức tranh.", d=q("Q2B.3_C")),
 "Q2B.3_C": Q("Nếu bỏ thánh Giuse đi, chỉ còn Đức Mẹ và đứa trẻ, bạn nghĩ bức tranh mất đi điều gì?", [
   ("Mất chỗ dựa", "Bạn thấy Đức Mẹ sẽ mất người che chở phía sau.", None),
   ("Mất hình tháp", "Bạn thấy khối người sẽ không còn đỉnh cao, mất hình tháp.", None),
   ("Mất một gia đình", "Bạn thấy bức tranh chỉ còn mẹ và con, không còn là gia đình.", None),
 ], fb="Tưởng tượng bỏ một nhân vật là cách để hiểu vai trò của họ.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn sang bên phải, nơi có cậu bé sau bức tường thấp nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Cậu bé ngước nhìn", "Bạn để ý cậu bé ngẩng mặt, nhìn lên gia đình.", q("Q2C.2_A")),
   ("Áo da thú", "Bạn để ý tấm áo da thú khoác trên vai cậu.", q("Q2C.2_A")),
   ("Bức tường thấp", "Bạn để ý dải tường xám chạy ngang tranh.", q("Q2C.2_B")),
   ("Cây nhỏ trên tường", "Bạn để ý một cây nhỏ xíu mọc lên từ bức tường.", q("Q2C.2_C")),
 ], fb="Cậu bé ở đúng ranh giới giữa gia đình Thánh và thế giới phía sau."),
 "Q2C.2_A": Q("Mình đã phóng to cậu bé trên màn hình rồi đó: tóc xoăn, mặc áo da thú, ngước mắt nhìn lên gia đình. Bạn đoán cậu là ai?", [
   ("Một người trong gia đình", "Bạn đoán cậu là người thân của gia đình ấy.", None),
   ("Một vị thánh nhỏ", "Bạn đoán cậu là một vị thánh lúc còn nhỏ.", None),
   ("Một cậu bé chăn cừu", "Bạn đoán cậu là một cậu bé nhà quê đứng xem.", None),
   ("Mình không chắc", "Không sao, mình kể thêm ở câu sau nhé.", None),
 ], fb="Tấm áo da thú là manh mối quan trọng.", d=q("Q2C.3_A"),
    **trig("Người dùng hỏi cậu bé là ai", "C6")),
 "Q2C.3_A": Q("Cậu bé là Gioan Tẩy Giả, vị thánh bảo trợ của Florence; người ở Florence nhìn là nhận ra ngay. Biết vậy, bạn thấy cậu đứng ở vị trí ấy thế nào?", [
   ("Như người của thành phố", "Bạn thấy cậu như đại diện cho Florence đứng nhìn gia đình Thánh.", None),
   ("Như một người chứng kiến", "Bạn thấy cậu như người chứng kiến, đứng ngoài mà gần.", None),
   ("Như cầu nối", "Bạn thấy cậu nối gia đình phía trước với những người phía sau.", None),
 ], fb="Một vị thánh quen thuộc giúp người xem thời ấy thấy bức tranh gần mình.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Cậu bé đứng sau bức tường, thấp hơn và nhỏ hơn gia đình Thánh. Bạn thấy khoảng cách ấy tạo cảm giác gì?", [
   ("Ngưỡng mộ từ xa", "Bạn thấy cậu ngưỡng mộ gia đình từ một khoảng cách.", None),
   ("Muốn lại gần", "Bạn thấy cậu như muốn bước qua bức tường.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so kích thước cậu với Đức Mẹ nhé.", None),
 ], fb="Khoảng cách giữa các nhân vật cũng là một phần câu chuyện.", d=b("BRANCH_3C")),
 "Q2C.2_B": Q("Một dải tường thấp màu xám chạy ngang bức tranh, ngay sau gia đình Thánh. Bạn thấy nó làm gì?", [
   ("Chia trước và sau", "Bạn thấy bức tường tách gia đình với thế giới phía sau.", None),
   ("Như một sân khấu", "Bạn thấy bức tường như mép sân khấu cho gia đình Thánh.", None),
   ("Tạo đường ngang", "Bạn thấy một đường ngang giữ thăng bằng cho khối người đứng thẳng.", None),
 ], fb="Một đường ngang đơn giản có thể chia hai thế giới.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về bức tường", "C6")),
 "Q2C.3_B": Q("Nếu không có bức tường ấy, gia đình Thánh và những người phía sau ở chung một bãi cỏ, bạn nghĩ bức tranh sẽ khác đi ra sao?", [
   ("Lẫn lộn hơn", "Bạn thấy hai nhóm sẽ lẫn vào nhau, khó đọc hơn.", None),
   ("Gần gũi hơn", "Bạn thấy mọi người sẽ gần nhau hơn, bớt xa cách.", None),
   ("Mất ý nghĩa", "Bạn thấy bức tường có thể mang một ý nghĩa, bỏ đi sẽ mất.", None),
 ], fb="Tưởng tượng bỏ một ranh giới là cách hiểu ranh giới ấy.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Trên bức tường, trước mặt cậu bé, có một cây nhỏ xíu mọc lên. Bạn nghĩ vì sao họa sĩ vẽ nó?", [
   ("Có ý nghĩa riêng", "Bạn nghĩ cây nhỏ ấy mang một biểu tượng nào đó.", None),
   ("Cho thật hơn", "Bạn nghĩ đó là chi tiết cho khung cảnh thật hơn.", None),
   ("Mình không nhìn thấy nó", "Không sao, cây rất nhỏ; bạn thử nhìn mép tường bên phải nhé.", None),
 ], fb="Có người cho rằng đó là cây bài hương, biểu tượng của sự khiêm nhường và phép rửa.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi về cây nhỏ trên tường", "C10")),
 "Q2C.3_C": Q("Ở tiền cảnh cũng có cỏ ba lá, được hiểu là biểu tượng của Chúa Ba Ngôi. Bạn thấy những cây cỏ nhỏ ấy thêm gì cho bức tranh?", [
   ("Thêm lớp nghĩa", "Bạn thấy cây cỏ thêm một lớp nghĩa cho người biết đọc.", None),
   ("Thêm sự sống", "Bạn thấy cây cỏ làm khung cảnh sống động hơn.", None),
   ("Mình không để ý", "Bạn thấy chúng quá nhỏ, mình chú ý người hơn.", None),
 ], fb="Những biểu tượng nhỏ là cách người xưa 'viết' trong tranh.", d=b("BRANCH_3A")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn ra phía sau bức tường, nơi có năm thanh niên khỏa thân nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Nhóm thanh niên bên phải", "Bạn để ý nhóm ba người bên phải, ngồi tựa trên gờ đá.", q("Q2D.2_A")),
   ("Hai người bên trái", "Bạn để ý hai người bên trái, tựa vào nhau.", q("Q2D.2_B")),
   ("Gờ đá hình vòng cung", "Bạn để ý gờ đá cong phía sau, nơi họ ngồi tựa.", q("Q2D.2_C")),
   ("Dãy núi xanh phía xa", "Bạn để ý dãy núi xanh nhạt ở đường chân trời.", q("Q2D.2_C")),
 ], fb="Những người phía sau là phần bí ẩn nhất của bức tranh."),
 "Q2D.2_A": Q("Mình đã phóng to nhóm thanh niên bên phải trên màn hình rồi đó: họ ngồi, đứng tựa vào gờ đá, một người kéo tấm vải. Họ cho bạn cảm giác gì?", [
   ("Thản nhiên", "Bạn thấy họ thản nhiên, như không biết có gia đình Thánh phía trước.", None),
   ("Như tượng cổ", "Bạn thấy họ giống những bức tượng Hy Lạp cổ.", None),
   ("Như đang chờ", "Bạn thấy họ như đang chờ một điều gì đó.", None),
   ("Mình không chắc", "Không chắc cũng không sao, ý nghĩa của họ vẫn còn được bàn cãi.", None),
 ], fb="Không ai trong năm người nhìn về phía đứa trẻ.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Có nhà nghiên cứu cho rằng họ là những người chờ được rửa tội, tách khỏi gia đình Thánh bởi bức tường. Bạn thấy cách hiểu ấy thế nào?", [
   ("Hợp lý", "Bạn thấy hợp lý, nhất là khi cậu bé Gioan, người làm phép rửa, đứng ngay giữa.", None),
   ("Chưa thuyết phục", "Bạn thấy chưa thuyết phục, còn nhiều cách hiểu khác.", None),
   ("Mình nghĩ họ chỉ để vẽ cho đẹp", "Bạn nghĩ Michelangelo chỉ thích vẽ thân người, và cách nghĩ ấy cũng có lý.", None),
 ], fb="Năm người phía sau là câu đố chưa có lời giải chung.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi những người khỏa thân là ai", "C7")),
 "Q2D.4_A": Q("Những thân người phía sau được xem là bản phác đầu tiên cho những thanh niên trên trần nhà nguyện Sistine, vẽ vài năm sau. Bạn thấy điều đó thú vị không?", [
   ("Rất thú vị", "Bạn thấy thú vị khi nhìn thấy ý tưởng của một công trình lớn từ sớm.", None),
   ("Mình muốn so sánh", "Bạn muốn xem trần Sistine để so sánh.", None),
   ("Mình quan tâm bức này hơn", "Bạn quan tâm chính bức tranh này hơn.", None),
 ], fb="Một bức tranh nhỏ có thể chứa mầm của một công trình lớn.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bạn thử nhìn hai người bên trái: một người tựa lên vai người kia. Họ cho bạn cảm giác gì?", [
   ("Thân thiết", "Bạn thấy hai người thân thiết, dựa vào nhau.", None),
   ("Mờ ảo", "Bạn thấy họ được vẽ mờ, như ở rất xa.", None),
   ("Lạc lõng", "Bạn thấy họ lạc lõng ở góc tranh.", None),
 ], fb="Những người phía sau được vẽ mềm và mờ hơn tiền cảnh.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Những người phía sau nhỏ và mờ hơn hẳn gia đình Thánh. Bạn thấy cách vẽ ấy giúp gì cho bức tranh?", [
   ("Tạo chiều sâu", "Bạn thấy nhỏ và mờ đi làm hậu cảnh lùi xa.", None),
   ("Làm gia đình nổi bật", "Bạn thấy tiền cảnh rõ nét làm gia đình Thánh nổi bật.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so độ rõ của nếp áo Đức Mẹ với thân người phía sau nhé.", None),
 ], fb="Rõ ở gần, mờ ở xa là cách Michelangelo tạo không gian sâu.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cách vẽ tiền cảnh và hậu cảnh", "C8")),
 "Q2D.2_C": Q("Phía sau nữa là một gờ đá cong và dãy núi xanh nhạt. Bạn thấy chúng thế nào?", [
   ("Như một sân khấu cổ", "Bạn thấy gờ đá cong như một khán đài cổ.", None),
   ("Xa xôi, yên tĩnh", "Bạn thấy dãy núi xanh nhạt xa xôi và yên tĩnh.", None),
   ("Lặp lại khung tròn", "Bạn thấy đường cong của gờ đá lặp lại hình tròn của khung.", None),
 ], fb="Gờ đá cong là tiếng vọng của hình tròn bức tranh.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi về gờ đá cong", "C3")),
 "Q2D.3_C": Q("Dãy núi phía xa có màu xanh nhạt, mờ dần. Bạn thấy màu ấy giúp gì?", [
   ("Cho thấy rất xa", "Bạn thấy màu xanh nhạt làm núi như ở rất xa.", None),
   ("Làm bức tranh thoáng", "Bạn thấy bầu trời và núi làm bức tranh thoáng đãng.", None),
   ("Cân bằng màu áo", "Bạn thấy màu xanh nhạt hợp với khăn xanh của Đức Mẹ.", None),
 ], fb="Xa thì nhạt và xanh dần: một cách tạo chiều sâu quen thuộc.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy hình gì nổi rõ nhất?", [
   ("Vòng tròn của khung", "Bạn thấy vòng tròn: mắt chạy quanh mép tranh.", None),
   ("Hình tháp của gia đình", "Bạn thấy ba người xếp thành một khối tháp, đỉnh là đứa trẻ.", None),
   ("Đường ngang của bức tường", "Bạn thấy đường ngang của bức tường chia đôi tranh.", None),
   ("Mình không chắc", "Không sao, bạn thử vẽ một đường từ chân Đức Mẹ lên tới đứa trẻ nhé.", None),
 ], fb="Bố cục của bức tranh kết hợp vòng tròn, tháp và đường ngang.", d=q("Q2E.2")),
 "Q2E.2": Q("Gia đình Thánh xếp thành một khối tháp đứng thẳng giữa vòng tròn. Bạn thấy khối ấy tạo cảm giác gì?", [
   ("Vững chãi", "Bạn thấy một khối vững chãi như tượng đài.", None),
   ("Hướng lên", "Bạn thấy mọi thứ hướng lên phía đứa trẻ.", None),
   ("Chật chội", "Bạn thấy ba người như bị ép trong vòng tròn.", None),
 ], fb="Khối tháp là bố cục yêu thích của tranh Phục Hưng.", d=q("Q2E.5"),
    **trig("Người dùng hỏi bố cục lấy ý từ đâu", "C9")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy tưởng tượng bức tranh này hình chữ nhật. Bạn nghĩ cảm giác sẽ thay đổi thế nào?", [
   ("Mất sự trọn vẹn", "Bạn thấy hình tròn cho cảm giác trọn vẹn, như một gia đình.", None),
   ("Bớt chuyển động", "Bạn thấy hình tròn làm các dáng xoắn mạnh hơn.", None),
   ("Không khác mấy", "Bạn thấy nhân vật vẫn là chính, khung chỉ là phụ.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại mép tròn quanh đầu thánh Giuse nhé.", None),
 ], fb="Thời Phục Hưng, tranh tròn thường gắn với ý niệm gia đình, nhà cửa.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi vì sao bức tranh tròn", "C3")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Áo hồng của Đức Mẹ", "Bạn thấy áo hồng sáng bừng ở giữa tranh.", q("Q2E.3_A")),
   ("Khăn xanh lam", "Bạn thấy tấm khăn xanh lam sáng lóa ở những nếp gấp.", q("Q2E.3_A")),
   ("Bầu trời phía sau", "Bạn thấy bầu trời nhạt sáng phía sau những người xa.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng làm nổi khối những thân người như đá.", _light_entry=True),
 "Q2E.3_A": Q("Trên nếp áo, chỗ sáng gần như trắng, chỗ tối đậm hẳn, cạnh nếp gấp sắc như đá. Bạn thấy cách vẽ ấy tạo cảm giác gì?", [
   ("Như tượng tạc", "Bạn thấy nhân vật như được tạc từ đá cẩm thạch.", None),
   ("Cứng và bóng", "Bạn thấy vải cứng và bóng như lụa dày.", None),
   ("Rất rõ ràng", "Bạn thấy mọi khối đều rõ ràng, không có chỗ mờ.", None),
 ], fb="Michelangelo là nhà điêu khắc, và ông vẽ như đang tạc tượng.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về cách vẽ, kỹ thuật", "C8")),
 "Q2E.3_B": Q("Hồng, xanh lam, cam vàng, xanh lá đặt sát cạnh nhau. Bạn thấy những màu ấy làm gì?", [
   ("Làm bức tranh rực rỡ", "Bạn thấy bức tranh rực rỡ như một khung kính màu.", None),
   ("Tách các nhân vật", "Bạn thấy mỗi màu giúp tách một người ra khỏi người kia.", None),
   ("Hơi chói", "Bạn thấy các màu đặt cạnh nhau hơi chói mắt.", None),
 ], fb="Cách đặt màu sáng rực cạnh nhau báo trước trần nhà nguyện Sistine.", d=q("Q2E.4"),
    **trig("Người dùng hỏi về màu sắc", "C8")),
 "Q2E.3_C": Q("Bạn thử so tiền cảnh rõ nét với hậu cảnh mềm, mờ. Bạn thấy hai lớp ấy tạo cảm giác gì?", [
   ("Gần và xa", "Bạn thấy gia đình rất gần, những người phía sau rất xa.", None),
   ("Thật và mơ", "Bạn thấy tiền cảnh như thật, hậu cảnh như giấc mơ.", None),
   ("Mình chưa để ý", "Không sao, bạn thử nhìn lần lượt Đức Mẹ rồi người phía sau nhé.", None),
 ], fb="Độ rõ khác nhau giữa các lớp là một cách vẽ chiều sâu.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to cuốn sách trên đùi Đức Mẹ trên màn hình rồi đó: một cuốn sách đóng, gáy đỏ, nằm trên tấm vải xanh lá. Bạn nghĩ cuốn sách thêm gì cho bức tranh?", [
   ("Bà vừa đọc xong", "Bạn nghĩ Đức Mẹ vừa gấp sách lại để đón con.", None),
   ("Một ý nghĩa thiêng liêng", "Bạn nghĩ cuốn sách có thể là sách thánh.", None),
   ("Thêm màu sắc", "Bạn thấy gáy đỏ và vải xanh lá thêm điểm màu.", None),
   ("Mình không nhìn thấy nó", "Không sao, cuốn sách khá nhỏ; bạn thử nhìn bên phải đùi Đức Mẹ nhé.", None),
 ], fb="Một đồ vật nhỏ có thể gợi điều vừa xảy ra trước khoảnh khắc trong tranh.", d=b("BRANCH_3B")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đức Mẹ ngẩng lên, thánh Giuse nhìn xuống, đứa trẻ ở giữa. Bạn thấy ba ánh mắt ấy nối nhau thế nào?",
   "Nếu Đức Mẹ ôm con trong lòng thay vì trao qua vai, bạn nghĩ bức tranh mất đi điều gì?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2D"], "questions": [
   "Đức Mẹ áo rực rỡ, những người phía sau khỏa thân và mờ. Bạn thấy hai thế giới ấy khác nhau thế nào?",
   "Nếu những người phía sau quay ra nhìn đứa trẻ, bạn nghĩ cảm giác bức tranh sẽ đổi ra sao?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Cậu bé Gioan đứng giữa gia đình và những người phía sau. Bạn thấy cậu làm cầu nối thế nào?",
   "Nếu bỏ cậu bé đi, bạn nghĩ hai nhóm người còn liên hệ với nhau không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Đứa trẻ ở đỉnh khối tháp, ngay sát mép tròn. Bạn thấy vị trí ấy nói gì về vai trò của em?",
   "Nếu đứa trẻ ở dưới thấp, trong lòng mẹ, bạn nghĩ khối tháp còn đứng vững không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Bức tường ngang và gờ đá cong cùng chia không gian. Bạn thấy chúng giữ trật tự cho bức tranh thế nào?",
   "Nếu không có đường ngang ấy, bạn nghĩ mắt mình sẽ đi khắp bức tranh ra sao?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Áo Đức Mẹ là chỗ rực và sáng nhất. Bạn thấy màu sắc và dáng xoắn của bà cùng làm gì?",
   "Nếu tô cả bức tranh bằng màu nâu nhạt như hậu cảnh, bạn nghĩ nó còn sức sống không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Mạnh mẽ", "Bạn thấy sức mạnh: thân người như tượng, dáng xoắn, màu rực.", q("Q3A.2_A")),
   ("Yêu thương, gắn bó", "Bạn thấy một gia đình quấn quýt quanh đứa trẻ.", q("Q3A.2_B")),
   ("Thiêng liêng", "Bạn thấy sự thiêng liêng của một cảnh Thánh Gia.", q("Q3A.2_C")),
   ("Bí ẩn", "Bạn thấy sự bí ẩn: những người phía sau, cây nhỏ, cuốn sách.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: ấm áp phía trước, xa lạ phía sau.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sức mạnh hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở thân người", "Bạn thấy sức mạnh ở những thân người chắc khỏe.", None),
   ("Ở dáng xoắn", "Bạn thấy sức mạnh ở dáng xoay của Đức Mẹ.", None),
   ("Ở màu sắc", "Bạn thấy sức mạnh ở những màu rực đặt sát nhau.", None),
 ], fb="Sức mạnh là dấu ấn riêng của Michelangelo.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự gắn bó ấy làm bạn cảm thấy thế nào?", [
   ("Ấm áp", "Bạn thấy ấm áp như nhìn một gia đình thật.", None),
   ("Nhớ gia đình mình", "Bạn nhớ đến gia đình của mình.", None),
   ("Xúc động", "Bạn thấy xúc động trước tình cha mẹ dành cho con.", None),
 ], fb="Một cảnh gia đình thiêng liêng vẫn có thể rất đời thường.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự gắn bó rõ hơn. Đó là chi tiết nào?", [
   ("Bàn tay đỡ đứa trẻ", "Bạn chọn những bàn tay cùng đỡ đứa trẻ.", q("Q3A.4")),
   ("Ánh mắt Đức Mẹ", "Bạn chọn ánh mắt người mẹ nhìn con.", q("Q3A.4")),
   ("Khối người liền nhau", "Bạn chọn khối người liền nhau; mình cùng nghĩ thêm về ba lớp không gian nhé.", b("BRANCH_3C")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự thiêng liêng hiện ra ở đâu, theo bạn?", [
   ("Ở đứa trẻ được nâng cao", "Bạn thấy đứa trẻ được nâng lên như một món quà thiêng.", None),
   ("Ở ánh mắt thành kính", "Bạn thấy sự thiêng liêng trong ánh mắt Đức Mẹ.", None),
   ("Ở bức tường ngăn cách", "Bạn thấy bức tường như ranh giới giữa thiêng và đời.", None),
 ], fb="Sự thiêng liêng trong tranh này rất gần với đời sống.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Điều bí ẩn nhất với bạn là gì?", [
   ("Những người phía sau", "Bạn thấy bí ẩn nhất là năm người khỏa thân phía sau.", None),
   ("Ai trao cho ai", "Bạn thấy bí ẩn là đứa trẻ đang được ai trao cho ai.", None),
   ("Những biểu tượng nhỏ", "Bạn thấy bí ẩn ở cây nhỏ, cỏ ba lá, cuốn sách.", None),
 ], fb="Bí ẩn là lý do người ta vẫn bàn về bức tranh này.", d=q("Q3A.4"),
    **trig("Người dùng hỏi về ý nghĩa những người phía sau", "C7")),
 "Q3A.2_E": Q("Nếu đi từ gia đình phía trước ra phía sau, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ ấm sang lạnh", "Bạn thấy cảm xúc đi từ ấm áp sang xa lạ.", None),
   ("Từ thiêng sang đời", "Bạn thấy từ cảnh thiêng liêng sang những con người bình thường.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ Đức Mẹ ra tới dãy núi một lần nữa nhé.", None),
 ], fb="Đọc cảm xúc theo lớp không gian là đọc bức tranh như một hành trình.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay lại giữa tranh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đang đứng trước gia đình Thánh.", b("BRANCH_3B")),
   ("Ba lớp không gian", "Bạn chọn nhìn gia đình, cậu bé và những người phía sau cùng lúc.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh có thể giữ lại một khoảnh khắc, cũng có thể giữ lại một niềm tin. Theo bạn, bức tranh này đang giữ lại điều gì?", [
   ("Một khoảnh khắc gia đình", "Bạn thấy bức tranh giữ lại khoảnh khắc trao con giữa cha mẹ.", None),
   ("Một niềm tin", "Bạn thấy bức tranh giữ lại niềm tin tôn giáo của người đặt vẽ.", None),
   ("Một cuộc hôn nhân", "Bạn thấy bức tranh giữ lại niềm vui của một đám cưới.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể giữ lại nhiều điều cùng lúc.", None),
 ], fb="Điều một bức tranh giữ lại thường là điều người đặt vẽ muốn không bị quên.", d=q("Q3A.6"),
    **trig("Người dùng hỏi tranh vẽ nhân dịp gì", "C2")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ nhiều người sẽ thấy giống mình, vì gia đình là điều ai cũng hiểu.", None),
   ("Có lẽ khác", "Bạn nghĩ người có đạo và người không có đạo sẽ thấy khác nhau.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người thích màu, người thích dáng, người thích những bí ẩn.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Gia đình Thánh ngồi trên cỏ, rất gần mép tranh, như ngay trước mặt bạn. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như ngồi cùng trên cỏ", "Bạn thấy mình như đang ngồi cùng gia đình trên bãi cỏ.", q("Q3B.2_A")),
   ("Như nhìn lên một tượng đài", "Bạn thấy mình nhìn lên khối người như nhìn một tượng đài.", q("Q3B.2_B")),
   ("Như cậu bé Gioan", "Bạn thấy mình như cậu bé, đứng ngoài nhìn vào.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn ngồi cùng gia đình trên cỏ, bạn muốn làm gì?", [
   ("Đỡ giúp đứa trẻ", "Bạn muốn đưa tay đỡ giúp đứa trẻ.", None),
   ("Ngồi yên nhìn", "Bạn muốn ngồi yên, nhìn gia đình ấy.", None),
   ("Hỏi về những người phía sau", "Bạn muốn hỏi những người phía sau là ai.", None),
 ], fb="Đặt mình vào bức tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nhìn lên khối người như nhìn tượng đài, bạn thấy gia đình Thánh thế nào?", [
   ("Uy nghi", "Bạn thấy gia đình Thánh uy nghi, vững vàng.", None),
   ("Xa cách", "Bạn thấy họ hơi xa cách, lớn lao.", None),
   ("Vẫn gần gũi", "Bạn thấy họ vẫn gần gũi, vì đang làm một việc rất đời thường.", None),
 ], fb="Một bức tranh vẽ như tạc tượng tạo khoảng cách riêng với người xem.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Như cậu bé Gioan, đứng sau bức tường nhìn vào, bạn cảm thấy thế nào?", [
   ("Ngưỡng mộ", "Bạn thấy ngưỡng mộ gia đình ấy.", None),
   ("Muốn lại gần", "Bạn muốn bước qua bức tường lại gần.", None),
   ("Bình yên", "Bạn thấy bình yên khi nhìn họ.", None),
 ], fb="Đứng ở vị trí một nhân vật làm mình hiểu nhân vật hơn.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng thánh Giuse có thể nói một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Cẩn thận con nhé", "Bạn nghe ông nói \"cẩn thận con nhé\".", None),
   ("Đưa con cho cha", "Bạn nghe ông nói \"đưa con cho cha\".", None),
   ("Mình không đoán được", "Một ánh mắt im lặng thì khó đoán lời, có lẽ ông để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh vẽ gia đình Thánh ở xa, nhỏ như những người phía sau. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Mất sức mạnh", "Bạn thấy gia đình sẽ mất vẻ lớn lao, mạnh mẽ.", None),
   ("Thành một phong cảnh", "Bạn thấy bức tranh sẽ thành một phong cảnh có người.", None),
   ("Mình sẽ thấy xa cách", "Bạn thấy mình sẽ đứng xa, không còn gần gũi.", None),
 ], fb="Tưởng tượng một khoảng cách khác giúp thấy khoảng cách hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh có ba lớp: gia đình Thánh phía trước, cậu bé Gioan ở giữa, năm thanh niên phía sau. Bạn thấy ba lớp ấy kể câu chuyện gì?", [
   ("Từ thiêng đến đời", "Bạn đọc ra con đường từ gia đình thiêng liêng tới thế giới con người.", q("Q3C.2_A")),
   ("Trước và sau một thời đại", "Bạn đọc ra thế giới cũ phía sau và thế giới mới phía trước.", q("Q3C.2_B")),
   ("Chỉ là cách tạo chiều sâu", "Bạn thấy ba lớp chủ yếu để bức tranh có chiều sâu.", q("Q3C.2_C")),
 ], fb="Đọc nhiều lớp cùng lúc là chìa khoá của bức tranh này.",
    **trig("Người dùng hỏi về bố cục ba lớp", "C6")),
 "Q3C.2_A": Q("Nhớ lại một bức ảnh gia đình của bạn, có người đứng gần, có người ở xa. Bức tranh có giống bức ảnh ấy không?", [
   ("Có, rất giống", "Bạn nhận ra: ảnh gia đình nào cũng có người ở giữa, người ở rìa.", None),
   ("Không, khác lắm", "Bạn thấy bức tranh quá trang trọng, khác xa ảnh gia đình mình.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh hơn năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Có cách hiểu cho rằng những người khỏa thân phía sau thuộc về thế giới cổ, còn gia đình Thánh là thế giới mới. Bạn thấy cách hiểu ấy thế nào?", [
   ("Thuyết phục", "Bạn thấy bức tường như ranh giới giữa hai thời đại.", None),
   ("Có thể, nhưng chưa chắc", "Bạn thấy có lý nhưng vẫn chỉ là một cách đọc.", None),
   ("Mình thích cách hiểu khác", "Bạn thích một cách hiểu khác, và các nhà nghiên cứu cũng có rất nhiều cách.", None),
 ], fb="Các nhà nghiên cứu vẫn chưa thống nhất về năm người phía sau.", d=q("Q3C.3"),
    **trig("Người dùng hỏi những người phía sau có ý nghĩa gì", "C7")),
 "Q3C.2_C": Q("Gần to, xa nhỏ; gần rõ, xa mờ. Bạn thấy cách sắp lớp ấy giúp gì cho bức tranh tròn?", [
   ("Làm khung tròn sâu hơn", "Bạn thấy vòng tròn như một ô cửa mở vào không gian sâu.", None),
   ("Làm gia đình nổi bật", "Bạn thấy gia đình nổi hẳn lên trên nền xa.", None),
   ("Cân bằng bức tranh", "Bạn thấy các lớp giữ thăng bằng cho nhau.", None),
 ], fb="Sắp lớp là cách đưa chiều sâu vào một mặt phẳng.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh với ba lớp ấy trong đầu. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như ba lớp không gian. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi các lớp nối với nhau, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó sâu hơn", "Bạn thấy bức tranh sâu hơn, không chỉ là một gia đình.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại những người phía sau", "Bạn muốn nhìn lại những người phía sau, mình cùng quay ra sau bức tường nhé.", b("BRANCH_2D")),
 ], fb="Đọc tranh theo lớp thường làm nó đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, ai đặt vẽ?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Vì sao bức tranh tròn?", "", q("Q3D.2_B"), {"context": ["C3", "C11"]}),
   ("Ai trao đứa trẻ cho ai?", "", q("Q3D.2_C"), {"context": ["C4", "C5"]}),
   ("Cậu bé bên phải là ai?", "", q("Q3D.2_D"), {"context": ["C6"]}),
   ("Những người phía sau là ai?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Michelangelo vẽ thế nào?", "", q("Q3D.2_F"), {"context": ["C8", "C9"]}),
   ("Cây cỏ và món quà?", "", q("Q3D.2_G"), {"context": ["C10", "C12"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh có lẽ mừng đám cưới của Agnolo Doni và Maddalena Strozzi. Biết điều ấy, bạn có nhìn bức tranh khác đi không?", [
   ("Có, như một món quà cưới", "Bạn thấy bức tranh như lời chúc cho một gia đình mới.", S4),
   ("Mình tò mò về đôi vợ chồng", "Bạn tò mò về Agnolo và Maddalena, một câu hỏi đáng tìm hiểu.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững dù được vẽ nhân dịp gì.", S4),
 ], fb="Biết dịp vẽ giúp mình đoán ý người đặt vẽ."),
 "Q3D.2_B": Q("Hình tròn gắn với nhà cửa, gia đình; khung gỗ gốc còn chạm huy hiệu hai dòng họ. Bạn thấy hình tròn hợp với bức tranh không?", [
   ("Rất hợp", "Bạn thấy hình tròn hợp với một cảnh gia đình trọn vẹn.", S4),
   ("Mình muốn xem khung tranh", "Bạn muốn xem khung gỗ gốc với năm cái đầu chạm nổi.", S4),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Hình dạng một bức tranh cũng là một lựa chọn có ý nghĩa."),
 "Q3D.2_C": Q("Người ta vẫn tranh luận Đức Mẹ đang nhận hay đang trao đứa trẻ. Bạn có muốn nhìn lại những bàn tay không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đứa trẻ và thánh Giuse nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một câu hỏi không có đáp án chắc chắn vẫn đáng nhìn lại."),
 "Q3D.2_D": Q("Cậu bé là Gioan Tẩy Giả, bổn mạng của Florence. Bạn thấy chi tiết ấy làm bức tranh gần với người Florence thế nào?", [
   ("Rất gần", "Bạn thấy người Florence nhìn là nhận ra vị thánh của thành mình.", S4),
   ("Như một chữ ký của thành phố", "Bạn thấy cậu bé như dấu hiệu bức tranh thuộc về Florence.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Một vị thánh quen thuộc là cầu nối giữa bức tranh và người xem."),
 "Q3D.2_E": Q("Ý nghĩa của năm người phía sau vẫn được bàn cãi: người chờ rửa tội, thế giới cổ, hay chỉ là những thân người đẹp. Bạn có muốn nhìn lại họ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ra sau bức tường nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết thêm thông tin giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_F": Q("Michelangelo có lẽ tự vẽ không người phụ, tô người như tạc đá, và học bố cục từ một bản vẽ của Leonardo. Bạn thấy điều gì thú vị nhất?", [
   ("Vẽ như tạc tượng", "Bạn thấy thú vị khi một nhà điêu khắc cầm cọ.", None),
   ("Học từ Leonardo", "Bạn thấy thú vị khi hai bậc thầy học hỏi nhau.", None),
   ("Tự vẽ một mình", "Bạn thấy thú vị khi ông tự tay làm mọi thứ.", None),
 ], fb="Mỗi bức tranh là một cuộc trò chuyện với những bức tranh khác.", d=S4),
 "Q3D.2_G": Q("Cây bài hương, cỏ ba lá, và đứa trẻ được nâng lên như 'món quà' (doni). Bạn thấy những lớp ý nghĩa ấy thế nào?", [
   ("Thú vị", "Bạn thấy thú vị khi bức tranh có nhiều lớp nghĩa ẩn.", S4),
   ("Hơi khó tin", "Bạn thấy một số cách đọc hơi xa.", S4),
   ("Mình thích nhìn bằng mắt hơn", "Bạn thích những gì mắt thấy hơn những ý nghĩa ẩn.", S4),
 ], fb="Biểu tượng là một cách đọc, không phải cách duy nhất."),
 "Q3D.F": Q("Mình cùng bạn tìm hiểu thêm nhé. Bạn muốn biết điều gì về bức tranh? Hãy nhập câu hỏi của bạn.",
   fb="Mình sẽ trả lời dựa trên những gì đã biết về bức tranh.", d=q("Q3D.1")),
}

B3E = {
 "Q3E.1": Q("Bạn đã có một cách hiểu của riêng mình về bức tranh. Bạn có muốn thử nhìn nó theo một hướng khác không?", [
   ("Có", "Bạn muốn thử hướng mới: mình cùng chọn một người khác trong tranh để nhìn lại nhé.", q("Q3E.2_A")),
   ("Mình muốn giữ cách hiểu hiện tại", "Bạn giữ cách hiểu hiện tại, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Kiểm tra xem cách hiểu của mình có cơ sở không", "Bạn muốn kiểm tra cách hiểu của mình, mình cùng xem nó dựa vào những chi tiết nào nhé.", q("Q3E.2_C")),
 ], fb="Thử một góc nhìn khác không có nghĩa là bỏ cách nhìn của mình."),
 "Q3E.2_A": Q("Đổi góc nhìn đôi khi chỉ cần bắt đầu từ một người khác. Bạn muốn thử nhìn lại bức tranh qua mắt ai?", [
   ("Qua mắt thánh Giuse", "Bạn nhìn từ thánh Giuse: lo lắng, che chở, ngồi phía sau.", None),
   ("Qua mắt cậu bé Gioan", "Bạn nhìn từ cậu bé: đứng ngoài bức tường, ngưỡng mộ.", None),
   ("Qua mắt một người phía sau", "Bạn nhìn từ một thanh niên phía sau: không biết điều gì đang xảy ra.", None),
   ("Qua mắt vợ chồng Doni", "Bạn nhìn từ người đặt vẽ: một lời chúc cho gia đình mình.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một bức tranh khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước một gia đình quấn quýt ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Đức Mẹ xoay người, ngẩng lên nhìn đứa trẻ trên vai.",
  "Bạn đã tự hỏi đứa trẻ đang được ai trao cho ai, giữa Đức Mẹ và thánh Giuse.",
  "Bạn nhớ cậu bé Gioan mặc áo da thú, ngước nhìn từ sau bức tường thấp.",
  "Bạn đã để ý năm thanh niên phía sau, không ai nhìn về phía đứa trẻ.",
  "Bạn nhớ khung tròn, khối tháp và những màu áo rực như tạc từ đá.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
