"""Kịch bản Socratic: Hạ xác Chúa khỏi thập giá (Rogier van der Weyden).
Chạy: python content/paintings/descent-from-the-cross/build_script.py"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "tools"))
from script_kit import *  # noqa: E402,F401,F403

W = "Wikipedia (en): The Descent from the Cross (van der Weyden)"
P = "Museo del Prado: The Descent from the Cross (P002825)"
BRIEF = {
 "title_vi": "Hạ xác Chúa khỏi thập giá", "artist_vi": "Rogier van der Weyden", "painting_type": "figure",
 "figure_terms": "Đức Mẹ ngất, thân thể Chúa, Maria Mađalêna và người thanh niên trên thang",
 "s2_branches": [
  {"id": "BRANCH_2A", "title": "Đức Mẹ ngất", "short": "Đức Mẹ",
   "keywords": ["đức mẹ", "ngất", "áo xanh lam", "mắt nhắm", "thánh gioan", "bàn tay buông"]},
  {"id": "BRANCH_2B", "title": "Thân thể Chúa", "short": "Thân thể Chúa",
   "keywords": ["thân thể chúa", "cây nỏ", "chữ t", "áo gấm", "hạ xuống", "dang tay"]},
  {"id": "BRANCH_2C", "title": "Maria Mađalêna", "short": "Mađalêna",
   "keywords": ["mađalêna", "bàn tay đan", "nước mắt", "khóc", "uốn người", "tay áo đỏ"]},
  {"id": "BRANCH_2D", "title": "Người trên thang", "short": "Trên thang",
   "keywords": ["thang", "thanh niên", "cây đinh", "khung chạm", "hộp gỗ", "nền vàng"]},
 ],
 "s3_branches": {"BRANCH_3A": {"title": "Phân tích cảm xúc", "focus": "nỗi đau được dồn nén trong một khoảnh khắc đứng yên"},
                 "BRANCH_3B": {"title": "Chỗ đứng của người xem", "focus": "người xem đứng sát trước một bệ tượng, như người thứ mười một"},
                 "BRANCH_3C": {"title": "Nỗi đau chung", "focus": "nỗi đau của người mẹ và của những người xung quanh"}},
 "facts": [
  {"code": "C1", "topic": "Bức tranh: ai vẽ, khi nào, ở đâu", "source": W + "; " + P,
   "keywords": ["ai vẽ", "vẽ khi nào", "ở đâu", "rogier", "prado", "kích thước"],
   "trigger_condition": "Hỏi ai vẽ, vẽ khi nào, bức tranh ở đâu, lớn cỡ nào",
   "content": "Rogier van der Weyden vẽ bức tranh khoảng năm 1435, ngay đầu sự nghiệp, sau khi học nghề với Robert Campin; cái bóng của thầy còn thấy ở bề mặt cứng như tượng, gương mặt chân thực và những màu cơ bản đỏ, trắng, xanh. Đây là nỗ lực có chủ ý để làm một kiệt tác đem lại danh tiếng quốc tế. Tranh sơn dầu trên gỗ, 204,5 × 261,5 cm, nay ở Bảo tàng Prado, Madrid."},
  {"code": "C2", "topic": "Hội Cung thủ và dáng cây nỏ", "source": W,
   "keywords": ["người đặt vẽ", "cung thủ", "leuven", "cây nỏ", "chữ t", "dây nỏ"],
   "trigger_condition": "Hỏi ai đặt vẽ, dáng cây nỏ là gì",
   "content": "Hội Cung thủ lớn của thành Leuven đặt vẽ tranh cho nhà nguyện Đức Mẹ Ngoài Thành. Vì vậy thân thể Chúa được uốn theo dáng chữ T của một cây nỏ, và hai góc trên có những cây nỏ tí hon. Thần học thời Trung cổ hay so Chúa trên thập giá với cây nỏ căng dây; ở đây, việc hạ Chúa xuống như cây nỏ chùng lại sau khi mũi tên đã bắn đi."},
  {"code": "C3", "topic": "Đức Mẹ ngất", "source": W,
   "keywords": ["đức mẹ ngất", "spasimo", "giống dáng con", "julius ii", "noi gương chúa kitô"],
   "trigger_condition": "Hỏi vì sao Đức Mẹ ngất đi",
   "content": "Các sách Phúc Âm không nhắc Đức Mẹ trong cảnh hạ xác; đến cuối thời Trung cổ, vai trò của Mẹ mới được chú ý hơn. Đức Mẹ ngất đi trong dáng giống hệt con mình là điều hoàn toàn mới trong hội họa Hà Lan sớm, và đây là bức tranh có ảnh hưởng nhất về khoảnh khắc ấy, gọi là 'spasimo'. Đầu thế kỷ 16, có người còn xin Giáo hoàng Julius II lập một ngày lễ riêng cho 'spasimo', nhưng bị từ chối."},
  {"code": "C4", "topic": "Mười nhân vật là ai", "source": W, "certainty": "contested",
   "keywords": ["nhân vật", "gioan", "nicôđêmô", "giuse arimathê", "áo gấm vàng", "là ai"],
   "trigger_condition": "Hỏi các nhân vật trong tranh là ai",
   "content": "Theo Lorne Campbell, từ trái sang phải là: Maria Cleophas, Thánh Gioan, Maria Salome áo xanh lá, Đức Mẹ đang ngất, thân thể Chúa, Nicôđêmô áo đỏ, người thanh niên trên thang, Giuse thành Arimathê mặc áo gấm vàng sang trọng nhất tranh, một người râu cầm bình, và Maria Mađalêna. Nhưng các nhà nghiên cứu chưa thống nhất: Dirk de Vos cho rằng người áo đỏ mới là Giuse và ông già đỡ chân là Nicôđêmô."},
  {"code": "C5", "topic": "Giọt nước mắt như ngọc", "source": W,
   "keywords": ["nước mắt", "panofsky", "viên ngọc", "người ý ngưỡng mộ", "khóc"],
   "trigger_condition": "Hỏi về những giọt nước mắt",
   "content": "Sức xúc động của những người khóc quanh thân thể Chúa đã khiến giới phê bình bàn rất nhiều. Lời nổi tiếng nhất là của Erwin Panofsky: giọt nước mắt được vẽ, 'một viên ngọc sáng sinh ra từ cảm xúc mạnh nhất', tóm lại điều mà người Ý ngưỡng mộ nhất ở hội họa Hà Lan sớm: vẻ rực rỡ và tình cảm."},
  {"code": "C6", "topic": "Một sân khấu nông như bệ tượng", "source": W,
   "keywords": ["không gian nông", "bệ tượng", "năm lớp", "phù điêu", "chạm trổ", "đối âm"],
   "trigger_condition": "Hỏi vì sao các nhân vật như tượng, không gian ra sao",
   "content": "Theo Dirk de Vos, Rogier muốn gợi một bức phù điêu gỗ chạm sơn màu, cỡ người thật: hai góc có hoa văn chạm thếp vàng, các nhân vật như đứng trên một sân khấu. Cảnh diễn ra trong một khoảng sâu chưa đầy bề ngang vai người, mà vẫn có tới năm lớp: Đức Mẹ, thân thể Chúa, Giuse, thập giá, người trên thang. De Vos so những đường uốn lượn và dáng đối nhau của các nhân vật với lối đối âm trong âm nhạc nhiều bè."},
  {"code": "C7", "topic": "Những chỗ 'sai' có chủ ý", "source": W,
   "keywords": ["cây đinh", "chiếc thang", "phối cảnh", "kéo dài", "bất an", "picasso"],
   "trigger_condition": "Hỏi về những chi tiết vô lý, chiếc thang, cây đinh",
   "content": "Lorne Campbell cho rằng chìa khóa của tranh không phải chi tiết như thật mà là sự bóp méo để gây bất an. Người trên thang cầm hai cây đinh: đầu một cây nằm trước khung gỗ vẽ, đầu cây kia lại ở sau; tay áo anh như vướng vào hoa văn chạm. Chiếc thang có phối cảnh không thể có: đỉnh ở sau thập giá mà chân lại ở trước. Để che chỗ nối, Rogier kéo dài chân trái Đức Mẹ, cho vạt áo phủ chân thập giá. Campbell thấy ở đây Rogier gần với Matisse hay Picasso hơn người cùng thời."},
  {"code": "C8", "topic": "Chiếc sọ của Adam", "source": W,
   "keywords": ["chiếc sọ", "adam", "ánh mắt giuse", "adam mới", "eva mới", "cứu chuộc"],
   "trigger_condition": "Hỏi chiếc sọ dưới đất là gì",
   "content": "Chiếc sọ dưới đất là sọ của Adam. Giuse thành Arimathê, người có gương mặt giống chân dung nhất, nhìn qua thân thể Chúa về phía chiếc sọ. Ánh nhìn ấy nối hai bàn tay của Chúa và của Đức Mẹ, 'Adam mới và Eva mới', với sọ Adam: hình dung cốt lõi của sự Cứu chuộc."},
  {"code": "C9", "topic": "Hành trình của bức tranh", "source": W,
   "keywords": ["mary xứ áo", "philip ii", "escorial", "đàn organ", "nội chiến", "geneva"],
   "trigger_condition": "Hỏi bức tranh từ đâu đến Madrid",
   "content": "Khoảng năm 1548, tranh được đổi lấy một bản chép của Michiel Coxcie và một cây đàn organ, về tay Mary xứ Áo, em gái Hoàng đế Charles V. Một cận thần Tây Ban Nha viết năm 1551 rằng đó là bức tranh đẹp nhất trong lâu đài 'và, tôi tin, trên cả thế giới'. Vua Philip II đưa tranh về Tây Ban Nha; năm 1574 nó có trong danh mục tu viện El Escorial. Thời Nội chiến Tây Ban Nha, tranh được sơ tán tới Valencia rồi Geneva, và về Prado tháng 9/1939."},
  {"code": "C10", "topic": "Bức tranh được chép nhiều nhất", "source": W,
   "keywords": ["ảnh hưởng", "chép lại", "bản khắc", "susie nash", "quan trọng nhất"],
   "trigger_condition": "Hỏi bức tranh ảnh hưởng ra sao",
   "content": "Ngay khi Rogier còn sống, bức tranh đã được xem là độc nhất. Năm 1565, một bản khắc của Cornelis Cort là ghi chép sớm nhất gắn tên Rogier với bức tranh. Nhà sử học Otto von Simson viết năm 1953 rằng không bức tranh nào cùng trường phái được chép hay phỏng theo nhiều như vậy. Giáo sư Susie Nash cho rằng có lý do rất mạnh để coi đây là bức tranh quan trọng nhất của cả thế kỷ 15."},
 ],
 "starter_prompts": ["Mình muốn tự cảm nhận bức tranh trước", "Vì sao Đức Mẹ ngất đi?",
                     "Dáng cây nỏ là gì?", "Chiếc sọ dưới đất là gì?"],
}

S1 = {
 "Q1": Q("Hãy nhìn toàn bộ bức tranh một lượt: mười nhân vật chen nhau trên nền vàng, thân thể Chúa được hạ xuống ở giữa, Đức Mẹ áo xanh ngất đi phía trước. Ấn tượng đầu tiên bức tranh để lại trong bạn là gì?", [
   ("Đau buồn", "Bạn thấy nỗi đau buồn.", q("Q1.1_A")),
   ("Nặng nề", "Bạn thấy sự nặng nề.", q("Q1.1_B")),
   ("Như tượng", "Bạn thấy các nhân vật như tượng.", q("Q1.1_C")),
   ("Chật chội", "Bạn thấy chật chội.", q("Q1.1_D")),
   ("Xúc động", "Bạn thấy xúc động.", q("Q1.1_E")),
   ("Lặng im", "Bạn thấy một sự lặng im.", q("Q1.1_F")),
   ("Không có cảm xúc đặc biệt", "Chưa có cảm xúc rõ ràng cũng là một điểm khởi đầu tốt, mình cùng nhìn chậm từng phần nhé.", q("Q1.1_G")),
   ("Cảm nhận khác (free input)", "", q("Q1.1_H")),
 ], fb="Ấn tượng đầu tiên của bạn sẽ là điểm để mình cùng nhìn lại ở cuối hành trình.", max_options_exception=True),
 "Q1.1_A": Q("Nỗi đau buồn ấy hiện rõ nhất ở đâu, theo bạn?", [
   ("Gương mặt Đức Mẹ", "Bạn thấy nó ở gương mặt Đức Mẹ.", b("BRANCH_2A")),
   ("Bàn tay đan chặt", "Bạn thấy nó ở đôi tay Mađalêna bên phải.", b("BRANCH_2C")),
   ("Thân thể nhợt nhạt", "Bạn thấy nó ở thân thể nhợt nhạt ở giữa.", b("BRANCH_2B")),
   ("Khắp mọi gương mặt", "Bạn thấy nó trên mọi gương mặt.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng nhìn gần nỗi đau ấy, chậm thôi nhé.", condition="Q1 == A"),
 "Q1.1_B": Q("Sự nặng nề ấy đến từ đâu, theo bạn?", [
   ("Thân thể được hạ xuống", "Bạn thấy nó từ thân thể đang được hạ xuống.", b("BRANCH_2B")),
   ("Đức Mẹ ngã quỵ", "Bạn thấy nó từ Đức Mẹ ngã quỵ.", b("BRANCH_2A")),
   ("Nền vàng đóng kín", "Bạn thấy nó từ nền vàng đóng kín phía sau.", b("BRANCH_2D")),
   ("Màu đậm", "Bạn thấy nó từ những màu đỏ, xanh đậm.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng tìm nguồn của sức nặng ấy nhé.", condition="Q1 == B"),
 "Q1.1_C": Q("Điều gì khiến các nhân vật giống tượng, theo bạn?", [
   ("Hộp gỗ phía sau", "Bạn thấy nó từ chiếc hộp gỗ nông phía sau.", b("BRANCH_2D")),
   ("Mađalêna đứng sững", "Bạn thấy nó ở Mađalêna đứng sững bên phải.", b("BRANCH_2C")),
   ("Nếp áo cứng", "Bạn thấy nó ở những nếp áo cứng như gỗ.", b("BRANCH_2E"), CL),
   ("Thân thể như chạm", "Bạn thấy nó ở thân thể như được chạm khắc.", b("BRANCH_2B")),
 ], fb="Họa sĩ có thể muốn gợi một bức tượng gỗ sơn màu.", condition="Q1 == C"),
 "Q1.1_D": Q("Sự chật chội ấy rõ nhất ở đâu, theo bạn?", [
   ("Khoảng sau lưng", "Bạn thấy nó ở khoảng trống rất mỏng sau lưng các nhân vật.", b("BRANCH_2D")),
   ("Quanh thân thể Chúa", "Bạn thấy nó ở những người vây quanh thân thể Chúa.", b("BRANCH_2B")),
   ("Phía trước", "Bạn thấy nó ở Đức Mẹ chiếm cả phía trước.", b("BRANCH_2A")),
   ("Cả bức tranh", "Bạn thấy nó trong cả bức tranh.", b("BRANCH_2E"), CL),
 ], fb="Mười người chen trong một khoảng rất nông.", condition="Q1 == D"),
 "Q1.1_E": Q("Chi tiết nào làm bạn xúc động nhất?", [
   ("Đức Mẹ bất tỉnh", "Bạn xúc động trước Đức Mẹ bất tỉnh.", b("BRANCH_2A")),
   ("Mađalêna", "Bạn xúc động trước Mađalêna.", b("BRANCH_2C")),
   ("Người ôm cánh tay Chúa", "Bạn xúc động trước người trên thang ôm cánh tay Chúa.", b("BRANCH_2D")),
   ("Hai dáng người giống nhau", "Bạn xúc động trước hai dáng người giống nhau.", b("BRANCH_2E"), CL),
 ], fb="Mình cùng ở lại với chi tiết ấy một chút nhé.", condition="Q1 == E"),
 "Q1.1_F": Q("Sự lặng im ấy đến từ đâu, theo bạn?", [
   ("Không ai nói gì", "Bạn thấy không ai cất lời.", b("BRANCH_2E"), CL),
   ("Đôi mắt nhắm", "Bạn thấy nó ở đôi mắt nhắm của Đức Mẹ.", b("BRANCH_2A")),
   ("Thân thể bất động", "Bạn thấy nó ở thân thể bất động ở giữa.", b("BRANCH_2B")),
   ("Nền vàng trơn", "Bạn thấy nó ở nền vàng trơn phía sau.", b("BRANCH_2D")),
 ], fb="Thời gian như đông cứng lại trong tranh.", condition="Q1 == F"),
 "Q1.1_G": Q("Chưa có cảm xúc rõ ràng ngay từ đầu cũng hoàn toàn bình thường. Nếu được chọn một nhân vật để nhìn kỹ, bạn chọn ai?", [
   ("Đức Mẹ", "Bạn chọn Đức Mẹ, mình cùng nhìn nhé.", b("BRANCH_2A")),
   ("Thân thể Chúa", "Bạn chọn thân thể Chúa ở giữa, mình cùng nhìn nhé.", b("BRANCH_2B")),
   ("Mađalêna", "Bạn chọn người phụ nữ bên phải, mình cùng nhìn nhé.", b("BRANCH_2C")),
   ("Trên thang", "Bạn chọn người thanh niên trên thang, mình cùng nhìn nhé.", b("BRANCH_2D")),
   ("Bố cục và ánh sáng", "Bạn chọn lùi lại, mình cùng nhìn cả bức tranh và cách sắp xếp nhé.", b("BRANCH_2E")),
 ], fb="Bắt đầu từ một nhân vật là cách rất tốt để làm quen với một bức tranh.", condition="Q1 == G"),
}

B2A = {
 "Q2A.1": Q("Mình cùng nhìn Đức Mẹ ở phía trước nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Gương mặt trắng bệch", "Bạn để ý gương mặt trắng bệch.", q("Q2A.2_A")),
   ("Áo xanh lam", "Bạn để ý tấm áo xanh lam phủ dài.", q("Q2A.2_A")),
   ("Người đỡ phía sau", "Bạn để ý người áo đỏ đỡ phía sau.", q("Q2A.2_B")),
   ("Bàn tay buông", "Bạn để ý bàn tay buông thõng.", q("Q2A.2_C")),
 ], fb="Đức Mẹ chiếm cả phần trước của tranh."),
 "Q2A.2_A": Q("Mình đã phóng to Đức Mẹ rồi đó: gương mặt trắng bệch, mắt nhắm, khăn trắng ôm quanh đầu; áo xanh lam phủ dài, một bàn tay buông thõng, bàn tay kia được người phía sau đỡ lấy. Bạn thấy Đức Mẹ thế nào?", [
   ("Kiệt sức", "Bạn thấy kiệt sức.", None),
   ("Như đã chết", "Bạn thấy như đã chết theo con.", None),
   ("Bình thản", "Bạn thấy lạ là vẫn bình thản.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn màu da của Đức Mẹ nhé.", None),
 ], fb="Gương mặt Đức Mẹ nhợt nhạt như gương mặt của Chúa phía trên.", d=q("Q2A.3_A"),
    **trig("Người dùng hỏi vì sao Đức Mẹ ngất đi", "C3")),
 "Q2A.3_A": Q("Bạn thử so dáng Đức Mẹ với dáng thân thể Chúa ngay phía trên. Bạn thấy chúng thế nào?", [
   ("Giống hệt nhau", "Bạn thấy giống hệt nhau.", None),
   ("Như phản chiếu", "Bạn thấy như hình phản chiếu.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử nhìn đường cong của hai thân người nhé.", None),
 ], fb="Đức Mẹ ngất đi trong dáng giống hệt con mình.", d=q("Q2A.4_A")),
 "Q2A.4_A": Q("Nếu bạn là người đứng gần nhất khi Đức Mẹ ngã xuống, bạn sẽ làm gì?", [
   ("Đỡ lấy", "Bạn sẽ đỡ lấy Đức Mẹ.", None),
   ("Gọi người", "Bạn sẽ gọi người tới giúp.", None),
   ("Đứng lặng", "Bạn sẽ đứng lặng, không biết làm gì.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào cảnh là cách cảm được nỗi đau ấy.", d=b("BRANCH_3C")),
 "Q2A.2_B": Q("Thánh Gioan áo đỏ cúi xuống đỡ Đức Mẹ, một phụ nữ áo xanh lá cũng đỡ phía sau. Bạn thấy họ thế nào?", [
   ("Vội vã", "Bạn thấy vội vã.", None),
   ("Dịu dàng", "Bạn thấy dịu dàng.", None),
   ("Cũng đau buồn", "Bạn thấy họ cũng đau buồn.", None),
 ], fb="Thánh Gioan vội chạy tới đỡ Đức Mẹ.", d=q("Q2A.3_B")),
 "Q2A.3_B": Q("Cả hai người đỡ đều cúi mặt buồn bã. Bạn thấy họ đang lo cho Đức Mẹ hay đang khóc cho Chúa?", [
   ("Lo cho Đức Mẹ", "Bạn thấy họ lo cho Đức Mẹ.", None),
   ("Khóc cho Chúa", "Bạn thấy họ khóc cho Chúa.", None),
   ("Cả hai", "Bạn thấy cả hai.", None),
 ], fb="Nỗi đau ở đây lan từ người này sang người khác.", d=b("BRANCH_3C")),
 "Q2A.2_C": Q("Bàn tay buông thõng của Đức Mẹ ở gần bàn tay buông của Chúa. Bạn thấy hai bàn tay ấy thế nào?", [
   ("Như muốn chạm nhau", "Bạn thấy như muốn chạm nhau.", None),
   ("Cùng một sự mệt mỏi", "Bạn thấy cùng một sự mệt mỏi.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn khoảng giữa tranh, ngang hông Đức Mẹ nhé.", None),
 ], fb="Hai bàn tay ấy được cho là nối với chiếc sọ dưới đất qua một ánh nhìn.", d=q("Q2A.3_C")),
 "Q2A.3_C": Q("Ông già áo gấm vàng nhìn qua thân thể Chúa, về phía dưới đất. Bạn đoán ông nhìn gì?", [
   ("Nhìn Đức Mẹ", "Bạn đoán ông nhìn Đức Mẹ.", None),
   ("Nhìn chiếc sọ", "Bạn đoán ông nhìn chiếc sọ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử dõi theo ánh mắt ông nhé.", None),
 ], fb="Ánh nhìn ấy nối hai bàn tay với chiếc sọ dưới đất.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi chiếc sọ dưới đất là gì", "C8")),
}

B2B = {
 "Q2B.1": Q("Giờ mình nhìn thân thể Chúa ở giữa nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Màu da nhợt", "Bạn để ý màu da nhợt nhạt.", q("Q2B.2_A")),
   ("Hai tay dang", "Bạn để ý hai cánh tay vẫn dang ra.", q("Q2B.2_A")),
   ("Dáng cong", "Bạn để ý dáng thân cong như dây cung.", q("Q2B.2_B")),
   ("Ông già áo gấm", "Bạn để ý ông già áo gấm vàng.", q("Q2B.2_C")),
 ], fb="Thân thể Chúa là trục của cả bức tranh."),
 "Q2B.2_A": Q("Mình đã phóng to thân thể Chúa rồi đó: thân thể nhợt nhạt nằm nghiêng gần như ngang, đầu ngả về bên trái, hai cánh tay vẫn dang ra; ông già áo gấm vàng đỡ phía chân, một người áo đỏ đỡ phía sau. Bạn thấy hình ảnh ấy thế nào?", [
   ("Nặng trĩu", "Bạn thấy nặng trĩu.", None),
   ("Mong manh", "Bạn thấy mong manh.", None),
   ("Bình yên", "Bạn thấy lạ là bình yên.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn đôi tay đỡ nhé.", None),
 ], fb="Thân thể như được đưa ra cho người xem chiêm ngắm.", d=q("Q2B.3_A")),
 "Q2B.3_A": Q("Hai cánh tay vẫn dang như còn trên thập giá, đôi chân như vẫn còn đóng đinh vào nhau. Bạn thấy chi tiết ấy nói gì?", [
   ("Vẫn còn đau", "Bạn thấy như nỗi đau vẫn còn.", None),
   ("Gộp nhiều khoảnh khắc", "Bạn thấy nó gộp nhiều khoảnh khắc làm một.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mình cùng nhìn tiếp nhé.", None),
 ], fb="Bức tranh như gộp mọi bước từ lúc hạ xác đến lúc an táng.", d=q("Q2B.4_A")),
 "Q2B.4_A": Q("Nếu bạn là một trong hai người đỡ thân thể ấy, bạn nghĩ mình sẽ cảm thấy gì?", [
   ("Sức nặng", "Bạn sẽ cảm thấy sức nặng.", None),
   ("Sự tôn kính", "Bạn sẽ cảm thấy sự tôn kính.", None),
   ("Nỗi buồn", "Bạn sẽ cảm thấy nỗi buồn.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Đặt mình vào cảnh là cách bước vào bức tranh.", d=b("BRANCH_3B")),
 "Q2B.2_B": Q("Thân thể Chúa uốn cong, hai tay dang thành hình chữ T. Bạn thấy dáng ấy giống vật gì?", [
   ("Cây cung", "Bạn thấy giống cây cung.", None),
   ("Cây thập giá", "Bạn thấy giống cây thập giá.", None),
   ("Không giống gì", "Bạn thấy không giống vật gì.", None),
 ], fb="Dáng ấy được cho là gợi tới một cây nỏ.", d=q("Q2B.3_B"),
    **trig("Người dùng hỏi dáng cây nỏ là gì", "C2")),
 "Q2B.3_B": Q("Người đặt vẽ là một hội cung thủ; hai góc trên còn có những cây nỏ tí hon. Bạn thấy đưa dấu hiệu của người đặt vẽ vào cảnh thiêng như vậy thế nào?", [
   ("Khéo léo", "Bạn thấy khéo léo.", None),
   ("Hơi lạ", "Bạn thấy hơi lạ.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, thời ấy người ta còn ví Chúa như cây nỏ căng dây.", None),
 ], fb="Thần học thời ấy hay so Chúa trên thập giá với cây nỏ căng dây.", d=b("BRANCH_3C")),
 "Q2B.2_C": Q("Ông già mặc áo gấm vàng, bộ áo sang nhất tranh, gương mặt rất giống một bức chân dung. Bạn thấy ông khác những người khác thế nào?", [
   ("Giàu có hơn", "Bạn thấy ông giàu có hơn.", None),
   ("Bình tĩnh hơn", "Bạn thấy ông bình tĩnh hơn.", None),
   ("Như người thật", "Bạn thấy ông như một người thật.", None),
 ], fb="Ông thường được cho là Giuse thành Arimathê, người lo an táng Chúa.", d=q("Q2B.3_C"),
    **trig("Người dùng hỏi các nhân vật là ai", "C4")),
 "Q2B.3_C": Q("Các nhà nghiên cứu chưa thống nhất ai là Giuse, ai là Nicôđêmô trong hai người đỡ. Bạn thấy điều đó có làm bức tranh kém đi không?", [
   ("Không", "Bạn thấy không, cảm xúc vẫn còn nguyên.", None),
   ("Có, một chút", "Bạn thấy hơi tiếc vì không rõ.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, tên gọi không thay được điều mắt thấy.", None),
 ], fb="Câu hỏi ai là ai vẫn còn mở.", d=b("BRANCH_3A")),
}

B2C = {
 "Q2C.1": Q("Mình cùng nhìn người phụ nữ bên phải nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Bàn tay đan", "Bạn để ý đôi bàn tay đan chặt.", q("Q2C.2_A")),
   ("Dáng cúi gập", "Bạn để ý dáng cúi gập người.", q("Q2C.2_A")),
   ("Bà lão khóc bên trái", "Bạn để ý bà lão che mặt khóc ở góc trái.", q("Q2C.2_B")),
   ("Đứng như tượng", "Bạn để ý người phụ nữ đứng sững như tượng.", q("Q2C.2_C")),
 ], fb="Đây là Maria Mađalêna."),
 "Q2C.2_A": Q("Mình đã phóng to Mađalêna rồi đó: cô cúi gập người, mặt nhăn lại, khăn trắng trên đầu; hai bàn tay đan chặt, tay áo đỏ thắm nổi trên chiếc váy vàng nhạt. Bạn thấy cô thế nào?", [
   ("Đau đớn tột cùng", "Bạn thấy đau đớn tột cùng.", None),
   ("Như không chịu nổi", "Bạn thấy như không chịu nổi.", None),
   ("Kìm nén", "Bạn thấy cô đang kìm nén.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn kỹ đôi bàn tay nhé.", None),
 ], fb="Dáng uốn mạnh của Mađalêna khép lại bức tranh bên phải.", d=q("Q2C.3_A")),
 "Q2C.3_A": Q("Bàn tay của Mađalêna đan chặt, xoắn lại. Bạn thấy đôi tay nói được điều gì mà gương mặt không nói?", [
   ("Sự bất lực", "Bạn thấy sự bất lực.", None),
   ("Sự cầu xin", "Bạn thấy sự cầu xin.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử đan tay lại như cô xem nhé.", None),
 ], fb="Đôi tay ở đây cũng biết khóc.", d=q("Q2C.4_A")),
 "Q2C.4_A": Q("Nếu Mađalêna có thể nói một câu lúc ấy, bạn nghĩ cô sẽ nói gì?", [
   ("Tại sao", "Bạn nghe cô hỏi tại sao.", None),
   ("Xin đừng", "Bạn nghe cô nói xin đừng.", None),
   ("Không nói gì", "Bạn nghĩ cô không nói nổi lời nào.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, đôi tay cô có lẽ đã nói đủ.", None),
 ], fb="Cho nhân vật một câu nói là cách giữ lại cảm nhận của chính mình.", d=b("BRANCH_3A")),
 "Q2C.2_B": Q("Ở góc trái, một bà lão áo trắng đưa khăn lên chấm nước mắt, mắt đỏ hoe. Bạn có nhìn thấy những giọt nước mắt không?", [
   ("Có, rất rõ", "Bạn thấy rất rõ.", None),
   ("Lấp lánh như thật", "Bạn thấy chúng lấp lánh như thật.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn gần gò má các nhân vật nhé.", None),
 ], fb="Những giọt nước mắt trong suốt được vẽ trên nhiều gương mặt.", d=q("Q2C.3_B"),
    **trig("Người dùng hỏi về những giọt nước mắt", "C5")),
 "Q2C.3_B": Q("Có nhà nghiên cứu gọi giọt nước mắt vẽ ở đây là 'viên ngọc sinh ra từ cảm xúc mạnh nhất'. Bạn thấy một chi tiết nhỏ như vậy có thể làm gì cho cả bức tranh?", [
   ("Làm nó thật hơn", "Bạn thấy nó làm bức tranh thật hơn.", None),
   ("Làm người xem khóc theo", "Bạn thấy nó làm người xem muốn khóc theo.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử nhìn lại một giọt nước mắt nhé.", None),
 ], fb="Người Ý thời ấy đặc biệt ngưỡng mộ những giọt nước mắt này.", d=b("BRANCH_3C")),
 "Q2C.2_C": Q("Mađalêna đứng sững trong dáng uốn mạnh, như bị đông cứng lại. Bạn thấy cô giống người đang cử động hay giống một bức tượng?", [
   ("Như bức tượng", "Bạn thấy như một bức tượng.", None),
   ("Như đang cử động", "Bạn thấy như đang cử động.", None),
   ("Cả hai", "Bạn thấy vừa động vừa tĩnh.", None),
 ], fb="Thời gian như đông cứng lại thành một bố cục.", d=q("Q2C.3_C")),
 "Q2C.3_C": Q("Dáng uốn của Mađalêna bên phải và Thánh Gioan bên trái như hai cái ngoặc ôm lấy cả cảnh. Bạn thấy cách xếp ấy tạo cảm giác gì?", [
   ("Khép kín", "Bạn thấy khép kín.", None),
   ("Cân bằng", "Bạn thấy cân bằng.", None),
   ("Mình chưa để ý", "Chưa để ý cũng không sao, bạn thử nhìn hai mép tranh nhé.", None),
 ], fb="Những đường uốn lượn đối nhau như các bè nhạc.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi vì sao các nhân vật như tượng", "C6")),
}

B2D = {
 "Q2D.1": Q("Mình cùng nhìn phần nhô lên phía trên nhé. Điều gì thu hút bạn đầu tiên?", [
   ("Người thanh niên", "Bạn để ý người thanh niên áo xanh nhạt.", q("Q2D.2_A")),
   ("Chiếc thang", "Bạn để ý chiếc thang sau thập giá.", q("Q2D.2_A")),
   ("Cây đinh", "Bạn để ý cây đinh trong tay anh.", q("Q2D.2_B")),
   ("Khung chạm vàng", "Bạn để ý khung gỗ chạm vàng.", q("Q2D.2_C")),
 ], fb="Phần nhô lên giữ lấy đỉnh thập giá."),
 "Q2D.2_A": Q("Mình đã phóng to phần trên rồi đó: một thanh niên áo xanh nhạt đứng trên chiếc thang sau thập giá, nghiêng đầu nhìn xuống; ở góc trên, khung gỗ chạm trổ như một chiếc hộp. Bạn thấy anh thế nào?", [
   ("Cẩn thận", "Bạn thấy cẩn thận.", None),
   ("Buồn", "Bạn thấy buồn.", None),
   ("Lặng lẽ", "Bạn thấy lặng lẽ.", None),
   ("Mình không chắc", "Không chắc cũng không sao, bạn thử nhìn gương mặt anh nhé.", None),
 ], fb="Anh là người hạ thân thể Chúa xuống.", d=q("Q2D.3_A")),
 "Q2D.3_A": Q("Chiếc thang có đỉnh nằm sau thập giá mà chân lại như ở trước. Bạn thấy điều đó có hợp lý không?", [
   ("Không hợp lý", "Bạn thấy không hợp lý.", None),
   ("Mình không để ý", "Bạn không để ý điều đó khi nhìn.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, bạn thử dõi theo hai thanh thang nhé.", None),
 ], fb="Họa sĩ cố ý giấu những chỗ 'sai' ấy dưới vạt áo Đức Mẹ.", d=q("Q2D.4_A"),
    **trig("Người dùng hỏi về chiếc thang, cây đinh", "C7")),
 "Q2D.4_A": Q("Nếu bạn đứng trên chiếc thang ấy, nhìn xuống cả đám người đang khóc, bạn sẽ thấy gì?", [
   ("Một vòng tròn đau buồn", "Bạn thấy một vòng tròn đau buồn.", None),
   ("Đức Mẹ ngã", "Bạn thấy Đức Mẹ ngã xuống.", None),
   ("Mình chưa nghĩ ra", "Chưa nghĩ ra cũng không sao, thử tưởng tượng là đủ.", None),
 ], fb="Một chỗ đứng khác cho một cách nhìn khác.", d=b("BRANCH_3B")),
 "Q2D.2_B": Q("Người thanh niên cầm hai cây đinh vừa rút ra: một cây như chĩa ra trước khung tranh, cây kia lại nằm sau. Bạn thấy chi tiết ấy tạo cảm giác gì?", [
   ("Như bước ra ngoài", "Bạn thấy như cây đinh bước ra ngoài tranh.", None),
   ("Rối mắt", "Bạn thấy hơi rối mắt.", None),
   ("Mình không nhìn thấy", "Không sao, bạn thử nhìn bàn tay người trên thang nhé.", None),
 ], fb="Những chi tiết vô lý được cài vào để người xem thấy bất an.", d=q("Q2D.3_B")),
 "Q2D.3_B": Q("Có nhà nghiên cứu cho rằng những chỗ 'sai' này có chủ ý, để người xem thấy bất an. Bạn thấy cách làm ấy thế nào?", [
   ("Táo bạo", "Bạn thấy táo bạo.", None),
   ("Tinh vi", "Bạn thấy tinh vi.", None),
   ("Mình chưa tin lắm", "Bạn chưa tin lắm, và đó cũng là một cách đọc.", None),
 ], fb="Người ấy còn so Rogier với Matisse và Picasso.", d=b("BRANCH_3A")),
 "Q2D.2_C": Q("Sau lưng các nhân vật là nền vàng trơn, hai góc có hoa văn chạm. Bạn thấy họ đang đứng ở đâu?", [
   ("Trong một chiếc hộp", "Bạn thấy họ trong một chiếc hộp gỗ.", None),
   ("Trên sân khấu", "Bạn thấy họ trên một sân khấu.", None),
   ("Ngoài trời", "Bạn thấy họ đứng ngoài trời.", None),
 ], fb="Tranh như một bức tượng gỗ chạm sơn màu cỡ người thật.", d=q("Q2D.3_C"),
    **trig("Người dùng hỏi vì sao các nhân vật như tượng, không gian ra sao", "C6")),
 "Q2D.3_C": Q("Khoảng sâu phía sau chưa đầy bề ngang một bờ vai, mà vẫn chứa đủ mười người. Bạn thấy sự chật chội ấy làm gì cho cảm xúc?", [
   ("Dồn nén nỗi đau", "Bạn thấy nó dồn nén nỗi đau.", None),
   ("Đẩy cảnh ra gần người xem", "Bạn thấy nó đẩy cảnh ra sát người xem.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, bạn thử nhìn khoảng trống sau lưng các nhân vật nhé.", None),
 ], fb="Không có chỗ cho mắt chạy trốn.", d=b("BRANCH_3B")),
}

B2E = {
 "Q2E.1": Q("Mình thử lùi lại và nhìn cả bức tranh nhé. Bạn thấy các nhân vật được xếp thế nào?", [
   ("Thành một dải ngang", "Bạn thấy họ xếp thành một dải ngang.", None),
   ("Như những con sóng", "Bạn thấy dáng người lên xuống như sóng.", None),
   ("Dồn về giữa", "Bạn thấy tất cả dồn về giữa.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn đầu các nhân vật từ trái sang phải nhé.", None),
 ], fb="Những đường uốn lượn đối nhau được so với các bè nhạc.", d=q("Q2E.2")),
 "Q2E.2": Q("Màu đỏ, xanh lam, trắng nổi bật trên nền vàng. Bạn thấy màu nào kéo mắt bạn nhất?", [
   ("Xanh lam của Đức Mẹ", "Bạn thấy màu xanh lam của Đức Mẹ.", None),
   ("Đỏ của Thánh Gioan", "Bạn thấy màu đỏ của Thánh Gioan.", None),
   ("Trắng của thân thể", "Bạn thấy màu trắng của thân thể ở giữa.", None),
 ], fb="Những màu cơ bản đỏ, trắng, xanh là dấu ấn của người thầy dạy Rogier.", d=q("Q2E.5")),
 "Q2E.5": Q("Mình thử một thí nghiệm nhỏ nhé: tưởng tượng nền vàng sau lưng được thay bằng một phong cảnh rộng có đồi núi. Bạn thấy cảnh sẽ khác đi thế nào?", [
   ("Bớt dồn nén", "Bạn thấy cảnh bớt dồn nén.", None),
   ("Mất cảm giác tượng", "Bạn thấy mất cảm giác như tượng.", None),
   ("Không khác lắm", "Bạn thấy không khác lắm.", None),
   ("Mình không chắc", "Không sao, bạn thử nhìn lại nền vàng nhé.", None),
 ], fb="Nền vàng đóng kín giữ mọi thứ trong một không gian rất nông.", d=b("BRANCH_3C")),
 "Q2E.3": Q("Bạn thử tìm nơi sáng nhất trong tranh. Ánh sáng tập trung ở đâu?", [
   ("Thân thể Chúa", "Bạn thấy thân thể Chúa sáng nhất.", q("Q2E.3_A")),
   ("Gương mặt Đức Mẹ", "Bạn thấy gương mặt Đức Mẹ sáng nhất.", q("Q2E.3_B")),
   ("Nền vàng", "Bạn thấy nền vàng sáng nhất.", q("Q2E.3_C")),
   ("Không chắc", "Không chắc cũng không sao, bạn thử nheo mắt nhìn những mảng màu lớn nhé.", q("Q2E.3_A")),
 ], fb="Ánh sáng ở đây rơi đều như trên một bệ tượng.", _light_entry=True),
 "Q2E.3_A": Q("Thân thể Chúa trắng nhợt nổi trên nền áo đậm xung quanh. Bạn thấy ánh sáng ấy làm gì cho thân thể?", [
   ("Làm nó nổi bật", "Bạn thấy nó làm thân thể nổi bật.", None),
   ("Làm nó mong manh", "Bạn thấy nó làm thân thể mong manh.", None),
   ("Làm nó như tượng đá", "Bạn thấy nó làm thân thể như tượng đá.", None),
 ], fb="Thân thể được đặt ra cho người xem chiêm ngắm.", d=q("Q2E.4")),
 "Q2E.3_B": Q("Gương mặt Đức Mẹ trắng bệch dưới khăn trắng. Bạn thấy màu trắng ấy nối Đức Mẹ với ai?", [
   ("Với Chúa", "Bạn thấy nó nối Đức Mẹ với Chúa.", None),
   ("Với bà lão khóc", "Bạn thấy nó nối Đức Mẹ với bà lão khóc.", None),
   ("Mình chưa thấy", "Chưa thấy cũng không sao, bạn thử so màu da hai gương mặt nhé.", None),
 ], fb="Mẹ và con cùng nhợt nhạt như nhau.", d=q("Q2E.4")),
 "Q2E.3_C": Q("Nền vàng sau lưng sáng đều, không có trời, không có đất xa. Bạn thấy nền ấy tạo cảm giác gì?", [
   ("Thiêng liêng", "Bạn thấy thiêng liêng.", None),
   ("Đóng kín", "Bạn thấy đóng kín.", None),
   ("Như trong nhà thờ", "Bạn thấy như trong nhà thờ.", None),
 ], fb="Nền vàng biến cảnh thành một bệ tượng thếp vàng.", d=q("Q2E.4")),
 "Q2E.4": Q("Mình đã phóng to một góc dưới đất rồi đó: một chiếc sọ người nằm trên cỏ, cạnh bàn tay buông thõng của Đức Mẹ và một bàn chân trần. Bạn nghĩ chi tiết ấy thêm gì cho bức tranh?", [
   ("Cái chết", "Bạn thấy nó nhắc tới cái chết.", None),
   ("Một câu chuyện cũ", "Bạn thấy nó gợi một câu chuyện cũ hơn.", None),
   ("Sự tương phản", "Bạn thấy nó tương phản với những người đang sống.", None),
   ("Mình không nhìn thấy nó", "Không sao, bạn thử nhìn góc dưới bên trái, gần bàn tay Đức Mẹ nhé.", None),
 ], fb="Chiếc sọ được hiểu là sọ của Adam.", d=b("BRANCH_3A"),
    **trig("Người dùng hỏi chiếc sọ dưới đất là gì", "C8")),
}

CROSS = [
 {"if_explored": ["BRANCH_2A", "BRANCH_2B"], "questions": [
   "Đức Mẹ ngất trong dáng giống hệt con mình. Bạn thấy hai dáng ấy nói gì về mẹ và con?",
   "Nếu Đức Mẹ đứng thẳng khóc thay vì ngất, bạn nghĩ bức tranh có còn mạnh như vậy không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2C"], "questions": [
   "Đức Mẹ lặng đi, Mađalêna vặn tay. Bạn thấy hai cách đau buồn ấy khác nhau thế nào?",
   "Nếu đổi chỗ hai người phụ nữ cho nhau, bạn nghĩ cảm giác của bức tranh có đổi không?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2D"], "questions": [
   "Người trên thang ôm cánh tay Chúa, hai người dưới đỡ thân thể. Bạn thấy họ đang cùng làm một việc thế nào?",
   "Nếu bỏ phần nhô lên có người trên thang, bạn thấy thân thể Chúa có còn như đang được hạ xuống không?"]},
 {"if_explored": ["BRANCH_2C", "BRANCH_2D"], "questions": [
   "Mađalêna đứng sững như tượng, người trên thang như vướng vào khung chạm. Bạn thấy họa sĩ chơi với ranh giới giữa tranh và tượng thế nào?",
   "Nếu không có khung chạm vàng ở hai góc, bạn có còn thấy các nhân vật như tượng không?"]},
 {"if_explored": ["BRANCH_2A", "BRANCH_2E"], "questions": [
   "Bàn tay Đức Mẹ buông gần chiếc sọ dưới đất. Bạn thấy chi tiết ấy nối Đức Mẹ với điều gì?",
   "Nếu áo Đức Mẹ màu đỏ thay vì xanh lam, bạn nghĩ mắt bạn sẽ đi thế nào?"]},
 {"if_explored": ["BRANCH_2B", "BRANCH_2E"], "questions": [
   "Thân thể Chúa sáng nhất tranh, nằm ngang giữa những người đứng thẳng. Bạn thấy đường ngang ấy làm gì cho bố cục?",
   "Nếu thân thể Chúa được vẽ thẳng đứng, bạn nghĩ bức tranh sẽ mất đi điều gì?"]},
]

B3A = {
 "Q3A.1": Q("Giờ mình thử ghép những gì bạn vừa quan sát lại nhé. Theo bạn, cảm xúc chung của bức tranh là gì?", [
   ("Đau thương", "Bạn thấy sự đau thương.", q("Q3A.2_A")),
   ("Dồn nén", "Bạn thấy sự dồn nén.", q("Q3A.2_B")),
   ("Dịu dàng", "Bạn thấy sự dịu dàng trong đau buồn.", q("Q3A.2_C")),
   ("Bất an", "Bạn thấy sự bất an.", q("Q3A.2_D")),
   ("Nhiều cảm xúc cùng lúc", "Bạn thấy đau thương, dịu dàng, bất an cùng lúc.", q("Q3A.2_E")),
   ("Không thể xác định", "Không gọi tên được cũng là một cách nhìn rất thật, có những bức tranh cần thời gian để lắng xuống.", q("Q3A.2_F")),
 ], fb="Ghép các quan sát lại là lúc bức tranh bắt đầu có nghĩa với riêng mình.", max_options_exception=True),
 "Q3A.2_A": Q("Sự đau thương hiện rõ nhất ở đâu, theo bạn?", [
   ("Ở Đức Mẹ ngất", "Bạn thấy nó ở Đức Mẹ ngất.", None),
   ("Ở những giọt nước mắt", "Bạn thấy nó ở những giọt nước mắt.", None),
   ("Ở bàn tay đan chặt", "Bạn thấy nó ở bàn tay đan chặt.", None),
 ], fb="Mỗi nhân vật đau buồn theo một cách riêng.", d=q("Q3A.4")),
 "Q3A.2_B": Q("Sự dồn nén ấy làm bạn thấy thế nào?", [
   ("Nghẹt thở", "Bạn thấy nghẹt thở.", None),
   ("Muốn lùi lại", "Bạn muốn lùi lại một bước.", None),
   ("Bị kéo vào", "Bạn thấy bị kéo vào cảnh.", None),
 ], fb="Không gian nông đẩy mọi nỗi đau ra sát người xem.", d=q("Q3A.3_B")),
 "Q3A.3_B": Q("Bạn thử tìm lại trong tranh một chi tiết làm sự dồn nén rõ hơn. Đó là chi tiết nào?", [
   ("Nền vàng đóng kín", "Bạn chọn nền vàng đóng kín.", q("Q3A.4")),
   ("Mười người chen nhau", "Bạn chọn mười người chen nhau.", q("Q3A.4")),
   ("Nỗi đau lan ra", "Bạn chọn nỗi đau lan từ người này sang người khác; mình cùng nghĩ thêm về điều đó nhé.", q("Q3C.1")),
 ], fb="Một cảm xúc thường bám vào một chi tiết cụ thể trên tranh."),
 "Q3A.2_C": Q("Sự dịu dàng rõ nhất ở đâu, theo bạn?", [
   ("Ở tay người đỡ", "Bạn thấy nó ở những bàn tay đỡ.", None),
   ("Ở người ôm cánh tay Chúa", "Bạn thấy nó ở người trên thang ôm cánh tay Chúa.", None),
   ("Ở Thánh Gioan cúi xuống", "Bạn thấy nó ở Thánh Gioan cúi xuống đỡ Đức Mẹ.", None),
 ], fb="Giữa đau buồn vẫn có những cử chỉ chăm sóc.", d=q("Q3A.4")),
 "Q3A.2_D": Q("Sự bất an ấy đến từ đâu, theo bạn?", [
   ("Từ chiếc thang", "Bạn thấy nó từ chiếc thang vô lý.", None),
   ("Từ cây đinh", "Bạn thấy nó từ cây đinh chĩa ra ngoài.", None),
   ("Từ chiếc sọ", "Bạn thấy nó từ chiếc sọ dưới đất.", None),
 ], fb="Họa sĩ cố ý cài những chỗ 'sai' để người xem thấy bất an.", d=q("Q3A.4")),
 "Q3A.2_E": Q("Nếu đi từ trái sang phải, bạn thấy cảm xúc thay đổi thế nào?", [
   ("Từ khóc thầm đến vặn vẹo", "Bạn thấy từ khóc thầm đến vặn vẹo.", None),
   ("Lên cao rồi lắng xuống", "Bạn thấy cảm xúc lên cao ở giữa rồi lắng xuống.", None),
   ("Mình chưa thấy quy luật", "Không sao, bạn thử đi chậm từ trái sang phải nhé.", None),
 ], fb="Bức tranh đọc được như một bản nhạc nhiều bè.", d=q("Q3A.4")),
 "Q3A.2_F": Q("Không gọi được tên cảm xúc cũng là một cách nhìn, mình không cần vội. Bạn muốn đi tiếp thế nào?", [
   ("Nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay về phía trước tranh nhé.", b("BRANCH_2A")),
   ("Giữ nhiều khả năng", "Bạn chọn giữ nhiều khả năng, và đó cũng là một cách hiểu bức tranh này.", q("Q3A.6")),
   ("Chuyển sang khía cạnh khác", "Bạn muốn đổi hướng, mình cùng nhìn bức tranh từ một khía cạnh khác nhé.", q("Q3A.2F_switch")),
 ], fb="Có những bức tranh cần nhiều lần nhìn mới lên tiếng."),
 "Q3A.2F_switch": Q("Mình có thể cùng nhìn bức tranh từ một hướng khác. Bạn muốn chuyển sang hướng nào?", [
   ("Chỗ đứng của người xem", "Bạn chọn nghĩ về vị trí của mình trước bức tranh.", b("BRANCH_3B")),
   ("Nỗi đau chung", "Bạn chọn nghĩ về nỗi đau của người mẹ và những người xung quanh.", b("BRANCH_3C")),
 ], fb="Đổi hướng nhìn đôi khi làm cảm xúc tự hiện ra."),
 "Q3A.4": Q("Bức tranh như gộp mọi bước, từ hạ xác đến than khóc và an táng, vào một khoảnh khắc đứng yên. Bạn thấy khoảnh khắc ấy là lúc nào?", [
   ("Lúc nỗi đau lên cao nhất", "Bạn thấy đó là lúc nỗi đau lên cao nhất.", None),
   ("Lúc mọi thứ ngừng lại", "Bạn thấy đó là lúc mọi thứ ngừng lại.", None),
   ("Một lúc ngoài thời gian", "Bạn thấy đó là một lúc nằm ngoài thời gian.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, thời gian trong tranh vốn không chảy như ngoài đời.", None),
 ], fb="Thời gian như đông cứng lại thành một bố cục.", d=q("Q3A.6")),
 "Q3A.6": Q("Mỗi người nhìn tranh đều mang theo trải nghiệm riêng. Nếu một người khác nhìn bức tranh này, bạn nghĩ họ có thấy giống bạn không?", [
   ("Có lẽ giống", "Bạn nghĩ ai cũng thấy nỗi đau.", None),
   ("Có lẽ khác", "Bạn nghĩ người từng mất người thân sẽ thấy khác.", None),
   ("Mỗi người sẽ để ý một góc khác", "Bạn nghĩ người để ý Đức Mẹ, người để ý nước mắt, người để ý chiếc thang.", None),
 ], fb="Nghĩ đến cách người khác nhìn giúp mình thấy rõ hơn cách nhìn của chính mình.", d=q("Q3A.7")),
 "Q3A.7": Q("Sau tất cả, bạn muốn giữ cách hiểu của mình hay thử nhìn bức tranh theo một hướng khác?", [
   ("Giữ cách hiểu của mình", "Bạn giữ cách hiểu của mình, và nó đã có những chi tiết trên tranh làm điểm tựa.", S4),
   ("Thử nhìn theo hướng khác", "Bạn muốn thử một hướng khác, mình cùng đặt bức tranh dưới một góc nhìn mới nhé.", b("BRANCH_3E")),
 ], fb="Giữ hay đổi cách hiểu đều là một lựa chọn có ý thức."),
}

B3B = {
 "Q3B.1": Q("Bạn đứng sát trước bức tranh, các nhân vật gần bằng người thật. Bạn cảm thấy mình đang ở vị trí nào?", [
   ("Như người thứ mười một", "Bạn thấy mình như người thứ mười một trong cảnh.", q("Q3B.2_A")),
   ("Như người xem tượng", "Bạn thấy mình như người đứng trước một bệ tượng.", q("Q3B.2_B")),
   ("Như người cầu nguyện", "Bạn thấy mình như người đang cầu nguyện.", q("Q3B.2_C")),
   ("Không cảm thấy gì đặc biệt", "Không cảm thấy gì đặc biệt cũng là một cách đứng trước tranh; bạn có thể nhìn nó như một người ngoài cuộc.", q("Q3B.2_D")),
 ], fb="Mỗi bức tranh đặt người xem vào một vị trí riêng."),
 "Q3B.2_A": Q("Nếu bạn là người thứ mười một trong cảnh, bạn sẽ đứng ở đâu?", [
   ("Cạnh Đức Mẹ", "Bạn sẽ đứng cạnh Đức Mẹ.", None),
   ("Đỡ thân thể Chúa", "Bạn sẽ cùng đỡ thân thể Chúa.", None),
   ("Đứng ngoài", "Bạn sẽ đứng ngoài nhìn vào.", None),
 ], fb="Bức tranh mời người xem đồng cảm với nỗi đau của Chúa và Đức Mẹ.", d=q("Q3B.5")),
 "Q3B.2_B": Q("Nếu đây là một bệ tượng gỗ sơn màu thật, bạn có muốn chạm vào không?", [
   ("Có", "Bạn muốn chạm vào.", None),
   ("Không", "Bạn không dám chạm.", None),
   ("Chỉ đứng nhìn", "Bạn chỉ muốn đứng nhìn.", None),
 ], fb="Họa sĩ có thể muốn tranh của mình sánh với điêu khắc cỡ lớn.", d=q("Q3B.5")),
 "Q3B.2_C": Q("Một cuốn sách đạo đức rất phổ biến thời ấy mời người đọc tự đặt mình vào nỗi đau của Chúa và Đức Mẹ. Bạn thấy bức tranh có làm được điều đó với bạn không?", [
   ("Có", "Bạn thấy bức tranh làm được.", None),
   ("Một phần", "Bạn thấy được một phần.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, mỗi người đến với tranh theo cách riêng.", None),
 ], fb="Cuốn sách ấy là 'Gương Chúa Giêsu' của Thomas à Kempis.", d=q("Q3B.5")),
 "Q3B.2_D": Q("Mình thử tưởng tượng người thanh niên trên thang quay xuống nói với bạn một câu. Bạn nghĩ đó sẽ là câu gì?", [
   ("Đỡ giúp tôi", "Bạn nghe anh nhờ đỡ giúp.", None),
   ("Hãy nhìn kỹ", "Bạn nghe anh bảo hãy nhìn kỹ.", None),
   ("Mình không đoán được", "Không đoán được cũng không sao, có lẽ anh quá bận để nói.", None),
 ], fb="Cho một nhân vật cất lời là cách bước vào bức tranh từ góc khác.", d=q("Q3B.5")),
 "Q3B.5": Q("Một cận thần từng viết rằng đây là bức tranh đẹp nhất trong lâu đài, có lẽ đẹp nhất thế giới, và ai xem cũng đồng ý. Bạn nghĩ điều gì khiến người thời ấy say mê nó?", [
   ("Sự chân thật", "Bạn nghĩ là sự chân thật.", None),
   ("Lòng sùng kính", "Bạn nghĩ là lòng sùng kính.", None),
   ("Những giọt nước mắt", "Bạn nghĩ là những giọt nước mắt.", None),
 ], fb="Ông khen tranh vì giống tự nhiên và vì lòng sùng kính.", d=b("BRANCH_3E"),
    **trig("Người dùng hỏi bức tranh từ đâu đến Madrid", "C9")),
}

B3C = {
 "Q3C.1": Q("Đức Mẹ ngất, Mađalêna vặn tay, bà lão che mặt khóc, Thánh Gioan cúi xuống đỡ. Bạn thấy nỗi đau ở đây là của một người hay của nhiều người?", [
   ("Của người mẹ", "Bạn thấy đó trước hết là nỗi đau của người mẹ.", q("Q3C.2_A")),
   ("Của cả nhóm", "Bạn thấy đó là nỗi đau chung của cả nhóm.", q("Q3C.2_B")),
   ("Lan ra từng người", "Bạn thấy nó lan ra từng người.", q("Q3C.2_C")),
 ], fb="Bức tranh là ví dụ có ảnh hưởng nhất về khoảnh khắc Đức Mẹ ngất.",
    **trig("Người dùng hỏi vì sao Đức Mẹ ngất đi", "C3")),
 "Q3C.2_A": Q("Nhớ lại một lần bạn thấy nỗi buồn của một người thân làm mình buồn theo. Bạn thấy cảm giác ấy có giống bức tranh không?", [
   ("Có, rất giống", "Bạn nhận ra nỗi đau có thể lan sang người khác.", None),
   ("Không, khác lắm", "Bạn thấy cảm giác của mình khác.", None),
   ("Mình chưa nghĩ tới", "Chưa nghĩ tới cũng không sao, giờ nghĩ lại, bức tranh có thể gần với bạn hơn một chút.", None),
 ], fb="Liên hệ bản thân làm một bức tranh gần sáu trăm năm trở nên gần gũi.", d=q("Q3C.6")),
 "Q3C.2_B": Q("Ngày nay, mình vẫn thấy những người đứng quanh nhau trong một đám tang. Bạn thấy bức tranh có còn nói được với thời nay không?", [
   ("Có, rất hợp", "Bạn thấy rất hợp với thời nay.", None),
   ("Một phần", "Bạn thấy hợp một phần.", None),
   ("Không", "Bạn thấy không còn hợp.", None),
 ], fb="Cách con người đứng bên nhau trong mất mát ít thay đổi.", d=q("Q3C.3")),
 "Q3C.2_C": Q("Có người cho rằng ở đây Đức Mẹ như gần chết theo con. Bạn thấy hình ảnh ấy nói gì về tình mẹ?", [
   ("Mẹ và con là một", "Bạn thấy mẹ và con như là một.", None),
   ("Nỗi đau không chịu nổi", "Bạn thấy một nỗi đau không chịu nổi.", None),
   ("Mình chưa chắc", "Chưa chắc cũng không sao, cứ để hình ảnh ấy lắng lại.", None),
 ], fb="Một nhà thần học thời ấy tin rằng Đức Mẹ gần như chết khi Chúa trút hơi thở.", d=q("Q3C.6")),
 "Q3C.3": Q("Bạn thử nhìn lại bức tranh như câu chuyện về nỗi đau chung. Chi tiết nào khiến bạn nghĩ nhiều nhất?",
   fb="Mình ghi lại suy nghĩ của bạn, nó là cách đọc bức tranh của riêng bạn.", d=q("Q3C.6")),
 "Q3C.6": Q("Bạn đã đọc bức tranh như câu chuyện về nỗi đau chung. Khi nghĩ về điều ấy, cảm nhận của bạn có thay đổi không?", [
   ("Bức tranh trở nên rõ nghĩa hơn", "Bạn thấy khi nghĩ như vậy, bức tranh có thêm một lớp nghĩa.", b("BRANCH_3E")),
   ("Mình thấy nó gần hơn", "Bạn thấy bức tranh gần với đời sống hôm nay hơn.", b("BRANCH_3E")),
   ("Cảm nhận vẫn như cũ", "Cảm nhận ban đầu của bạn đứng vững sau khi nhìn kỹ, và giờ nó có thêm chi tiết làm điểm tựa.", b("BRANCH_3E")),
   ("Mình muốn nhìn lại Đức Mẹ", "Bạn muốn nhìn lại Đức Mẹ, mình cùng quay về phía trước tranh nhé.", b("BRANCH_2A")),
 ], fb="Một lớp nghĩa mới thường làm bức tranh đầy đặn hơn."),
}

B3D = {
 "Q3D.1": Q("Bên cạnh những gì mắt thấy, bức tranh nào cũng có câu chuyện riêng phía sau. Bạn muốn tìm hiểu điều gì?", [
   ("Ai vẽ, ai đặt vẽ?", "", q("Q3D.2_A"), {"context": ["C1", "C2"]}),
   ("Vì sao Đức Mẹ ngất?", "", q("Q3D.2_B"), {"context": ["C3"]}),
   ("Các nhân vật là ai?", "", q("Q3D.2_C"), {"context": ["C4"]}),
   ("Những chỗ 'sai' có chủ ý?", "", q("Q3D.2_D"), {"context": ["C6", "C7"]}),
   ("Chiếc sọ dưới đất?", "", q("Q3D.2_E"), {"context": ["C8"]}),
   ("Tranh đến Madrid thế nào?", "", q("Q3D.2_F"), {"context": ["C9"]}),
   ("Ảnh hưởng của bức tranh?", "", q("Q3D.2_G"), {"context": ["C5", "C10"]}),
   ("Mình muốn tìm hiểu một vấn đề khác", "Bạn cứ hỏi điều mình tò mò về bức tranh, mình sẽ tìm câu chuyện phù hợp để cùng xem nhé.", q("Q3D.F")),
 ], fb="Mình kể thêm từng phần nhé, bạn chọn điều bạn tò mò nhất.", max_options_exception=True),
 "Q3D.2_A": Q("Rogier vẽ tranh ngay đầu sự nghiệp, cho Hội Cung thủ lớn của thành Leuven, như một kiệt tác để nổi tiếng khắp nơi. Biết vậy, bạn nhìn bức tranh khác đi không?", [
   ("Có, thấy tham vọng", "Bạn thấy tham vọng của một họa sĩ trẻ.", S4),
   ("Có, hiểu dáng cây nỏ", "Bạn hiểu vì sao có dáng cây nỏ.", S4),
   ("Không khác lắm", "Bạn thấy bức tranh vẫn đứng vững một mình.", S4),
 ], fb="Biết ai đặt vẽ giúp mình đọc ra những dấu hiệu nhỏ."),
 "Q3D.2_B": Q("Các sách Phúc Âm không nhắc Đức Mẹ trong cảnh hạ xác; Rogier là người làm cho khoảnh khắc Đức Mẹ ngất trở nên nổi tiếng. Bạn có muốn nhìn lại Đức Mẹ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về phía trước tranh nhé.", b("BRANCH_2A")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Biết câu chuyện giúp mình nhìn lại tranh với con mắt mới."),
 "Q3D.2_C": Q("Mười nhân vật: Maria Cleophas, Thánh Gioan, Maria Salome, Đức Mẹ, Chúa, Nicôđêmô, người trên thang, Giuse, người cầm bình, Mađalêna; ai là Giuse vẫn còn tranh cãi. Bạn có muốn nhìn lại thân thể Chúa và hai người đỡ không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về giữa tranh nhé.", b("BRANCH_2B")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Tên gọi có thể còn tranh cãi, nhưng cảm xúc thì rõ."),
 "Q3D.2_D": Q("Thang có phối cảnh không thể có, cây đinh chĩa ra trước khung, chân Đức Mẹ được kéo dài để che chỗ nối. Bạn có muốn nhìn lại người trên thang không?", [
   ("Có", "Bạn muốn nhìn lại, mình cùng quay về phần trên nhé.", b("BRANCH_2D")),
   ("Mình muốn tìm hiểu điều khác", "Bạn muốn tìm hiểu điều khác: mình cùng xem thêm những câu chuyện phía sau bức tranh nhé.", q("Q3D.1")),
   ("Mình muốn sang phần nhìn lại", "Bạn muốn sang phần nhìn lại: mình cùng đi lại cả hành trình vừa qua nhé.", S4),
 ], fb="Những chỗ 'sai' ấy là một lựa chọn."),
 "Q3D.2_E": Q("Chiếc sọ là sọ Adam; ánh nhìn của Giuse nối hai bàn tay Chúa và Đức Mẹ, 'Adam mới và Eva mới', với chiếc sọ. Bạn thấy điều gì đáng nhớ nhất?", [
   ("Chiếc sọ", "Bạn thấy chiếc sọ đáng nhớ nhất.", S4),
   ("Ánh nhìn của Giuse", "Bạn thấy ánh nhìn của Giuse đáng nhớ nhất.", S4),
   ("Hai bàn tay", "Bạn thấy hai bàn tay đáng nhớ nhất.", S4),
 ], fb="Một chi tiết nhỏ dưới đất mang cả một câu chuyện lớn."),
 "Q3D.2_F": Q("Tranh từng được đổi lấy một bản chép và một cây đàn organ, về Tây Ban Nha với vua Philip II, rồi được sơ tán qua Geneva thời Nội chiến. Bạn thấy chặng nào đáng nhớ nhất?", [
   ("Cuộc đổi chác", "Bạn thấy cuộc đổi chác đáng nhớ nhất.", None),
   ("Tu viện Escorial", "Bạn thấy chặng ở tu viện đáng nhớ nhất.", None),
   ("Chuyến sơ tán", "Bạn thấy chuyến sơ tán đáng nhớ nhất.", None),
 ], fb="Bức tranh về Prado từ tháng 9/1939 và ở đó tới nay.", d=S4),
 "Q3D.2_G": Q("Không bức tranh nào cùng trường phái được chép nhiều như vậy; có người cho đây là bức tranh quan trọng nhất thế kỷ 15. Theo bạn, điều gì khiến nó được chép nhiều?", [
   ("Đức Mẹ ngất", "Bạn nghĩ là hình ảnh Đức Mẹ ngất.", S4),
   ("Những giọt nước mắt", "Bạn nghĩ là những giọt nước mắt.", S4),
   ("Bố cục như tượng", "Bạn nghĩ là bố cục như một bệ tượng.", S4),
 ], fb="Những sáng tạo ở đây được trích lại hết lần này tới lần khác."),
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
   ("Qua mắt Thánh Gioan", "Bạn nhìn từ Thánh Gioan: vừa mất thầy, vừa phải đỡ người mẹ.", None),
   ("Qua mắt Giuse", "Bạn nhìn từ Giuse: người lo an táng, mắt nhìn chiếc sọ.", None),
   ("Qua mắt người trên thang", "Bạn nhìn từ người trên thang: thấy cả nhóm từ trên cao.", None),
   ("Qua mắt một cung thủ", "Bạn nhìn từ một thành viên hội cung thủ: nhận ra cây nỏ của mình.", None),
 ], fb="Đổi người kể thường đổi cả câu chuyện.", d=q("Q3E.3_A")),
 "Q3E.3_A": Q("Bạn vừa thử nhìn bức tranh qua mắt một người khác. Khi nhìn như vậy, cảm nhận của bạn có thay đổi không?", [
   ("Có, khác hẳn", "Bạn thấy một người kể khác đã cho mình một câu chuyện khác, dù các chi tiết vẫn y nguyên.", None),
   ("Có, một chút", "Một chút thay đổi cũng là dấu hiệu bạn đã thật sự nhìn lại từ một chỗ đứng mới.", None),
   ("Không thay đổi", "Cách hiểu của bạn đứng vững dù nhìn từ hướng khác, và điều đó cho thấy nó có nền khá chắc.", None),
 ], fb="Thử một góc nhìn mới luôn để lại một điều gì đó.", d=S4),
 "Q3E.2_C": Q("Một cách hiểu thường được dựng lên từ nhiều nguồn. Bạn nghĩ nhận định của mình dựa nhiều nhất vào đâu?", [
   ("Những gì mình thấy trong tranh", "Bạn dựa vào những gì thấy trong tranh, đó là điểm tựa rõ nhất cho bất kỳ cách hiểu nào.", None),
   ("Cảm xúc của riêng mình", "Bạn dựa vào cảm xúc riêng: cảm giác trước nỗi đau ấy cũng là một nguồn hiểu rất thật.", None),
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
  "Bạn đã nhìn Đức Mẹ áo xanh lam ngất đi trong dáng giống hệt con mình.",
  "Bạn đã để ý thân thể Chúa uốn theo dáng chữ T, đỡ bởi người áo đỏ và ông già áo gấm vàng.",
  "Bạn nhớ Mađalêna cúi gập người, hai bàn tay đan chặt, và những giọt nước mắt như ngọc.",
  "Bạn đã nhìn người thanh niên trên chiếc thang 'vô lý' và cây đinh chĩa ra ngoài khung.",
  "Bạn nhớ nền vàng đóng kín như một bệ tượng và chiếc sọ nằm dưới đất.",
])

if __name__ == "__main__":
    finish(__file__, BRIEF, S1, {"BRANCH_2A": B2A, "BRANCH_2B": B2B, "BRANCH_2C": B2C, "BRANCH_2D": B2D, "BRANCH_2E": B2E,
                                 "BRANCH_3A": B3A, "BRANCH_3B": B3B, "BRANCH_3C": B3C, "BRANCH_3D": B3D, "BRANCH_3E": B3E},
           CROSS, STAGE4)
