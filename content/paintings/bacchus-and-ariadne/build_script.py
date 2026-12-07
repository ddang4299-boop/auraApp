"""Kịch bản Socratic: Bacchus và Ariadne (Titian). Chạy: python content/paintings/bacchus-and-ariadne/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): Bacchus and Ariadne"
BRIEF = {
 "title_vi": "Bacchus và Ariadne", "artist_vi": "Titian", "painting_type": "figure",
 "figure_terms": "thần Bacchus, Ariadne và đoàn tùy tùng",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Thần Bacchus nhảy khỏi xe", "short": "Thần Bacchus",
   "keywords": ["bacchus", "thần rượu", "áo choàng hồng", "nhảy", "cỗ xe", "vòng lá"]},
  {"id": "BRANCH_2B", "title": "Ariadne trên bờ biển", "short": "Ariadne",
   "keywords": ["ariadne", "công chúa", "áo xanh", "khăn đỏ", "con thuyền", "theseus", "giật mình"]},
  {"id": "BRANCH_2C", "title": "Đoàn tùy tùng ồn ào", "short": "Đoàn tùy tùng",
   "keywords": ["đoàn tùy tùng", "quấn rắn", "chũm chọe", "cậu bé", "thần rừng", "con báo", "con chó"]},
  {"id": "BRANCH_2D", "title": "Bầu trời và chòm sao", "short": "Bầu trời",
   "keywords": ["bầu trời", "ngôi sao", "chòm sao", "vương miện", "mây", "màu xanh"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "tình yêu sét đánh, nỗi sợ và niềm vui ồn ào"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng trên bờ biển, giữa Ariadne và đoàn người"},
                 "BRANCH_3C": {"title": "Một khoảnh khắc đổi đời", "focus": "giây phút trước khi Ariadne được biến thành chòm sao"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W, "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "ferrara", "alfonso", "raphael", "london"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, cho ai, bức tranh ở đâu",
   "content": "Titian vẽ bức tranh sơn dầu này trong những năm 1520–1523 cho Alfonso I d'Este, Công tước Ferrara, để treo trong Camerino d'Alabastro, một căn phòng riêng trong cung điện trang trí bằng tranh lấy từ văn chương cổ điển. Đơn đặt hàng ban đầu thuộc về Raphael, nhưng khi ông mất năm 1520 mới có một bản vẽ phác. Được coi là một trong những tác phẩm lớn nhất của Titian, tranh nay ở Phòng trưng bày Quốc gia London."},
  {"code": "C2", "topic": "Bộ tranh của công tước", "source": W, "keywords": ["bộ tranh", "bellini", "prado", "thần thoại", "ảnh hưởng"],
   "trigger_condition": "Hỏi bức tranh thuộc bộ nào, những bức khác ở đâu",
   "content": "Các bức chính khác trong bộ là 'Yến tiệc của các vị thần' (phần lớn do Giovanni Bellini vẽ, nay ở Washington), và hai bức của Titian 'Lễ hội ở Andros' và 'Thờ phụng Vệ Nữ' (nay ở Prado, Madrid). Đây là một trong những lần sớm nhất đề tài thần thoại cổ điển được vẽ ở khổ lớn, hùng tráng, và có ảnh hưởng mạnh tới tranh về sau."},
  {"code": "C3", "topic": "Câu chuyện Bacchus và Ariadne", "source": W, "keywords": ["câu chuyện", "naxos", "theseus", "bỏ rơi", "yêu", "chòm sao"],
   "trigger_condition": "Hỏi Ariadne là ai, chuyện gì đang xảy ra",
   "content": "Ariadne bị người yêu là Theseus bỏ lại trên đảo Naxos; con thuyền của chàng đang xa dần ở bên trái. Thần rượu Bacchus cùng đoàn tùy tùng xuất hiện từ phía phải trên cỗ xe do hai con báo kéo. Yêu nàng ngay từ cái nhìn đầu tiên, thần nhảy khỏi xe về phía nàng. Bức tranh cho thấy nỗi sợ ban đầu của Ariadne; về sau thần đưa nàng lên trời, biến thành chòm sao, chính là những ngôi sao trên đầu nàng."},
  {"code": "C4", "topic": "Hai con báo", "source": W, "certainty": "contested", "keywords": ["con báo", "báo săn", "hổ", "vườn thú", "kéo xe"],
   "trigger_condition": "Hỏi hai con vật kéo xe là con gì",
   "content": "Cỗ xe do hai con báo săn kéo, có lẽ được vẽ theo những con báo trong vườn thú của công tước; trong thơ của Ovid chúng vốn là hổ. Cũng có ý kiến cho rằng công tước yêu cầu Titian vẽ báo theo một văn bản cổ của Philostratus."},
  {"code": "C5", "topic": "Chòm sao Vương Miện Phương Bắc", "source": W, "keywords": ["ngôi sao", "chòm sao", "vương miện", "bắc miện", "trên trời"],
   "trigger_condition": "Hỏi những ngôi sao trên trời là gì",
   "content": "Trên bầu trời phía trên Ariadne là chòm sao Vương Miện Phương Bắc (Bắc Miện). Trong truyện của Ovid, Bacchus ném vương miện của Ariadne lên trời và nó hóa thành chòm sao này."},
  {"code": "C6", "topic": "Bố cục hai tam giác", "source": W, "keywords": ["bố cục", "đường chéo", "tam giác", "xanh ultramarine", "màu xanh đắt"],
   "trigger_condition": "Hỏi về bố cục, màu xanh bầu trời",
   "content": "Bố cục chia theo đường chéo thành hai tam giác. Một là bầu trời xanh, vẽ bằng màu ultramarine đắt tiền, tĩnh lặng, chỉ có đôi tình nhân đang chuyển động. Tam giác kia là một cảnh náo loạn đầy chuyển động, chủ yếu màu xanh lá và nâu."},
  {"code": "C7", "topic": "Người quấn rắn", "source": W, "keywords": ["quấn rắn", "laocoön", "tượng cổ", "catullus", "con rắn"],
   "trigger_condition": "Hỏi về người đàn ông quấn rắn",
   "content": "Người theo Bacchus đang vật lộn với rắn đôi khi được liên hệ với tượng cổ Laocoön, khi ấy mới được tìm thấy ở Rome; Titian từng phác họa bức tượng này. Nhưng người trong tranh không giao chiến sinh tử với rắn: anh chỉ quấn rắn quanh mình như một chiếc thắt lưng, đúng như thơ Catullus mô tả."},
  {"code": "C8", "topic": "Con chó và chữ ký", "source": W, "keywords": ["con chó", "chữ ký", "ticianvs", "chiếc bình", "bình vàng"],
   "trigger_condition": "Hỏi về con chó, chữ ký của Titian",
   "content": "Con chó nhỏ sủa cậu bé thần rừng là hình ảnh quen thuộc trong tranh Titian, có lẽ là chó cưng trong triều. Chiếc bình vàng khắc chữ ký của họa sĩ (TICIANVS) có thể cũng là một món đồ cổ quen thuộc với công tước trong bộ sưu tập của ông."},
  {"code": "C9", "topic": "Cậu bé thần rừng Ampelos", "source": W, "certainty": "contested", "keywords": ["cậu bé", "ampelos", "cây nho", "hoa", "thần rừng nhỏ"],
   "trigger_condition": "Hỏi cậu bé thần rừng ở giữa là ai",
   "content": "Nhà nghiên cứu Fern Luskin cho rằng cậu bé thần rừng ở giữa tranh là Ampelos ('cây nho' trong tiếng Hy Lạp), người được Bacchus yêu quý theo thơ Nonnos. Theo truyện, chỉ khi Ampelos chết và hóa thành cây nho thì Bacchus mới làm ra rượu lần đầu. Titian ban đầu vẽ hoa hải quỳ trên tóc cậu, về sau đổi thành hoa nhài."},
  {"code": "C10", "topic": "Nguồn văn chương", "source": W, "certainty": "contested", "keywords": ["catullus", "ovid", "nguồn", "thơ la mã", "edgar wind"],
   "trigger_condition": "Hỏi bức tranh lấy chuyện từ đâu",
   "content": "Titian không đọc được tiếng Latin, nhưng có bạn bè giúp ông với các văn bản cổ. Tới những năm 1940, bài thơ số 64 của Catullus được coi là nguồn chính, vì có trống lục lạc, chũm chọe và người quấn rắn. Năm 1948, Edgar Wind cho rằng nguồn là sách Fasti của Ovid, vì nó giải thích cảnh Bacchus nhảy khỏi xe, chòm sao trên trời và việc Ariadne đang thức."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Ariadne là ai, vì sao ở trên đảo?",
                     "Những ngôi sao trên trời là gì?", "Chữ ký của Titian ở đâu?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: Ariadne quay lại bên trái, thần Bacchus bay lên ở giữa, đoàn người ồn ào bên phải, bầu trời xanh rực phía trên. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Sôi động", "Bạn cảm được sự sôi động: ai cũng đang chuyển động, ồn ào.", q("Q1.1_A")),
   ("Lãng mạn", "Bạn thấy một tình yêu sét đánh.", q("Q1.1_B")),
   ("Bất ngờ", "Bạn thấy khoảnh khắc bất ngờ, như ai đó vừa xuất hiện.", q("Q1.1_C")),
   ("Rực rỡ", "Bạn thấy màu sắc rực rỡ: xanh trời, hồng, đỏ, vàng.", q("Q1.1_D")),
   ("Hỗn loạn", "Bạn thấy hơi hỗn loạn, nhiều người, nhiều thứ cùng lúc.", q("Q1.1_E")),
   ("Vui vẻ", "Bạn thấy không khí vui như một lễ hội.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Sự sôi động trong tranh đến từ nhiều thứ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Bước nhảy giữa không trung", "Bạn thấy sự sôi động ở thần Bacchus đang nhảy lên.", b("BRANCH_2A")),
   ("Người quấn rắn", "Bạn thấy đoàn người bên phải đang nhảy múa.", b("BRANCH_2C")),
   ("Áo choàng hồng bay", "Bạn thấy tấm áo choàng hồng bay phấp phới.", b("BRANCH_2A")),
   ("Đường chéo của bố cục", "Bạn thấy cả bức tranh như đổ chéo về một phía.", b("BRANCH_2E")),
 ], fb="Mình cùng tìm xem sự sôi động ấy được vẽ nên từ những gì nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự lãng mạn thường nằm ở ánh mắt hai người. Bạn thấy nó rõ nhất ở đâu?", [
   ("Ánh mắt hướng về Ariadne", "Bạn thấy Bacchus nhìn Ariadne say đắm.", b("BRANCH_2A")),
   ("Dáng quay người", "Bạn thấy Ariadne quay lại như vừa nghe gọi tên.", b("BRANCH_2B")),
   ("Tám ngôi sao", "Bạn thấy những ngôi sao như lời hứa trên trời.", b("BRANCH_2D")),
   ("Khoảng trời giữa hai người", "Bạn thấy khoảng trời xanh nối hai người.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng đi tìm nơi tình yêu ấy bắt đầu nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Sự bất ngờ thường hiện qua cử chỉ. Bạn thấy nó rõ nhất ở đâu?", [
   ("Tay giơ lên", "Bạn thấy Ariadne giơ tay như giật mình.", b("BRANCH_2B")),
   ("Bước nhảy giữa không trung", "Bạn thấy Bacchus nhảy khỏi xe chẳng kịp suy nghĩ.", b("BRANCH_2A")),
   ("Hai con báo", "Bạn thấy hai con báo ngoái nhìn như cũng ngạc nhiên.", b("BRANCH_2C")),
   ("Con thuyền phía xa", "Bạn thấy con thuyền rời đi phía xa.", b("BRANCH_2B")),
 ], fb="Mình cùng lần theo khoảnh khắc bất ngờ ấy nhé.", condition="Q1 == C"),
 "Q1.1_D": Q("Màu sắc rực rỡ ấy nằm ở đâu rõ nhất với bạn?", [
   ("Bầu trời xanh đậm", "Bạn thấy bầu trời xanh đậm rực rỡ.", b("BRANCH_2D")),
   ("Áo xanh khăn đỏ", "Bạn thấy áo xanh và khăn đỏ của Ariadne.", b("BRANCH_2B")),
   ("Áo choàng hồng bay", "Bạn thấy tấm áo choàng hồng của Bacchus.", b("BRANCH_2A")),
   ("Màu xanh và nâu bên phải", "Bạn thấy màu xanh lá, nâu sẫm của cây và đoàn người.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng xem những màu ấy được dùng ra sao nhé.", condition="Q1 == D"),
 "Q1.1_E": Q("Sự hỗn loạn hiện ra ở đâu rõ nhất, theo bạn?", [
   ("Người quấn rắn", "Bạn thấy hỗn loạn ở người quấn rắn.", b("BRANCH_2C")),
   ("Cậu bé thần rừng", "Bạn thấy cậu bé thần rừng đi giữa đám đông.", b("BRANCH_2C")),
   ("Đường chéo của bố cục", "Bạn thấy nửa phải đầy người, nửa trái thì trống.", b("BRANCH_2E")),
   ("Bước nhảy giữa không trung", "Bạn thấy thần Bacchus như mất thăng bằng.", b("BRANCH_2A")),
 ], fb="Mình cùng gỡ từng lớp của đoàn người nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Không khí lễ hội hiện ra ở đâu, theo bạn?", [
   ("Thiếu nữ gõ chũm chọe", "Bạn thấy thiếu nữ gõ chũm chọe như đang mở hội.", b("BRANCH_2C")),
   ("Vòng lá trên đầu", "Bạn thấy vòng lá trên đầu thần như ngày hội.", b("BRANCH_2A")),
   ("Bầu trời xanh đậm", "Bạn thấy bầu trời trong như một ngày đẹp.", b("BRANCH_2D")),
   ("Áo xanh khăn đỏ", "Bạn thấy Ariadne như sắp được mời vào hội.", b("BRANCH_2B")),
 ], fb="Mình cùng xem lễ hội ấy diễn ra thế nào nhé.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một phần để nhìn kỹ, bạn chọn phần nào?", [
   ("Thần Bacchus", "Bạn chọn thần Bacchus đang nhảy, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Ariadne", "Bạn chọn Ariadne bên trái, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Đoàn tùy tùng", "Bạn chọn đoàn người bên phải, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Bầu trời", "Bạn chọn bầu trời, mình cùng nhìn những ngôi sao nhé.", b("BRANCH_2D")),
   ("Bố cục và màu sắc", "Bạn chọn lùi lại, mình cùng nhìn đường chéo và màu xanh của bầu trời nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một phần nhỏ là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn thần Bacchus ở giữa tranh nhé. Điều gì ở thần thu hút bạn đầu tiên?", [
   ("Bước nhảy giữa không trung", "Bạn để ý thần đang lơ lửng, một chân rời khỏi xe.", q("Q2A.2_A")),
   ("Ánh mắt hướng về Ariadne", "Bạn để ý thần nhìn chằm chằm về phía Ariadne.", q("Q2A.2_A")),
   ("Áo choàng hồng bay", "Bạn để ý tấm áo choàng hồng bay phấp phới.", q("Q2A.2_B")),
   ("Vòng lá trên đầu", "Bạn để ý vòng lá nho trên mái tóc thần.", q("Q2A.2_C")),
 ], fb="Thần Bacchus bị bắt gặp đúng giữa bước nhảy."),
 "Q2A.2_A": Q("Mình đã phóng to thần Bacchus trên màn hình rồi đó: thần lơ lửng giữa không trung, áo choàng hồng bay, mắt hướng về Ariadne. Bước nhảy ấy cho bạn cảm giác gì?", [
   ("Vội vàng", "Bạn thấy thần vội vàng, không kịp chờ xe dừng.", None),
   ("Say mê", "Bạn thấy thần say mê đến quên hết.", None),
   ("Hơi liều", "Bạn thấy bước nhảy hơi liều lĩnh.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn chân thần đang ở đâu nhé.", None),
 ], fb="Một khoảnh khắc giữa không trung là điều rất khó vẽ.", d=q("Q2A.3_A")),
 "Q2A.3_A": Q("Thần yêu Ariadne ngay từ cái nhìn đầu tiên và nhảy khỏi xe về phía nàng. Bạn thấy tình yêu ấy thế nào?", [
   ("Lãng mạn", "Bạn thấy rất lãng mạn.", None),
   ("Vội vàng", "Bạn thấy vội vàng, như chưa kịp hiểu nhau.", None),
   ("Như trong truyện thần thoại", "Bạn thấy đúng kiểu tình yêu của các vị thần.", None),
 ], fb="Bức tranh giữ lại giây phút ngay khi tình yêu bắt đầu.", d=q("Q2A.4_A"),
    **trig("Người dùng hỏi chuyện gì đang xảy ra", "C3")),
 "Q2A.4_A": Q("Nếu thần Bacchus có thể nói một câu với Ariadne, bạn nghĩ đó sẽ là câu gì?", [
   ("Đừng sợ", "Bạn nghe thần nói \"đừng sợ\".", None),
   ("Đi cùng ta", "Bạn nghe thần nói \"đi cùng ta\".", None),
   ("Ta sẽ cho nàng cả bầu trời", "Bạn nghe thần hứa cho nàng cả bầu trời.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, câu nói có thể đến khi bạn nhìn thêm.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2A.2_B": Q("Bạn thử nhìn tấm áo choàng hồng bay phía sau thần. Bạn thấy nó làm gì cho bước nhảy?", [
   ("Cho thấy tốc độ", "Bạn thấy áo bay cho biết thần đang lao nhanh.", None),
   ("Như đôi cánh", "Bạn thấy áo choàng như đôi cánh.", None),
   ("Làm thần nổi bật", "Bạn thấy màu hồng nổi bật trên trời xanh.", None),
 ], fb="Vải bay là cách quen thuộc để vẽ chuyển động.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Nếu áo choàng rủ xuống yên lặng, bạn nghĩ bước nhảy sẽ trông thế nào?", [
   ("Đứng yên", "Bạn thấy thần như đứng yên trên không.", None),
   ("Bớt kịch tính", "Bạn thấy cảnh bớt kịch tính.", None),
   ("Không khác mấy", "Bạn thấy dáng người vẫn đủ cho thấy chuyển động.", None),
 ], fb="Thử đổi một chi tiết là cách thấy vai trò của nó.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Trên mái tóc thần là một vòng lá nho. Bạn nghĩ chi tiết ấy cho biết gì?", [
   ("Thần là thần rượu", "Bạn nghĩ lá nho cho biết đây là thần rượu.", None),
   ("Một ngày hội", "Bạn nghĩ vòng lá cho thấy một ngày hội.", None),
   ("Chỉ để trang trí", "Bạn thấy đó chỉ là đồ trang sức.", None),
 ], fb="Lá nho là dấu hiệu nhận ra thần Bacchus.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Có giả thuyết nói rượu ra đời khi một cậu bé thần rừng được Bacchus yêu quý hóa thành cây nho. Bạn thấy câu chuyện ấy thế nào?", [
   ("Buồn mà đẹp", "Bạn thấy câu chuyện buồn mà đẹp.", None),
   ("Lạ", "Bạn thấy lạ, chưa nghe bao giờ.", None),
   ("Mình muốn tìm cậu bé ấy", "Bạn muốn tìm cậu bé ấy trong tranh.", None),
 ], fb="Cậu bé thần rừng ở giữa tranh có thể chính là nhân vật ấy.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi cậu bé thần rừng là ai", "C9")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn Ariadne bên trái nhé. Điều gì ở nàng thu hút bạn đầu tiên?", [
   ("Tay giơ lên", "Bạn để ý bàn tay nàng giơ lên.", q("Q2B.2_A")),
   ("Dáng quay người", "Bạn để ý nàng quay người lại, lưng hướng ra ngoài.", q("Q2B.2_A")),
   ("Áo xanh khăn đỏ", "Bạn để ý áo xanh và chiếc khăn đỏ.", q("Q2B.2_B")),
   ("Con thuyền phía xa", "Bạn để ý con thuyền nhỏ ngoài biển.", q("Q2B.2_C")),
 ], fb="Ariadne đứng một mình ở mép tranh, giữa biển và đoàn người."),
 "Q2B.2_A": Q("Mình đã phóng to Ariadne trên màn hình rồi đó: nàng ngoái lại, tay giơ lên; phía xa sau lưng là cánh buồm nhỏ trên biển. Cử chỉ ấy cho bạn cảm giác gì?", [
   ("Sợ hãi", "Bạn thấy nàng sợ trước đoàn người lạ.", None),
   ("Ngạc nhiên", "Bạn thấy nàng ngạc nhiên.", None),
   ("Muốn tránh đi", "Bạn thấy nàng như muốn lùi lại.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn bàn tay nàng nhé.", None),
 ], fb="Tranh cho thấy nỗi sợ ban đầu của Ariadne.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Ariadne vừa bị người yêu bỏ lại trên đảo, rồi một vị thần với đoàn người ồn ào xuất hiện. Bạn hiểu cảm giác của nàng thế nào?", [
   ("Hoang mang", "Bạn thấy nàng hoang mang, chưa kịp buồn đã phải sợ.", None),
   ("Cô đơn", "Bạn thấy nàng cô đơn giữa đảo vắng.", None),
   ("Có chút hy vọng", "Bạn thấy có chút hy vọng khi có người đến.", None),
 ], fb="Một khoảnh khắc chứa cả nỗi buồn cũ và điều mới sắp tới.", d=q("Q2B.4_A"),
    **trig("Người dùng hỏi Ariadne là ai", "C3")),
 "Q2B.4_A": Q("Nếu phải đặt tên cho khoảnh khắc của Ariadne, bạn chọn tên nào?", [
   ("Ngoảnh lại", "Bạn chọn \"ngoảnh lại\".", None),
   ("Gặp gỡ", "Bạn chọn \"gặp gỡ\".", None),
   ("Bỏ lại phía sau", "Bạn chọn \"bỏ lại phía sau\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên cho khoảnh khắc là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3A")),
 "Q2B.2_B": Q("Áo xanh đậm và chiếc khăn đỏ của Ariadne nổi bật trên nền biển. Bạn thấy màu áo ấy làm gì?", [
   ("Làm nàng nổi bật", "Bạn thấy màu rực làm nàng nổi bật dù ở góc tranh.", None),
   ("Cân với Bacchus", "Bạn thấy đỏ của nàng cân với hồng của thần.", None),
   ("Như màu trời và lửa", "Bạn thấy xanh như trời, đỏ như lửa.", None),
 ], fb="Màu áo giúp Ariadne không bị lấn át bởi đoàn người.", d=q("Q2B.3_B")),
 "Q2B.3_B": Q("Ariadne đứng ở mép trái, một mình. Bạn thấy vị trí ấy tạo cảm giác gì?", [
   ("Cô độc", "Bạn thấy nàng cô độc ở rìa thế giới.", None),
   ("Như sắp bị cuốn đi", "Bạn thấy nàng như sắp bị cuốn vào đoàn người.", None),
   ("Cân bằng", "Bạn thấy nàng cân với cả đám đông bên phải.", None),
 ], fb="Một người đứng một mình có thể nặng bằng cả đám đông.", d=b("BRANCH_3B")),
 "Q2B.2_C": Q("Xa xa bên trái, một cánh buồm nhỏ trên biển. Bạn đoán đó là ai?", [
   ("Người bỏ rơi nàng", "Bạn đoán đó là người đã bỏ nàng lại.", None),
   ("Người qua đường", "Bạn đoán đó chỉ là một con thuyền.", None),
   ("Mình không nhìn thấy nó", "Không sao, cánh buồm rất nhỏ; bạn thử nhìn mặt biển sau lưng Ariadne nhé.", None),
 ], fb="Đó là con thuyền của Theseus, người đã bỏ Ariadne lại.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi con thuyền là của ai", "C3")),
 "Q2B.3_C": Q("Một bên là con thuyền rời đi, một bên là vị thần đang đến. Bạn thấy Ariadne đứng giữa hai điều ấy thế nào?", [
   ("Giữa quá khứ và tương lai", "Bạn thấy nàng đứng giữa quá khứ và tương lai.", None),
   ("Giữa buồn và vui", "Bạn thấy nàng đứng giữa nỗi buồn và niềm vui.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn lại hai phía nhé.", None),
 ], fb="Ariadne đứng đúng ở khoảnh khắc chuyển giao.", d=b("BRANCH_3C")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn đoàn tùy tùng bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người quấn rắn", "Bạn để ý người đàn ông râu rậm quấn rắn quanh mình.", q("Q2C.2_A")),
   ("Thiếu nữ gõ chũm chọe", "Bạn để ý thiếu nữ giơ chũm chọe lên.", q("Q2C.2_A")),
   ("Cậu bé thần rừng", "Bạn để ý cậu bé có chân dê đi giữa đường.", q("Q2C.2_B")),
   ("Hai con báo", "Bạn để ý hai con báo kéo xe.", q("Q2C.2_C")),
 ], fb="Đoàn tùy tùng của Bacchus là một đám rước ồn ào."),
 "Q2C.2_A": Q("Mình đã phóng to đoàn người bên phải trên màn hình rồi đó: một người đàn ông râu rậm quấn những con rắn quanh mình, sau lưng là thiếu nữ gõ chũm chọe. Bạn thấy họ đang làm gì?", [
   ("Nhảy múa", "Bạn thấy họ đang nhảy múa.", None),
   ("Vật lộn với rắn", "Bạn thấy người đàn ông đang vật lộn với rắn.", None),
   ("Đi rước", "Bạn thấy họ đang đi rước theo thần.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn những con rắn quấn thế nào nhé.", None),
 ], fb="Đây là đám rước của thần rượu, ồn ào và hoang dã.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Người quấn rắn đôi khi được so với tượng cổ Laocoön, người bị rắn siết chết. Nhưng ở đây anh chỉ quấn rắn như chiếc thắt lưng. Bạn thấy điều đó thế nào?", [
   ("Bất ngờ", "Bạn bất ngờ vì tưởng anh đang chiến đấu.", None),
   ("Hài hước", "Bạn thấy hơi hài hước.", None),
   ("Hoang dã", "Bạn thấy rất hoang dã.", None),
 ], fb="Chi tiết này khớp với thơ Catullus mô tả đoàn người của Bacchus.", d=q("Q2C.4_A"),
    **trig("Người dùng hỏi về người quấn rắn", "C7")),
 "Q2C.4_A": Q("Nếu bạn nghe được âm thanh của đoàn người, bạn nghĩ sẽ nghe thấy gì?", [
   ("Tiếng chũm chọe", "Bạn nghe tiếng chũm chọe và trống.", None),
   ("Tiếng hò reo", "Bạn nghe tiếng hò reo, ca hát.", None),
   ("Tiếng chó sủa", "Bạn nghe tiếng con chó nhỏ sủa.", None),
 ], fb="Tưởng tượng âm thanh làm bức tranh sống hơn.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Bạn thử nhìn cậu bé thần rừng có chân dê, đi giữa đường, ngước nhìn lên. Cậu cho bạn cảm giác gì?", [
   ("Ngây thơ", "Bạn thấy cậu ngây thơ giữa đám đông.", None),
   ("Tinh nghịch", "Bạn thấy cậu tinh nghịch.", None),
   ("Lạc lõng", "Bạn thấy cậu hơi lạc lõng.", None),
 ], fb="Có nhà nghiên cứu cho rằng cậu bé này là Ampelos.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi cậu bé thần rừng là ai", "C9")),
 "Q2C.3_B": Q("Một con chó nhỏ đang sủa cậu bé thần rừng. Bạn thấy chi tiết ấy thêm gì?", [
   ("Sự vui nhộn", "Bạn thấy nó thêm sự vui nhộn.", None),
   ("Sự đời thường", "Bạn thấy con chó cưng làm cảnh thần thoại gần đời thường.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn phía dưới, giữa hai con báo và cậu bé nhé.", None),
 ], fb="Con chó nhỏ là hình ảnh quen thuộc trong tranh Titian.", d=b("BRANCH_3B"),
    **trig("Người dùng hỏi về con chó", "C8")),
 "Q2C.2_C": Q("Hai con báo đốm kéo cỗ xe, ngoái nhìn sang Ariadne. Bạn thấy chúng thế nào?", [
   ("Hiền lành", "Bạn thấy chúng hiền như mèo nhà.", None),
   ("Lạ, đẹp", "Bạn thấy chúng lạ và đẹp.", None),
   ("Đáng sợ", "Bạn thấy chúng hơi đáng sợ.", None),
 ], fb="Hai con báo có lẽ được vẽ theo báo trong vườn thú của công tước.", d=q("Q2C.3_C"),
    **trig("Người dùng hỏi hai con vật kéo xe", "C4")),
 "Q2C.3_C": Q("Trong thơ cổ, xe của Bacchus do hổ kéo. Titian vẽ báo. Bạn nghĩ vì sao?", [
   ("Vì ông thấy báo thật", "Bạn nghĩ ông vẽ con vật ông thấy tận mắt.", None),
   ("Vì công tước yêu cầu", "Bạn nghĩ người đặt vẽ muốn vậy.", None),
   ("Vì báo đẹp hơn", "Bạn nghĩ báo đốm hợp với tranh hơn.", None),
 ], fb="Có thể công tước có báo trong vườn thú, hoặc yêu cầu theo một văn bản cổ.", d=b("BRANCH_3C")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn lên bầu trời nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Tám ngôi sao", "Bạn để ý tám ngôi sao nhỏ ở góc trên bên trái.", q("Q2D.2_A")),
   ("Bầu trời xanh đậm", "Bạn để ý màu xanh đậm rực rỡ.", q("Q2D.2_B")),
   ("Những đám mây trắng", "Bạn để ý những đám mây trắng bồng bềnh.", q("Q2D.2_C")),
 ], fb="Bầu trời chiếm gần nửa bức tranh, và nó không trống."),
 "Q2D.2_A": Q("Mình đã phóng to góc trời trên màn hình rồi đó: tám ngôi sao trắng xếp thành vòng trên nền xanh đậm. Bạn đoán chúng là gì?", [
   ("Một chòm sao", "Bạn đoán đó là một chòm sao.", None),
   ("Một chiếc vương miện", "Bạn thấy chúng xếp như chiếc vương miện.", None),
   ("Chỉ để trang trí", "Bạn nghĩ đó chỉ là sao trang trí.", None),
   ("Mình không nhìn thấy nó", "Không sao, các ngôi sao rất nhỏ; bạn thử nhìn góc trên bên trái nhé.", None),
 ], fb="Những ngôi sao kể nốt câu chuyện sau bức tranh.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Đó là chòm sao Vương Miện Phương Bắc: về sau Bacchus biến Ariadne, hay vương miện của nàng, thành chòm sao này. Biết vậy, bạn thấy những ngôi sao nói gì?", [
   ("Một kết thúc đẹp", "Bạn thấy câu chuyện có kết thúc đẹp.", None),
   ("Một lời hứa", "Bạn thấy những ngôi sao như lời hứa của thần.", None),
   ("Tương lai đã được vẽ sẵn", "Bạn thấy tương lai của Ariadne đã ở ngay trên đầu nàng.", None),
 ], fb="Bức tranh chứa cả hiện tại và tương lai của câu chuyện.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi những ngôi sao là gì", "C5")),
 "Q2D.4_A": Q("Nếu phải đặt tên cho chòm sao ấy theo cách của bạn, bạn chọn tên nào?", [
   ("Vương miện tình yêu", "Bạn chọn \"vương miện tình yêu\".", None),
   ("Ariadne", "Bạn chọn đơn giản là \"Ariadne\".", None),
   ("Lời hứa", "Bạn chọn \"lời hứa\".", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, cái tên có thể đến khi bạn nhìn thêm.", None),
 ], fb="Đặt tên là cách giữ lại cảm nhận của mình.", d=b("BRANCH_3C")),
 "Q2D.2_B": Q("Bầu trời xanh đậm được vẽ bằng màu ultramarine, loại màu rất đắt thời ấy. Bạn thấy màu xanh ấy thế nào?", [
   ("Sang trọng", "Bạn thấy màu xanh sang trọng.", None),
   ("Sâu thẳm", "Bạn thấy bầu trời sâu thẳm.", None),
   ("Tươi sáng", "Bạn thấy màu xanh làm bức tranh tươi sáng.", None),
 ], fb="Dùng nhiều màu đắt cho bầu trời cho thấy người đặt vẽ giàu có.", d=q("Q2D.3_B"),
    **trig("Người dùng hỏi về màu xanh bầu trời", "C6")),
 "Q2D.3_B": Q("Bầu trời tĩnh lặng, còn đoàn người bên dưới thì náo loạn. Bạn thấy hai thứ ấy cạnh nhau thế nào?", [
   ("Cân bằng", "Bạn thấy tĩnh và động cân nhau.", None),
   ("Làm đoàn người ồn hơn", "Bạn thấy bầu trời yên làm đoàn người càng ồn.", None),
   ("Như hai thế giới", "Bạn thấy như thế giới thần và thế giới đời.", None),
 ], fb="Tĩnh và động đặt cạnh nhau làm cả hai rõ hơn.", d=b("BRANCH_3A")),
 "Q2D.2_C": Q("Những đám mây trắng bồng bềnh ở bên trái, trên đầu Ariadne. Bạn thấy chúng làm gì cho bức tranh?", [
   ("Làm trời thoáng", "Bạn thấy mây làm trời thoáng đãng.", None),
   ("Như con đường lên trời", "Bạn thấy mây như con đường Ariadne sẽ đi lên trời.", None),
   ("Làm nàng nhỏ bé", "Bạn thấy mây lớn làm nàng nhỏ bé hơn.", None),
 ], fb="Mây và trời nối Ariadne với số phận trên cao.", d=q("Q2D.3_C")),
 "Q2D.3_C": Q("Nếu bầu trời bị cây cối che kín như bên phải, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Ngột ngạt", "Bạn thấy bức tranh sẽ ngột ngạt.", None),
   ("Mất chòm sao", "Bạn thấy sẽ mất chỗ cho chòm sao và tương lai.", None),
   ("Mất cân bằng", "Bạn thấy sẽ mất cân bằng giữa hai nửa.", None),
 ], fb="Thử bỏ một phần là cách hiểu phần ấy làm gì.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cách cả bức tranh được sắp xếp nhé. Bạn thấy bức tranh chia làm mấy phần?", [
   ("Hai tam giác chéo", "Bạn thấy một đường chéo chia trời xanh và đoàn người.", None),
   ("Trái và phải", "Bạn thấy bên trái trống, bên phải đầy.", None),
   ("Trên và dưới", "Bạn thấy trời phía trên, người phía dưới.", None),
   ("Mình không chắc", "Không sao, bạn thử kẻ một đường từ góc trên phải xuống góc dưới trái nhé.", None),
 ], fb="Bố cục chia theo đường chéo thành hai tam giác.", d=q("Q2E.2"),
    **trig("Người dùng hỏi về bố cục", "C6")),
 "Q2E.2": Q("Tam giác bầu trời tĩnh lặng, chỉ có đôi tình nhân chuyển động; tam giác kia đầy người náo loạn. Bạn thấy sự sắp xếp ấy làm gì?", [
   ("Làm đôi tình nhân nổi bật", "Bạn thấy Bacchus và Ariadne nổi bật trên trời yên.", None),
   ("Tạo kịch tính", "Bạn thấy hai nửa đối lập tạo kịch tính.", None),
   ("Dẫn mắt", "Bạn thấy mắt đi từ đám đông sang trời trống.", None),
 ], fb="Đôi tình nhân là hai nhân vật duy nhất chuyển động trên nền trời.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: hãy che nửa phải, chỉ nhìn Ariadne, bầu trời và biển. Bạn thấy bức tranh giống gì?", [
   ("Một cảnh cô đơn", "Bạn thấy một cảnh cô đơn trên bờ biển.", None),
   ("Một cảnh yên bình", "Bạn thấy một cảnh biển yên bình.", None),
   ("Thiếu câu chuyện", "Bạn thấy thiếu đi câu chuyện, thiếu người đến.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại cả bức tranh sau khi thôi che nhé.", None),
 ], fb="Tách một nửa tranh ra giúp thấy hai nửa cần nhau thế nào.", d=b("BRANCH_3B")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Thân hình Bacchus", "Bạn thấy thân hình thần sáng lên trên nền trời.", q("Q2E.3_A")),
   ("Mây trắng", "Bạn thấy những đám mây trắng sáng nhất.", q("Q2E.3_C")),
   ("Tấm vải vàng", "Bạn thấy tấm vải vàng dưới chiếc bình sáng lên.", q("Q2E.3_A")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_B")),
 ], fb="Ánh sáng tập trung nơi câu chuyện chính diễn ra.", _light_entry=True),
 "Q2E.3_A": Q("Thân hình Bacchus sáng trên nền trời xanh và cây tối. Bạn thấy sự tương phản ấy tạo cảm giác gì?", [
   ("Thần linh", "Bạn thấy thần sáng như có ánh sáng riêng.", None),
   ("Chuyển động mạnh", "Bạn thấy sáng tối làm bước nhảy mạnh hơn.", None),
   ("Nổi bật", "Bạn thấy mắt bị kéo ngay vào thần.", None),
 ], fb="Sáng trên nền tối là cách giữ mắt người xem.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Xanh của trời, hồng của áo thần, đỏ của khăn Ariadne, xanh lá và nâu của cây. Bạn thấy những màu ấy hợp nhau thế nào?", [
   ("Rực rỡ", "Bạn thấy màu sắc rực rỡ như lễ hội.", None),
   ("Ấm và lạnh cân nhau", "Bạn thấy ấm và lạnh cân nhau.", None),
   ("Hơi chói", "Bạn thấy nhiều màu mạnh hơi chói.", None),
 ], fb="Màu sắc rực rỡ là điểm mạnh của tranh Venice và của Titian.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Những đám mây trắng sáng lên ở bên trái, quanh Ariadne. Bạn thấy điều đó làm gì?", [
   ("Soi sáng Ariadne", "Bạn thấy mây như soi sáng Ariadne.", None),
   ("Cân với đoàn người", "Bạn thấy góc sáng cân với góc tối bên phải.", None),
   ("Mình chưa để ý", "Không sao, bạn thử so độ sáng hai bên tranh nhé.", None),
 ], fb="Ánh sáng chia đôi bức tranh cũng như đường chéo.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to chiếc bình vàng góc dưới trên màn hình rồi đó: chiếc bình đổ nghiêng trên tấm vải, khắc chữ TICIANVS. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Chữ ký của họa sĩ", "Bạn thấy đó là cách Titian ký tên.", None),
   ("Dấu vết bữa tiệc", "Bạn thấy chiếc bình đổ như dấu vết bữa tiệc rượu.", None),
   ("Một món đồ cổ", "Bạn thấy chiếc bình như một món đồ cổ quý.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc dưới bên trái nhé.", None),
 ], fb="Chữ ký trên chiếc bình vàng là cách họa sĩ để lại tên mình.", d=b("BRANCH_3C"),
    **trig("Người dùng hỏi chữ ký của Titian", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Bacchus lao tới, Ariadne lùi lại. Bạn thấy hai chuyển động ấy gặp nhau thế nào?",
   "Nếu Ariadne mỉm cười chạy tới đón, bạn nghĩ bức tranh sẽ đổi cảm xúc ra sao?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Con thuyền rời đi dưới biển, chòm sao chờ trên trời. Bạn thấy Ariadne ở giữa quá khứ và tương lai thế nào?",
   "Nếu không có chòm sao, bạn có đoán được câu chuyện sẽ kết thúc ra sao không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Bacchus đã nhảy khỏi xe, còn đoàn người vẫn ồn ào phía sau. Bạn thấy thần tách khỏi đoàn người thế nào?",
   "Nếu cả đoàn người cùng dừng lại nhìn Ariadne, bạn nghĩ cảnh sẽ khác đi ra sao?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2E"], "questions": [
   "Đoàn người chiếm trọn một tam giác màu xanh lá và nâu. Bạn thấy họ làm nền cho đôi tình nhân thế nào?",
   "Nếu đoàn người chỉ có vài người, bạn nghĩ bức tranh còn sôi động không?"]},
 {"if_explored": ["BRANCH_2D", "BRANCH_2E"], "questions": [
   "Bầu trời xanh đắt tiền chiếm nửa tranh, chỉ có tám ngôi sao. Bạn thấy khoảng trống ấy có ý nghĩa gì?",
   "Nếu bầu trời đầy chim và mây, bạn nghĩ các ngôi sao còn nổi bật không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Bacchus nhảy đúng trên đường chéo chia đôi bức tranh. Bạn thấy vị trí ấy nói gì?",
   "Nếu thần đứng yên trên xe, bạn nghĩ đường chéo còn mạnh như vậy không?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Sôi động", "Bạn thấy sự sôi động của một đám rước.", q("Q3A.2_A")),
   ("Lãng mạn", "Bạn thấy tình yêu sét đánh.", q("Q3A.2_B")),
   ("Căng thẳng", "Bạn thấy nỗi sợ của Ariadne và sự vội vàng của thần.", q("Q3A.2_C")),
   ("Vui tươi", "Bạn thấy không khí lễ hội vui tươi.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy nhiều cảm xúc cùng lúc: sợ, yêu, vui, ồn ào.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự sôi động hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở bước nhảy", "Bạn thấy nó ở bước nhảy của thần.", None),
   ("Ở đoàn người", "Bạn thấy nó ở đoàn người nhảy múa.", None),
   ("Ở đường chéo", "Bạn thấy nó ở đường chéo của bố cục.", None),
 ], fb="Sự sôi động được kể bằng cả người lẫn bố cục.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Tình yêu ấy làm bạn cảm thấy thế nào?", [
   ("Xúc động", "Bạn thấy xúc động.", None),
   ("Hơi lo cho Ariadne", "Bạn thấy hơi lo vì nàng còn sợ.", None),
   ("Vui", "Bạn thấy vui vì nàng không còn cô đơn.", None),
 ], fb="Tình yêu trong tranh vừa đẹp vừa đột ngột.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm tình yêu ấy rõ hơn. Đó là chi tiết nào?", [
   ("Ánh mắt của thần", "Bạn chọn ánh mắt thần hướng về Ariadne.", q("Q3A.4")),
   ("Tám ngôi sao", "Bạn chọn chòm sao trên đầu nàng.", q("Q3A.4")),
   ("Khoảnh khắc gặp nhau", "Bạn chọn khoảnh khắc hai người gặp nhau; mình cùng nghĩ thêm về khoảnh khắc đổi đời ấy nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự căng thẳng hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở cử chỉ Ariadne", "Bạn thấy nó ở bàn tay giơ lên của Ariadne.", None),
   ("Ở bước nhảy vội", "Bạn thấy nó ở bước nhảy vội vàng của thần.", None),
   ("Ở người quấn rắn", "Bạn thấy nó ở những con rắn.", None),
 ], fb="Bức tranh cho thấy nỗi sợ ban đầu của Ariadne.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Không khí vui tươi đến từ đâu, theo bạn?", [
   ("Từ chũm chọe", "Bạn thấy nó từ tiếng chũm chọe.", None),
   ("Từ màu sắc", "Bạn thấy nó từ màu sắc rực rỡ.", None),
   ("Từ cậu bé và con chó", "Bạn thấy nó từ cậu bé thần rừng và con chó sủa.", None),
 ], fb="Đám rước của thần rượu là một lễ hội.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ góc phải sang góc trái, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ ồn ào sang lặng lẽ", "Bạn thấy từ đoàn người ồn ào sang Ariadne lặng lẽ.", None),
   ("Từ vui sang sợ", "Bạn thấy từ lễ hội sang nỗi sợ.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ phải sang trái một lần nữa nhé.", None),
 ], fb="Đọc tranh theo hướng đoàn người đi là đọc câu chuyện.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Ariadne", "Bạn muốn nhìn lại Ariadne, mình cùng quay về bên trái nhé.", b("BRANCH_2B")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về chỗ mình đang đứng trên bờ biển.", b("BRANCH_3B")),
   ("Một khoảnh khắc đổi đời", "Bạn chọn nghĩ về giây phút làm đổi số phận Ariadne.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Một bức tranh thần thoại có thể kể một câu chuyện, cũng có thể làm đẹp một căn phòng. Theo bạn, bức tranh này làm gì?", [
   ("Kể một câu chuyện", "Bạn thấy bức tranh kể chuyện Bacchus và Ariadne.", None),
   ("Làm đẹp phòng công tước", "Bạn thấy bức tranh làm căn phòng riêng của công tước rực rỡ.", None),
   ("Cả hai", "Bạn thấy bức tranh làm cả hai việc.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, câu hỏi này còn mở, và bức tranh có thể làm nhiều điều cùng lúc.", None),
 ], fb="Bức tranh thuộc một bộ tranh thần thoại cho căn phòng riêng của công tước.", d=q("Q3A.6"),
    **trig("Người dùng hỏi bức tranh vẽ cho ai", "C1")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy sự sôi động.", None),
   ("Có lẽ khác", "Bạn nghĩ người biết truyện thần thoại sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý thần, người để ý Ariadne, người để ý con báo.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng trên bờ biển, giữa Ariadne bên trái và đoàn người bên phải. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như một người trong đoàn", "Bạn thấy mình như đang đi trong đoàn rước.", q("Q3B.2_A")),
   ("Như bạn của Ariadne", "Bạn thấy mình đứng bên Ariadne.", q("Q3B.2_B")),
   ("Như khách trong phòng công tước", "Bạn thấy mình như khách ngắm tranh trong căn phòng riêng.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn ở trong đoàn rước, bạn muốn cầm gì?", [
   ("Chũm chọe", "Bạn muốn gõ chũm chọe.", None),
   ("Lá nho", "Bạn muốn đội vòng lá nho.", None),
   ("Không gì cả", "Bạn chỉ muốn đi theo xem.", None),
 ], fb="Đặt mình vào bức tranh là cách bước vào câu chuyện.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Đứng bên Ariadne, bạn muốn nói gì với nàng?", [
   ("Đừng sợ", "Bạn muốn nói \"đừng sợ\".", None),
   ("Chạy đi", "Bạn muốn khuyên nàng chạy đi.", None),
   ("Hãy nhìn lên trời", "Bạn muốn chỉ cho nàng những ngôi sao.", None),
 ], fb="Đứng cạnh một nhân vật làm mình hiểu nhân vật hơn.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Bức tranh treo trong căn phòng riêng của công tước, cạnh những bức thần thoại khác. Bạn thấy căn phòng ấy thế nào?", [
   ("Lộng lẫy", "Bạn thấy căn phòng lộng lẫy, đầy màu sắc.", None),
   ("Như một thế giới thần thoại", "Bạn thấy căn phòng như cửa vào thế giới thần thoại.", None),
   ("Ồn ào", "Bạn thấy nhiều tranh náo nhiệt sẽ hơi ồn.", None),
 ], fb="Bộ tranh của công tước gồm những bức của Titian và Bellini.", d=q("Q3B.5"),
    **trig("Người dùng hỏi về bộ tranh của công tước", "C2")),
 "Q3B.2_D": Q("Mình thử tưởng tượng cậu bé thần rừng quay ra nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đi theo đi", "Bạn nghe cậu rủ \"đi theo đi\".", None),
   ("Con chó này phiền quá", "Bạn nghe cậu than về con chó sủa.", None),
   ("Mình không đoán được", "Một cậu bé tinh nghịch thì khó đoán lời, có lẽ cậu để người xem tự nghe.", None),
 ], fb="Cho nhân vật một câu nói là cách bước vào câu chuyện của họ.", d=q("Q3B.5")),
 "Q3B.5": Q("Hãy tưởng tượng bức tranh vẽ từ phía sau lưng Ariadne, nhìn về đoàn người đang đến. Bức tranh khi ấy sẽ thay đổi thế nào?", [
   ("Đáng sợ hơn", "Bạn thấy đoàn người sẽ đáng sợ hơn.", None),
   ("Mình sẽ là Ariadne", "Bạn thấy mình sẽ cảm nhận như Ariadne.", None),
   ("Mất chòm sao", "Bạn thấy sẽ không còn thấy chòm sao trên đầu nàng.", None),
 ], fb="Tưởng tượng một chỗ đứng khác giúp thấy chỗ đứng hiện tại được chọn kỹ thế nào.", d=b("BRANCH_3E")),
}

B3C = {
 "Q3C.1": Q("Bức tranh bắt đúng giây phút Bacchus nhảy xuống, trước khi Ariadne trở thành chòm sao. Bạn thấy khoảnh khắc ấy đặc biệt thế nào?", [
   ("Giây phút đổi đời", "Bạn thấy đó là giây phút số phận Ariadne thay đổi.", q("Q3C.2_A")),
   ("Giây phút trước khi hiểu nhau", "Bạn thấy hai người còn chưa hiểu nhau.", q("Q3C.2_B")),
   ("Giây phút đẹp nhất", "Bạn thấy đó là giây phút đẹp nhất của câu chuyện.", q("Q3C.2_C")),
 ], fb="Họa sĩ thường chọn khoảnh khắc ngay trước điều quan trọng.",
    **trig("Người dùng hỏi chuyện gì đang xảy ra", "C3")),
 "Q3C.2_A": Q("Nhớ lại một lần cuộc sống của bạn bỗng đổi hướng, như gặp một người mới hay chuyển tới nơi mới. Khoảnh khắc ấy có giống Ariadne không?", [
   ("Có, cũng bất ngờ như vậy", "Bạn nhận ra những thay đổi lớn thường đến bất ngờ.", None),
   ("Không, mình chuẩn bị trước", "Bạn thấy thay đổi của mình được chuẩn bị trước.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh năm trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ariadne đang sợ, Bacchus đang say mê. Bạn nghĩ hai người cần gì để hiểu nhau?", [
   ("Thời gian", "Bạn nghĩ họ cần thời gian.", None),
   ("Một lời nói", "Bạn nghĩ chỉ cần một lời dịu dàng.", None),
   ("Không cần gì", "Bạn nghĩ thần thoại không cần lý do.", None),
 ], fb="Câu chuyện có những nguồn khác nhau, mỗi nguồn kể một chút khác.", d=q("Q3C.3"),
    **trig("Người dùng hỏi bức tranh lấy chuyện từ đâu", "C10")),
 "Q3C.2_C": Q("Nếu Titian vẽ lúc Ariadne đã thành chòm sao, bạn nghĩ bức tranh sẽ ra sao?", [
   ("Yên bình hơn", "Bạn thấy bức tranh sẽ yên bình hơn.", None),
   ("Mất kịch tính", "Bạn thấy sẽ mất cái hồi hộp của lần gặp.", None),
   ("Khó vẽ hơn", "Bạn thấy biến người thành sao rất khó vẽ.", None),
 ], fb="Chọn khoảnh khắc nào để vẽ là quyết định lớn của họa sĩ.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như giây phút ngay trước khi mọi thứ thay đổi. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như một khoảnh khắc đổi đời. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi biết cả câu chuyện, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó cảm động hơn", "Bạn thấy bức tranh cảm động hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại chòm sao", "Bạn muốn nhìn lại chòm sao, mình cùng ngẩng lên bầu trời nhé.", b("BRANCH_2D")),
 ], fb="Biết câu chuyện trọn vẹn thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, vẽ cho ai?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Câu chuyện là gì?", "", q("Q3D.2_B"), {"context": ["C3", "C10"]}),
   ("Những ngôi sao là gì?", "", q("Q3D.2_C"), {"context": ["C5"]}),
   ("Hai con báo?", "", q("Q3D.2_D"), {"context": ["C4"]}),
   ("Người quấn rắn?", "", q("Q3D.2_E"), {"context": ["C7"]}),
   ("Cậu bé và con chó?", "", q("Q3D.2_F"), {"context": ["C8", "C9"]}),
   ("Bố cục và màu xanh?", "", q("Q3D.2_G"), {"context": ["C6"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Bức tranh vẽ cho căn phòng riêng của công tước Ferrara; đơn hàng ban đầu thuộc về Raphael. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, tò mò Raphael sẽ vẽ ra sao", "Bạn tò mò nếu Raphael vẽ thì bức tranh trông thế nào.", S4),
   ("Có, thấy nó như một món quà riêng", "Bạn thấy đây là bức tranh dành cho một người.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết bức tranh vẽ cho ai giúp mình đoán ý người vẽ."),
 "Q3D.2_B": Q("Truyện lấy từ thơ Catullus và Ovid: Ariadne bị bỏ lại, Bacchus đến, rồi nàng thành chòm sao. Bạn có muốn nhìn lại Ariadne không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về Ariadne nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Tám ngôi sao là chòm sao Vương Miện Phương Bắc, tương lai của Ariadne. Bạn có muốn nhìn lại bầu trời không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng ngẩng lên bầu trời nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Những chi tiết nhỏ trên trời kể phần kết của câu chuyện."),
 "Q3D.2_D": Q("Hai con báo có lẽ vẽ theo báo trong vườn thú của công tước; trong thơ Ovid là hổ. Bạn thấy họa sĩ đổi chi tiết như vậy có được không?", [
   ("Được", "Bạn thấy họa sĩ được quyền sáng tạo.", S4),
   ("Nên giữ đúng thơ", "Bạn thấy nên giữ đúng nguồn.", S4),
   ("Mình có câu hỏi khác", "Bạn có câu hỏi khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
 ], fb="Họa sĩ thường pha chi tiết thật vào truyện cổ."),
 "Q3D.2_E": Q("Người quấn rắn gợi tượng Laocoön, nhưng anh chỉ quấn rắn như thắt lưng theo thơ Catullus. Bạn có muốn nhìn lại đoàn người không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về đoàn tùy tùng nhé.", b("BRANCH_2C")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Một chi tiết có thể gợi nhiều nguồn cảm hứng cùng lúc."),
 "Q3D.2_F": Q("Cậu bé thần rừng có thể là Ampelos, người hóa thành cây nho; con chó nhỏ có lẽ là chó cưng trong triều. Bạn thấy chi tiết nào thú vị hơn?", [
   ("Cậu bé Ampelos", "Bạn thấy chuyện Ampelos thú vị hơn.", None),
   ("Con chó cưng", "Bạn thấy con chó đời thường thú vị hơn.", None),
   ("Cả hai", "Bạn thấy cả hai làm bức tranh sống động.", None),
 ], fb="Những nhân vật nhỏ cũng có câu chuyện riêng.", d=S4),
 "Q3D.2_G": Q("Bầu trời vẽ bằng ultramarine đắt tiền, bố cục chia hai tam giác. Theo bạn, điều gì làm bức tranh được coi là một trong những tác phẩm lớn nhất của Titian?", [
   ("Màu sắc", "Bạn thấy màu sắc rực rỡ.", S4),
   ("Chuyển động", "Bạn thấy chuyển động mạnh mẽ.", S4),
   ("Câu chuyện", "Bạn thấy câu chuyện được kể rõ ràng.", S4),
 ], fb="Bức tranh kết hợp màu sắc, chuyển động và câu chuyện."),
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
   ("Qua mắt Ariadne", "Bạn nhìn từ Ariadne: người yêu vừa đi, một đám đông lạ ập tới.", None),
   ("Qua mắt Theseus", "Bạn nhìn từ Theseus trên con thuyền: hòn đảo nhỏ dần phía sau.", None),
   ("Qua mắt một con báo", "Bạn nhìn từ con báo: chủ nhảy khỏi xe, mình phải dừng lại.", None),
   ("Qua mắt công tước", "Bạn nhìn từ công tước: một bức tranh rực rỡ cho căn phòng riêng.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước bước nhảy ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn thần Bacchus nhảy khỏi cỗ xe, áo choàng hồng bay giữa không trung.",
  "Bạn đã để ý Ariadne quay lại giật mình, con thuyền của Theseus xa dần phía sau.",
  "Bạn nhớ đoàn tùy tùng ồn ào: người quấn rắn, chũm chọe, cậu bé thần rừng và hai con báo.",
  "Bạn đã ngẩng lên tám ngôi sao, chòm Vương Miện Phương Bắc chờ Ariadne.",
  "Bạn nhớ đường chéo chia trời xanh và đoàn người, cùng chiếc bình vàng khắc tên Titian.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
